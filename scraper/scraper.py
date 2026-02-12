from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time, os
from scraper.downloader import download_image
from scraper.checkpoint import load_checkpoint, save_checkpoint
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.models import Template

def scroll_to_bottom(driver, pause_time=5):
    last_height = driver.execute_script("return document.body.scrollHeight")
    
    while True:
        
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(pause_time)
        
        
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break  
        last_height = new_height


def scrape_templates(update_ui=None):
    engine = create_engine('sqlite:///data/templates.db')
    Session = sessionmaker(bind=engine)
    session = Session()

    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')

    driver = webdriver.Chrome(options=chrome_options)

    os.makedirs('images', exist_ok=True)
    page = load_checkpoint()

    while True:
        url = f"https://www.rtl-theme.com/category/wp-themes/?onlyInDemos=true&order=DESC&orderBy=date&style=grid&paged={page}"
        driver.get(url)
        scroll_to_bottom(driver, pause_time=1.5)
        time.sleep(2)
        
        cards = driver.find_elements(By.CLASS_NAME, 'productDemoCard')
        if not cards:
            print("✅ هیچ کارتی پیدا نشد. پایان صفحات.")
            break

        for card in cards:
            try:
                print("🟡 شروع پردازش یک کارت جدید...")

                try:
                    image_el = card.find_element(By.TAG_NAME, 'img')
                    image_url = image_el.get_attribute('data-src') or image_el.get_attribute('src') or image_el.get_attribute('srcset')
                except NoSuchElementException:
                    print("🚫 تصویر پیدا نشد، کارت رد شد.")
                    continue

                if not image_url or image_url == "None":
                    print("🚫 image_url خالی یا None بود، کارت رد شد.")
                    continue


                demo_el = card.find_element(By.CLASS_NAME, 'productDemoCard__titleLink')
                demo_name = demo_el.text.strip()
                demo_url = demo_el.get_attribute('data-target') or demo_el.get_attribute('href')

                template_el = card.find_element(By.CLASS_NAME, 'productDemoCard__category').find_element(By.TAG_NAME, 'a')
                template_name = template_el.text.strip()
                template_url = template_el.get_attribute('href')

                
                print(f"image_url: {image_url}")
                print(f"demo_name: {demo_name}")
                print(f"demo_url: {demo_url}")
                print(f"template_name: {template_name}")
                print(f"template_url: {template_url}")
                print("===============================")

                
                if not image_url or image_url == "None":
                    print("🚫 image_url خالی یا نامعتبر است. رد شد.")
                    continue
                if not demo_url or demo_url == "None":
                    print("🚫 demo_url خالی یا نامعتبر است. رد شد.")
                    continue
                if not template_url or template_url == "None":
                    print("🚫 template_url خالی یا نامعتبر است. رد شد.")
                    continue

                image_filename = f"{template_name.replace(' ', '_')}_{demo_name.replace(' ', '_')}.webp"
                image_path = download_image(image_url, image_filename)

                t = Template(
                    template_name=template_name,
                    demo_name=demo_name,
                    demo_url=demo_url,
                    template_url=template_url,
                    image_path=image_path
                )
                session.add(t)
                session.commit()

            except Exception as e:
                print(f"❌ خطا در پردازش یک کارت: {e}")
                print("📄 HTML کارت معیوب:")
                print(card.get_attribute('innerHTML'))
                continue  

        save_checkpoint(page)
        if update_ui:
            update_ui(page)
        page += 1

    driver.quit()
