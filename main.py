from scraper.scraper import scrape_templates
from database.models import init_db
from ui import launch_ui

if __name__ == '__main__':
    init_db()
    launch_ui(scrape_templates)
