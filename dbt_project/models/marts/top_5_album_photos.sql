{{ config(materialized='table')}}

WITH CTE AS (
    SELECT
        albums.user_id,
        COUNT(photos.photo_id) AS photos_count
    FROM
        {{ ref('stg_albums')}} AS albums
        JOIN {{ ref('stg_photos')}} AS photos ON albums.album_id = photos.album_id
    GROUP BY 
        albums.user_id)
SELECT
    user_id,
    photos_count
FROM
    CTE
ORDER BY
    photos_count DESC
LIMIT 5