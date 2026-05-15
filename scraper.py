import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request to website
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, 'html.parser')

# Find all book containers
books = soup.find_all('article', class_='product_pod')

# Empty list to store data
data = []

# Loop through each book
for book in books:

    # Extract title
    title = book.h3.a['title']

    # Extract price
    price = book.find('p', class_='price_color').text

    # Store in dictionary
    data.append({
        'Title': title,
        'Price': price
    })

# Convert into DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('books_data.csv', index=False)

# Print data
print(df)

print("Data saved successfully!")