from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from urllib.parse import urlparse
import time

def scrape_reviews(url):
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    driver = webdriver.Chrome(options=options)

    driver.get(url)
    time.sleep(5)  # Wait for JS to load

    reviews = []
    try:
        domain = urlparse(url).netloc

        # Amazon
        if 'amazon' in domain:
            elements = driver.find_elements(By.CLASS_NAME, 'review-text-content')

        # Flipkart
        elif 'flipkart' in domain:
            elements = driver.find_elements(By.CLASS_NAME, '_6K-7Co')

        # Myntra (note: reviews aren't always public — demo class name added)
        elif 'myntra' in domain:
            elements = driver.find_elements(By.CLASS_NAME, 'user-review')  # Adjust this class based on actual page

        else:
            return ["Unsupported site"]

        for elem in elements:
            text = elem.text.strip()
            if text:
                reviews.append(text)

    finally:
        driver.quit()

    return reviews
