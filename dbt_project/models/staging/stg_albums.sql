SELECT
    user_id,
    album_id,
    album_title,
    updated_at,
    created_at
FROM
    {{ source('raw','raw_albums')}}