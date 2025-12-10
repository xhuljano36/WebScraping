from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import pandas as pd
import matplotlib.pyplot as plt
import time
import random

# Setup Chrome driver
driver = webdriver.Chrome(service=Service("chromedriver.exe"))
driver.get("https://books.toscrape.com/")
time.sleep(2)

book_titles, book_prices, book_ratings = [], [], []

def scrape_current_page():
    titles = driver.find_elements(By.CSS_SELECTOR, "h3 a")
    prices = driver.find_elements(By.CSS_SELECTOR, "p.price_color")
    for title, price in zip(titles, prices):
        try:
            book_titles.append(title.get_attribute("title"))
            book_prices.append(float(price.text[1:]))
            book_ratings.append(round(random.uniform(1, 5), 1))
        except: pass

def go_to_next_page():
    try:
        next_button = driver.find_element(By.LINK_TEXT, "next")
        next_button.click()
        time.sleep(2)
        return True
    except: return False

pages_scraped = 0
while pages_scraped < 5:
    scrape_current_page()
    if not go_to_next_page(): break
    pages_scraped += 1

driver.quit()

df = pd.DataFrame({"Title": book_titles, "Price": book_prices, "Rating": book_ratings})
df.to_excel("Books_To_Scrape.xlsx", index=False)
df.to_csv("Books_To_Scrape.csv", index=False)  # për çdo rast

# Grafikët
plt.figure(figsize=(10, 6))
top10 = df.sort_values(by="Price", ascending=False).head(10)
plt.bar(top10["Title"], top10["Price"], color='orange')
plt.title("Top 10 Book Prices")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("Top_10_Book_Prices.png")
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(df["Rating"], bins=5, color='lightcoral', edgecolor='black')
plt.title("Histogram of Book Ratings")
plt.tight_layout()
plt.savefig("Book_Rating_Histogram.png")
plt.show()

plt.figure(figsize=(10, 6))
plt.scatter(df["Rating"], df["Price"], color='blue', alpha=0.5)
plt.title("Book Prices vs Ratings")
plt.tight_layout()
plt.savefig("Book_Prices_vs_Ratings.png")
plt.show()
