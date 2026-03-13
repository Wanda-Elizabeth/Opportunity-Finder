import requests
from bs4 import BeautifulSoup


urls =  [
    "https://www.scholarship-positions.com/",
    
    "https://le.ac.uk/study/international-students/scholarships/",

    "https://le.ac.uk/study/international-students/countries/middle-east/jordan",

    "https://le.ac.uk/study/international-students/countries/middle-east/uae"
    
    ]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
  }

for url in urls:
    print("=" * 60)
    print(f"website: {url}")

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        # Extracting all links from the page
        links = soup.find_all('a', href=True)
        for link in links:
            href = link['href']
            if "scholarship" in href.lower() or "opportunity" in href.lower():
                print(href)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")     
