from app.extensions import db
from app.models import Playlist
from sqlalchemy.exc import IntegrityError
from app.helpers.playlist_to_dict import playlist_to_dict

def get_all_playlists(user_id, page, per_page):
    offset = (page -1) * per_page
    playlists = (Playlist.query
                 .filter_by(user_id=user_id)
                 .order_by(Playlist.id)
                 .limit(per_page)
                 .offset(offset)
                 .all()
                )
    total = Playlist.query.filter_by(user_id=user_id).count()
    return [playlist_to_dict(p) for p in playlists], total

def create_playlist(user_id, data):
    playlist = Playlist(
        name = data.get("name"),
        description = data.get("description"),
    )
    playlist.user_id = user_id
    try:
        db.session.add(playlist)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return None
    return playlist

def get_playlist_by_id(playlist_id):
    playlist = Playlist.query.filter_by(id=playlist_id).first()
    return playlist

def update_playlist_by_id(playlist_id, data):
    playlist = Playlist.query.filter_by(id=playlist_id).first()
    if not playlist:
        return None

    if "name" in data:
        playlist.name = data["name"]
    if "description" in data:
        playlist.description = data["description"]
    db.session.commit()

    return playlist

def delete_playlist_by_id(user_id, playlist_id):
    playlist = Playlist.query.filter_by(id=playlist_id, user_id=user_id).first()
    if not playlist:
        return None
    db.session.delete(playlist)
    db.session.commit()
    return True
