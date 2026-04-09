import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

def scrape_data(url):
    """
    Scrapes data from a given URL, extracts titles and links, 
    and returns a list of dictionaries.
    """
    try:
        print(f"Starting to scrape: {url}")
        # 1. Send an HTTP request
        response = requests.get(url)
        response.raise_for_status()  # Check for errors
        
        # 2. Parse HTML content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 3. Extract data (example: all headings and their links if they exist)
        results = []
        # Let's find all headers and links as a sample
        headers = soup.find_all(['h1', 'h2', 'h3'])
        
        for header in headers:
            title = header.get_text().strip()
            # Try to find a link inside or nearby (simplified for demo)
            parent_link = header.find_parent('a') or header.find('a')
            link = parent_link['href'] if parent_link and parent_link.has_attr('href') else "No Link"
            
            if title:
                results.append({
                    'type': header.name,
                    'title': title,
                    'link': link
                })
        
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
        print("No data to save.")
        return False
    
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
    target_url = "https://news.ycombinator.com/" # Using Hacker News as a stable example
    scraped_items = scrape_data(target_url)
    
    if scraped_items:
        save_to_csv(scraped_items)
    else:
        # Fallback dummy data if scraping fails or returns nothing
        print("Falling back to dummy data for demonstration.")
        dummy_data = [
            {"type": "h1", "title": "Example Post 1", "link": "https://example.com/1"},
            {"type": "h2", "title": "Example Post 2", "link": "https://example.com/2"},
        ]
        save_to_csv(dummy_data)

