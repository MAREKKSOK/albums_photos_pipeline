SELECT
    photo_id,
    album_id,
    photo_title,
    updated_at,
    created_at
FROM
    {{ source('raw','raw_photos')}}