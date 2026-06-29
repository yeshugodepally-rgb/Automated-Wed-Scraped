import requests
from bs4 import BeautifulSoup
import csv

# Target URL (replace with a real estate listing page)
url = "https://example-realestate-site.com/properties"

# Send HTTP request
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    properties = []

    # Update selectors according to website structure
    listings = soup.find_all("div", class_="property-card")

    for listing in listings:
        title = listing.find("h2", class_="title")
        price = listing.find("span", class_="price")
        location = listing.find("span", class_="location")

        title = title.text.strip() if title else "N/A"
        price = price.text.strip() if price else "N/A"
        location = location.text.strip() if location else "N/A"

        # Data Cleaning
        price = price.replace(",", "").replace("₹", "").strip()

        properties.append([title, price, location])

    # Export to CSV
    with open("property_listings.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Property Title", "Price", "Location"])
        writer.writerows(properties)

    print(f"{len(properties)} properties saved to property_listings.csv")

else:
    print("Failed to retrieve webpage:", response.status_code)



