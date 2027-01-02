from flask import Blueprint, current_app, jsonify, request, g
from app.helpers.token_required import token_required
from app.helpers.playlist_to_dict import playlist_to_dict
from app.services.playlist_service import (create_playlist,
                                           get_all_playlists,
                                           get_playlist_by_id,
                                           update_playlist_by_id,
                                           delete_playlist_by_id
                                           )
import math

playlist_bp = Blueprint("playlist", __name__)

@playlist_bp.get("/playlist")
@token_required
def get_playlist():
    page = request.args.get("page", default=1, type=int) 
    per_page = request.args.get("per_page", default=10, type=int)

    if page < 1 or per_page < 1 or per_page > 50:
        return jsonify({
            "error": "validation_error",
            "message": "page and per_page must be positive numbers, and per_page must be smaller than 50"
        }), 400

    playlists, total = get_all_playlists(g.user_id, page, per_page)
    pages = math.ceil(total / per_page) if total > 0 else 0

    return jsonify({
        "page": page,
        "per_page": per_page,
        "total": total,
        "pages": pages,
        "items": playlists
    }), 200

@playlist_bp.post("/playlist")
@token_required
def create_new_playlist():
    data = request.get_json()
    if not data:
        return jsonify({
            "error": "validation_error",
            "message": "no data present"
        }), 400
    name = data.get("name")
    description = data.get("description")
    if not name:
        return jsonify({
            "error": "validation_error",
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
            "error": "validation_error",
            "message": "playlist cannot be empty"
        }), 400
    playlist_json = {
        "id": new_playlist.id,
        "name": new_playlist.name,
        "description": new_playlist.description,
        "user_id": new_playlist.user_id
    }
    return jsonify(playlist_json), 201

@playlist_bp.get("/playlist/<int:playlist_id>")
@token_required
def view_playlist_by_id(playlist_id):
    user_id = g.user_id
    row = get_playlist_by_id(playlist_id)

    if row is None:
        return jsonify({
            "error": "not_found",
            "message": "Playlist not found"
        }), 404
    
    if row.user_id != user_id:
        return jsonify({
            "error": "authorization_error",
            "message": "You do not own this playlist"
        }), 403
        
    row_json = {
        "id": row.id,
        "name": row.name,
        "description": row.description,
        "user_id": row.user_id
    }
    return jsonify(row_json), 200

@playlist_bp.patch("/playlist/<int:playlist_id>")
@token_required
def update_playlist(playlist_id):
    data = request.get_json()
    user_id = g.user_id

    if not data:
        return jsonify({
            "error": "validation_error",
            "message": "no data to update"
        }), 400
        
    user_playlist = get_playlist_by_id(playlist_id)
    if user_playlist is None:
        return jsonify({
            "error": "not_found",
            "message": "playlist not found"
        }), 404
        
    if user_playlist.user_id != user_id:
        return jsonify({
            "error": "authorization_error",
            "message": "you do not own this playlist"
        }), 403

    updatable_fields = ("name", "description")
    if not any(field in data for field in updatable_fields):
        return jsonify({
            "error": "validation_error",
            "message": "no data to update"
        }), 400

    updated_playlist = update_playlist_by_id(playlist_id, data)
    return jsonify(playlist_to_dict(updated_playlist)), 200

@playlist_bp.delete("/playlist/<int:playlist_id>")
@token_required
def delete_playlist(playlist_id):
    user_id = g.user_id
    user_playlist = get_playlist_by_id(playlist_id)
    if user_playlist is None:
        return jsonify({
            "error": "not_found",
            "message": "playlist not found"
        }), 404
    if user_playlist.user_id != user_id:
        return jsonify({
            "error": "authorization_error",
            "message": "you do not own this playlist"
        }), 403
    delete_playlist_by_id(user_playlist)

    return "", 204