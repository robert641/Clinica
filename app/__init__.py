from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
db = SQLAlchemy()
migrate = Migrate()

def crear_app():
    
    app.config.from_object('configuracion.Configuracion') ## Esta siempre va primero antes de inicializar las base de datos u otra cosas
    db.init_app(app)
    migrate.init_app(app, db)
    
    
    # Blueprints 
    from . import models ## ESTO ES IMPORTANTE PARA INICIALIZAR LAS MIGRACIONES
    
    from .main import main as main_blueprint
    
    app.register_blueprint(main_blueprint)
    
    return app