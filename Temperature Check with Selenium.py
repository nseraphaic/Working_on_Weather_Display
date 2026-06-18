#libraries to make this work
import pyautogui
import requests
from bs4 import BeautifulSoup
import time

#selenium to interact with browser
from selenium import webdriver

#to allow selenium to run google chrome without the display
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

#to allow selenium to input keystrokes
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

#wait time is needed so selenium does not navigate to link of chosen location before javascript has finished loading website
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


#lists
places = [] #for website navigation
urls = [] #for data scraping

#user input to select location. proper spelling is required
place = input("Enter place: ")
places.append(place)

#running chrome without display
options = webdriver.ChromeOptions()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)

driver.get("https://forecast.weather.gov/MapClick.php")

#website navigation
for place in places:
    text_box = driver.find_element(By.NAME, "inputstring")
    text_box.send_keys(place)
    time.sleep(1)
    go_button = driver.find_element(By.NAME, "btnSearch")
    go_button.click()
WebDriverWait(driver, 3).until(ec.url_changes("https://forecast.weather.gov/MapClick.php"))

#adding url to the created urls list to scrape data
url = driver.current_url
urls.append(url)

#script for scraping information from the website
for url in urls:
    response = requests.get(url)
    if response.status_code ==200:
        soup = BeautifulSoup(response.text, "html.parser")
        #these commands find the data from the html of the website
        name = soup.find("h2", class_="panel-title")
        temp = soup.find("p", class_="myforecast-current-lrg")
        forecast = soup.find("p", class_="myforecast-current")
        tds = soup.find_all("td", attrs={"class": None})
        wind_speed = tds[1].get_text(strip=True)
        humidity = tds[0].get_text(strip=True)
        visibility = tds[4].get_text(strip=True)
        heat_index = tds[5].get_text(strip=True)
        last_update = tds[6].get_text(strip=True)

        #these commands print the data on the output screen
        print(f"\n{name.text.strip()}")
        print(f"Temperature: {temp.text.strip()}")
        print(f"Forecast: {forecast.text.capitalize()}.")
        print(f"Wind Speed: {wind_speed}")
        print(f"Humidity: {humidity}")
        print(f"Visibility: {visibility}")
        print(f"Heat Index: {heat_index}")
        print(f"Last Updated at {last_update}")

        print(url)
        print("\n")

    else:
        print("Error")

#to keep selenium running google chrome after program has run its course. python automatically manages memory by closing objects no longer in use, having a sleep timer keeps google chrome from closing for that duration.
#time.sleep(10)