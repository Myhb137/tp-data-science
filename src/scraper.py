import requests
from bs4 import BeautifulSoup

def scrape_data(url):
    """
    Scrapes data from a given URL and returns the parsed content.
    """
    try:
        # 1. Send an HTTP request
        response = requests.get(url)
        response.raise_for_status()  # Check for errors
        
        # 2. Parse HTML content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 3. Extract data (example: page title)
        title = soup.title.string if soup.title else "No Title Found"
        
        print(f"Successfully scraped: {title}")
        return soup

    except Exception as e:
        print(f"Error during scraping: {e}")
        return None

if __name__ == "__main__":
    # Example usage:
    # target_url = "https://example.com"
    # data = scrape_data(target_url)
    pass
