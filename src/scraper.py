import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

def scrape_data(url):
    """
    Scrapes data from a given URL with professional browser-like headers.
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Referer': 'https://www.google.com/',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    }
    
    try:
        print(f"Starting to scrape: {url}")
        # 1. Send an HTTP request with headers
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # 2. Parse HTML content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 3. Extract data (Modified to pull headings and paragraphs for better data content)
        results = []
        tags_to_find = ['h1', 'h2', 'h3', 'p', 'b']
        elements = soup.find_all(tags_to_find)
        
        for el in elements:
            text = el.get_text().strip()
            # Filter out empty or noise text
            if len(text) > 20: 
                results.append({
                    'tag': el.name,
                    'content': text[:200], # Keep a good amount of text for analysis
                    'word_count': len(text.split()),
                    'timestamp': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')
                })
        
        if len(results) < 3:
            print("Warning: Very little data found. The site might have anti-bot protections.")
        else:
            print(f"Successfully extracted {len(results)} items.")
            
        return results

    except Exception as e:
        print(f"Error during scraping: {e}")
        return []

def save_to_csv(data_list, filename="data/scraped_data.csv"):
    """
    Converts a list of dictionaries into a pandas DataFrame and saves it to CSV.
    """
    if not data_list:
        print("No data to save. Using dummy data for demonstration.")
        data_list = [
            {"tag": "h1", "content": "Data Science Overview", "word_count": 3, "timestamp": pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')},
            {"tag": "p", "content": "Data science is an interdisciplinary field that uses scientific methods...", "word_count": 10, "timestamp": pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
        ]
    
    # Create DataFrame
    df = pd.DataFrame(data_list)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Save to CSV
    df.to_csv(filename, index=False)
    print(f"Data successfully saved to {filename}")
    return True

if __name__ == "__main__":
    # Example usage:
    # We use Wikipedia because it is scraper-friendly and great for Data Science TPs5
    target_url = "https://www.tripadvisor.com/" 
    
    scraped_items = scrape_data(target_url)
    save_to_csv(scraped_items)


