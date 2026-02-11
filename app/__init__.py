import os
from flask import Flask

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    if test_config is None:
        app.config.from_mapping(
            SECRET_KEY=os.environ.get('SECRET_KEY', 'dev'),
            DB_HOST=os.environ.get('DB_HOST', 'localhost'),
            DB_USER=os.environ.get('DB_USER', 'user'),
            DB_PASSWORD=os.environ.get('DB_PASSWORD', 'password'),
            DB_NAME=os.environ.get('DB_NAME', 'business_insights'),
        )
    else:
        app.config.from_mapping(test_config)

    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize Database Connection Pool
    from app.dao.base_dao import BaseDAO
    BaseDAO.init_pool(app.config)

    # Register Blueprints
    from app.controllers.api_controller import bp as api_bp
    from app.controllers.view_controller import bp as view_bp
    
    app.register_blueprint(api_bp)
    app.register_blueprint(view_bp)

    return app
