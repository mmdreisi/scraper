import tkinter as tk
import threading

class ScraperUI:
    def __init__(self, master, scrape_func):
        self.master = master
        self.scrape_func = scrape_func
        self.running = False
        self.page_label = tk.Label(master, text="آخرین صفحه اسکرپ‌شده: 0")
        self.page_label.pack()

        self.start_btn = tk.Button(master, text="شروع اسکرپ", command=self.start_scraping)
        self.start_btn.pack()

        self.stop_btn = tk.Button(master, text="توقف", command=self.stop_scraping, state=tk.DISABLED)
        self.stop_btn.pack()

    def update_ui(self, page):
        self.page_label.config(text=f"آخرین صفحه اسکرپ‌شده: {page}")

    def start_scraping(self):
        self.running = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        threading.Thread(target=self.run_scraper).start()

    def stop_scraping(self):
        self.running = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)

    def run_scraper(self):
        def wrapper_update_ui(page):
            if self.running:
                self.master.after(0, self.update_ui, page)
        self.scrape_func(wrapper_update_ui)
        self.master.after(0, self.stop_scraping)

def launch_ui(scrape_func):
    root = tk.Tk()
    root.title("RTL Scraper")
    app = ScraperUI(root, scrape_func)
    root.mainloop()
