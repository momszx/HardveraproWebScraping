import requests
import json
from bs4 import BeautifulSoup


class Item:
    def __init__(self, name, price, link):
        self.name = name
        self.price = price
        self.link = link

    def getInfo(self):
        return f"{self.name} Ára:{self.price} Link:{self.link}"

    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)

def scrape_hardverapro(search_term):
    """Scrapes hardverapro.hu for a given search term and returns a list of Items."""
    items = []
    url = "https://hardverapro.hu/aprok/keres.php"
    params = {
        'stext': search_term,
        'county': '', 'stcid': '', 'settlement': '', 'stmid': '', 'minprice': '', 'maxprice': '',
        'company': '', 'cmpid': '', 'user': '', 'usrid': '', 'selling': '1', 'buying': '1',
        'stext_none': '?offset=100'
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes
        mystr = response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return items

    soup = BeautifulSoup(mystr, 'html.parser')
    for link in soup.find_all("div", {"class": "media-body"}):
        try:
            name = link.find("div", {"class": "uad-title"}).h1.a.text
            price = link.find("div", {"class": "uad-info"}).find("div", {"class": "uad-price"}).text
            item_link = link.find("div", {"class": "uad-title"}).h1.a.get('href')
            items.append(Item(name, price, item_link))
        except AttributeError:
            # Skip item if HTML structure is unexpected
            continue
    return items


if __name__ == "__main__":
    search = input("Enter a search: ")
    scraped_items = scrape_hardverapro(search)
    print(f"Found {len(scraped_items)} items.")
    for item in scraped_items:
        print(item.getInfo())

    # print(json.dumps([item.__dict__ for item in scraped_items], ensure_ascii=False, indent=4))
