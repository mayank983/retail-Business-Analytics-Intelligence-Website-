from flask import Blueprint, jsonify

bp = Blueprint('product_routes', __name__)


@bp.route('/api/products', methods=['GET'])
def products_route():
    return jsonify({'success': True, 'data': []})
