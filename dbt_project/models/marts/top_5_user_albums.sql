{{ config(materialized='table')}}

WITH CTE AS (
    SELECT
        user_id,
        COUNT(*) AS albums_count
    FROM
        {{ ref('stg_albums')}}
    GROUP BY 
        user_id)
SELECT
    user_id,
    albums_count
FROM
    CTE
ORDER BY
    albums_count DESC
LIMIT 5