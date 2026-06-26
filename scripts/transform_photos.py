import pandas as pd
import json

with open ('/home/marek/albums_photos_pipeline/data/raw/raw_photos.json', 'r') as file:
    data_photos = json.load(file)

df_photos = pd.json_normalize(data_photos)

df_photos = df_photos.rename(columns={'albumId':'album_id','id':'photo_id','title':'photo_title'})

df_photos = df_photos[['album_id','photo_id','photo_title']]

df_photos.to_csv('/home/marek/albums_photos_pipeline/data/processed/processed_photos.csv', index=False)
