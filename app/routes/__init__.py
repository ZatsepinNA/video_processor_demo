from flask import Flask

from . import auth, dashboard, index, processing

def register_routes(app: Flask) -> None:
    index.init_app(app)
    auth.init_app(app)
    dashboard.init_app(app)
    processing.init_app(app)





