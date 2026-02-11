from flask import Blueprint, jsonify

bp = Blueprint('api', __name__, url_prefix='/api')

@bp.route('/health')
def health():
    return jsonify({'status': 'ok'})

@bp.route('/ingest', methods=['POST'])
def ingest_data():
    from app.services.ingestion_service import IngestionService
    try:
        service = IngestionService()
        count = service.generate_mock_data(1000)
        return jsonify({'message': f'Successfully ingested {count} records'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/analytics/sales-by-region')
def sales_by_region():
    from app.services.analytics_service import AnalyticsService
    try:
        service = AnalyticsService()
        data = service.get_sales_by_region()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/analytics/sales-by-category')
def sales_by_category():
    from app.services.analytics_service import AnalyticsService
    try:
        service = AnalyticsService()
        data = service.get_sales_by_category()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/analytics/monthly-trend')
def monthly_trend():
    from app.services.analytics_service import AnalyticsService
    try:
        service = AnalyticsService()
        data = service.get_monthly_trend()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

