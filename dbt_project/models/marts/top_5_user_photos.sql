{{ config(materialized='table')}}

WITH CTE AS (
    SELECT
        photo_id,
        COUNT(*) AS photos_count
    FROM
        {{ ref('stg_photos')}}
    GROUP BY 
        photo_id)
SELECT
    photo_id,
    photos_count
FROM
    CTE
ORDER BY
    photos_count DESC
LIMIT 5