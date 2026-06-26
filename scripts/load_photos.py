import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
import logging

logging.basicConfig(
    filename='/home/marek/albums_photos_pipeline/logs/log_photos.log',
    level=logging.INFO,
    format=f'%(asctime)s - %(levelname)s - %(message)s')

logging.info('Rozpoczecie wczytywania pliku csv')

df_photos = pd.read_csv('/home/marek/albums_photos_pipeline/data/processed/processed_photos.csv')

logging.info('Pliku csv zostal wczytany')

conn = psycopg2.connect(
    host='localhost',
    dbname='albums_photos_db',
    user='marek',
    password='marek',
    port=5435)

cur = conn.cursor()

logging.info('Udane polaczenie z PostgeSQL')

columns = ', '.join(df_photos.columns)
rows = df_photos.values.tolist()

update_columns = [
    col for col in df_photos.columns
    if col not in ['photo_id','created_at','updated_at']]

update_sql = ', '.join(
    f'{col} = EXCLUDED.{col}'
    for col in update_columns)

where_sql = ' OR '.join(
    f'raw_photos.{col} IS DISTINCT FROM EXCLUDED.{col}'
    for col in update_columns)

sql = f'''
    INSERT INTO raw_photos ({columns})
    VALUES %s
    ON CONFLICT (photo_id) DO UPDATE SET
        {update_sql},
        updated_at = CURRENT_TIMESTAMP
    WHERE {where_sql}
'''

try:
    execute_values(cur, sql, rows)
    conn.commit()
    logging.info('Dane zostaly zaladowane do postgreSQL')
except Exception as e:
    conn.rollback()
    logging.error(f'Dane nie zostaly zaladowane, powod - {e}')
finally:
    cur.close()
    conn.close()