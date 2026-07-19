# # To check programmatically:
# from urllib.robotparser import RobotFileParser
# from urllib.request import urlopen

# import requests
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry
# #rp = RobotFileParser()

# #url= 'https://hamrobazar.com/robots.txt'
# #rp.read()

# #print(urlopen(url).read().decode())
# # print(rp.can_fetch('*', 'https://example.com/products')) # True/False

# url ="http://quotes.toscrape.com/"
# headers = {
# # Tell the server you're a real browser
# 'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
# 'AppleWebKit/537.36 (KHTML, like Gecko) '
# 'Chrome/120.0.0.0 Safari/537.36',
# 'Accept': 'text/html,application/xhtml+xml;q=0.9,*/*;q=0.8',
# 'Accept-Language': 'en-US,en;q=0.9',
# 'Accept-Encoding': 'gzip, deflate',
# }
# response = requests.get(url, headers=headers, timeout=10)
# print(response)

#-------------------------------------------------------------------------------------------------------------------------------

# to extract data from website using beautifulsoup
import requests
from bs4 import BeautifulSoup
url = "http://quotes.toscrape.com/"
response = requests.get("http://quotes.toscrape.com/")
soup = BeautifulSoup(response.text, 'html.parser')
container =soup.find_all("div", class_ = "quote")
#print(container)
quotes = soup.find_all("span", class_= "text")
print(quotes)
print(len(quotes))
print(container[0])
for elements in container:
    text = elements.find('span', class_ = 'text')
    print(text.text)
    text = elements.find('small', class_ = 'author')
    print(text.text)
    text = elements.find('div', class_ = 'tags')
    print(text.contents)
    text = text.find_all("a", class_ = 'tag')
    # print(text)
    for items in text:
        print(items.text)
    print(len(container))

# to save in csv file
import csv
with open('quotes.csv', 'w', newline="", encoding = 'utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Quote', 'Author', 'Tags'])
    while url:
        # Request the page
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all quote containers
        containers = soup.find_all("div", class_="quote")

        # Extract data
        for element in containers:
            quote = element.find("span", class_="text").text
            author = element.find("small", class_="author").text
            tags = [tag.text for tag in element.find_all("a", class_="tag")]

            writer.writerow([quote, author, ", ".join(tags)])

        print(f"Scraped: {url}")

        # Find the Next button
        next_button = soup.find("li", class_="next")
        if next_button:
            next_page = next_button.find("a")["href"]
            url = "http://quotes.toscrape.com" + next_page
        else:
            url = None
       