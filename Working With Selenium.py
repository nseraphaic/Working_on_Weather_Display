for url in urls:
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
        print("Error")


