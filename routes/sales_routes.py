from flask import Blueprint, jsonify

bp = Blueprint('sales_routes', __name__)


@bp.route('/api/sales', methods=['GET'])
def sales_route():
    return jsonify({'success': True, 'data': []})
