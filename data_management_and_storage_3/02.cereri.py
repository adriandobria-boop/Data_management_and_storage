import requests
import time

url = "https://link-academy.com"

while True:
    response = requests.get(url)
    print (response)
    time.sleep(1)
    break
