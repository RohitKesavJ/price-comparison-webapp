import requests
from bs4 import BeautifulSoup
import time
import random

# Amazon Scraping
def scrape_product_amazon(product_name):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.82 Safari/537.36"
    }

    search_url = f"https://www.amazon.in/s?k={product_name.replace(' ', '+')}"

    try:
        response = requests.get(search_url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from Amazon: {e}")
        return []

    products = []
    for item in soup.find_all('div', {'class': 's-result-item'}):
        title_tag = item.h2
        price_tag = item.find('span', {'class': 'a-price-whole'})
        link_tag = item.find('a', {'class': 'a-link-normal a-text-normal'})

        title = title_tag.text.strip() if title_tag else "No Title"
        price = price_tag.text.strip() if price_tag else "No Price"
        link = "https://www.amazon.in" + link_tag['href'].strip() if link_tag else "No Link"

        products.append({
            'title': title,
            'price': price,
            'link': link
        })

    return products

# Snapdeal Scraping
def scrape_product_snapdeal(product_name):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.82 Safari/537.36"
    }

    search_url = f"https://www.snapdeal.com/search?keyword={product_name.replace(' ', '%20')}"

    try:
        response = requests.get(search_url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from Snapdeal: {e}")
        return []

    products = []
    for item in soup.find_all('div', {'class': 'product-tuple-description'}):
        title_tag = item.find('p', {'class': 'product-title'})
        price_tag = item.find('span', {'class': 'lfloat product-price'})
        link_tag = title_tag.find_parent('a') if title_tag else None

        title = title_tag.text.strip() if title_tag else "No Title"
        price = price_tag.text.strip() if price_tag else "No Price"
        link = link_tag['href'].strip() if link_tag else "No Link"

        products.append({
            'title': title,
            'price': price,
            'link': link
        })

    # Adding random sleep between 1-3 seconds to avoid being blocked
    time.sleep(random.uniform(1, 3))

    return products

# Example usage:
product_name = "laptop"

# Scrape Amazon
amazon_products = scrape_product_amazon(product_name)
for product in amazon_products:
    print("Amazon:", product)
    

# Scrape Snapdeal
snapdeal_products = scrape_product_snapdeal(product_name)
for product in snapdeal_products:
    print("Snapdeal:", product)
    
