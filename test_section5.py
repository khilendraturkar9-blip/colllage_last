# Section 5 — API and Web Scraping:
# Q10. API Task:

import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url)

    if response.status_code == 200:

        users = response.json()

        print("User Details:")
        for user in users:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print("----------------")

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Total number of users fetched:", len(users))

    else:
        print("API Error. Status Code:", response.status_code)


except requests.exceptions.RequestException:
    print("Network error occurred!")

except json.JSONDecodeError:
    print("Invalid JSON response!")

except Exception as e:
    print("Something went wrong:", e)


# Q11. Web Scraping Task:
import requests
from bs4 import BeautifulSoup
import json

url = "http://quotes.toscrape.com"

try:
    response = requests.get(url)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        quotes_data = []

        quotes = soup.find_all("div", class_="quote")

        for quote in quotes:
            text = quote.find("span", class_="text").text
            author = quote.find("small", class_="author").text

            quotes_data.append({
                "quote": text,
                "author": author
            })

        # Print only Albert Einstein quotes
        print("Albert Einstein Quotes:")
        print("------------------------")

        count = 1
        for q in quotes_data:
            if q["author"] == "Albert Einstein":
                print(count, q["quote"])
                count += 1


        # Save all quotes to JSON
        with open("quotes.json", "w") as file:
            json.dump(quotes_data, file, indent=4)

        print("\nTotal number of quotes scraped:", len(quotes_data))

    else:
        print("Website error:", response.status_code)


except requests.exceptions.RequestException:
    print("Network error!")

except Exception as e:
    print("Error:", e)