from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time


service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service)

start_url = "https://dgmagazine.net/"
driver.get(start_url)
time.sleep(3)

visited = set()
to_visit = [start_url]

all_data = [] 

while to_visit:
    url = to_visit.pop(0)
    
    if url in visited:
        continue
    
    try:
        driver.get(url)
        time.sleep(2)
        visited.add(url)
        
        
        page_text = driver.find_element(By.TAG_NAME, "body").text
        all_data.append({"url": url, "content": page_text})
        print(f"Scraped: {url}")
        
        
        links = driver.find_elements(By.TAG_NAME, "a")
        for link in links:
            href = link.get_attribute("href")
            if href and href.startswith(start_url) and href not in visited:
                to_visit.append(href)

    except:
        pass

driver.quit()

import pandas as pd
df = pd.DataFrame(all_data)
df.to_csv("scraped_data.txt", index=False)

print("Scraping Completed! Data saved as scraped_data.txt")
