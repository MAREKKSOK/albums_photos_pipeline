import requests
import json

url = 'https://jsonplaceholder.typicode.com/photos'
response = requests.get(url)

response.raise_for_status()

print(response.status_code)

data_albums = response.json()

with open ('/home/marek/albums_photos_pipeline/data/raw/raw_photos.json', 'w') as file:
    json.dump(data_albums,  file, indent=4)
