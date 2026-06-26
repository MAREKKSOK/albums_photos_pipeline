import pandas as pd
import json

with open ('/home/marek/albums_photos_pipeline/data/raw/raw_albums.json', 'r') as file:
    data_albums = json.load(file)

df_albums = pd.json_normalize(data_albums)

df_albums = df_albums.rename(columns={'userId':'user_id','id':'album_id','title':'album_title'})

df_albums.to_csv('/home/marek/albums_photos_pipeline/data/processed/processed_albums.csv', index=False)