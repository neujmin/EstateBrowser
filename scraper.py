import requests
from bs4 import BeautifulSoup


def scrape_otodom(url: str) -> list[dict[str, str | int]]:
    """
    Scrapes property listings from the Otodom website.

    Args:
        url: The URL of the Otodom page to scrape.

    Returns:
        A list of dictionaries containing property listing data. Each dictionary
        represents one listing with keys such as 'title', 'price', 'location', etc.

    Raises:
        requests.exceptions.RequestException: When an HTTP connection error occurs.
        requests.exceptions.Timeout: When the request exceeds the time limit.
        requests.exceptions.HTTPError: When the server returns an HTTP error code.
    """
    results: list[dict[str, str | int]] = []

    try:
        # Send HTTP request with timeout and appropriate headers
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises exception for HTTP error codes (4xx, 5xx)

        # Parse HTML using BeautifulSoup
        soup = BeautifulSoup(response.content, "html.parser")

        # TODO: Implement logic for parsing Otodom listings
        # This is where code to extract data from HTML will be added to results list

    except requests.exceptions.Timeout:
        print(f"Error: Request timeout for {url}")
        raise
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} for {url}")
        raise
    except requests.exceptions.ConnectionError:
        print(f"Error: Cannot establish connection to {url}")
        raise
    except requests.exceptions.RequestException as e:
        print(f"Error while fetching page {url}: {e}")
        raise

    return results
