from flask import Blueprint, current_app, jsonify, request, g
from app.helpers.token_required import token_required
from app.services.playlist_service import create_playlist, get_all_playlists

playlist_bp = Blueprint("playlist", __name__)

@playlist_bp.get("/playlist")
@token_required
def get_playlist():
    playlists = get_all_playlists(g.user_id)
    return jsonify(playlists)

@playlist_bp.post("/playlist")
@token_required
def create_new_playlist():
    data = request.get_json()
    name = data.get("name")
    description = data.get("description")
    if not data or not name:
        return jsonify({
            "error": "Missing fields",
            "message": "name is required"
        }), 400
    user_id = g.user_id
    playlist_data = {
        "name": name,
        "description": description
    }
    new_playlist = create_playlist(user_id, playlist_data)
    if new_playlist is None:
        return jsonify({
            "error": "missing playlist data",
            "message": "playlist cannot be empty"
        }), 400
    playlist_json = {
        "id": new_playlist.id,
        "name": new_playlist.name,
        "description": new_playlist.description,
        "user_id": new_playlist.user_id
    }
    return jsonify(playlist_json), 201

