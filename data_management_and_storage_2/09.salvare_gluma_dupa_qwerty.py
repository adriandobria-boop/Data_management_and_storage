import json
import requests

while qwery_term := input("Care este urmatorul termen  \n"):
    base_url = "https://icanhazdadjoke.com/"
    search_path = "search"
    
    search_url = base_url + search_path
    
    response = requests.get(search_url, params={"term": qwery_term}, headers={"Accept": "application/json"})
    response = response.json()
    
    if response["results"]:
        joke_id = response["results"][0]["id"]
        joke_image_url = f"https://icanhazdadjoke.com/j/{joke_id}.png"
        response = requests.get(joke_image_url)
        
        with open(f"09.joke_{qwery_term}.png", "wb") as file_writer:
            file_writer.write(response.content)