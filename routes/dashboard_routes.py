from flask import Blueprint, jsonify

bp = Blueprint('dashboard_routes', __name__)


@bp.route('/api/dashboard', methods=['GET'])
def dashboard_route():
    return jsonify({'success': True, 'data': {'message': 'Dashboard route active'}})
