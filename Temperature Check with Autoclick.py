#libraries to make this work
import pyautogui
import requests
from bs4 import BeautifulSoup

#selenium to interact with browser
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


#old method of doing this: for url in ["https://forecast.weather.gov/MapClick.php?lat=35.468494&lon=-97.521264", "https://forecast.weather.gov/MapClick.php?lat=35.221051&lon=-97.445943", "https://forecast.weather.gov/MapClick.php?lat=36.1553&lon=-95.9921"]:
places = []
place = input("Enter place: ")
places.append(place)
pyautogui.click(25, 275)
pyautogui.write(place)
pyautogui.click(170, 284, 2)


for place in places:
    response = requests.get(url) #no url to get the data from now that I changed it to use autoscripting. find some way to get the url so that it can be added to a list, and its data found instantly.
    if response.status_code ==200:
        soup = BeautifulSoup(response.text, "html.parser")
        temp = soup.find("p", class_="myforecast-current-lrg")
        name = soup.find("h2", class_="panel-title")
    if temp:
        print(name.text.strip())
        print(temp.text.strip())
        print(url)
        print("\n")

    else:
        print("Idk bruh")


