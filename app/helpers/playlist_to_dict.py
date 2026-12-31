

def playlist_to_dict(row):
    return {
        "id": row.id,
        "name": row.name,
        "description": row.description,
        "created_at": row.created_at,
        "user_id": row.user_id
    }