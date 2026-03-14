from flask import Blueprint, request, jsonify, abort
from storage import create_ad, get_ad, update_ad, delete_ad, list_ads

bp = Blueprint('ads', __name__, url_prefix='/api/ads')

@bp.route('', methods=['POST'])
def create():
    """Создание нового объявления"""
    data = request.get_json()
    if not data or not all(k in data for k in ('title', 'description', 'owner')):
        return jsonify({'error': 'Missing fields'}), 400

    ad = create_ad(data)
    return jsonify(ad.to_dict()), 201

@bp.route('/<int:ad_id>', methods=['GET'])
def get(ad_id):
    """Получение объявления по ID"""
    ad = get_ad(ad_id)
    if ad is None:
        abort(404, description="Ad not found")
    return jsonify(ad.to_dict())

@bp.route('/<int:ad_id>', methods=['PUT'])
def update(ad_id):
    """Полное или частичное обновление объявления"""
    ad = get_ad(ad_id)
    if ad is None:
        abort(404, description="Ad not found")
    data = request.get_json()
    updated_ad = update_ad(ad_id, data)
    return jsonify(updated_ad.to_dict())

@bp.route('/<int:ad_id>', methods=['DELETE'])
def delete(ad_id):
    """Удаление объявления"""
    if delete_ad(ad_id) is None:
        abort(404, description="Ad not found")
    return '', 204   # No Content

@bp.route('', methods=['GET'])
def list_all():
    """Получение списка всех объявлений (опционально)"""
    ads = [ad.to_dict() for ad in list_ads()]
    return jsonify(ads)

