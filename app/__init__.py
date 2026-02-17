from flask import Flask

app = Flask(__name__)

def crear_app():
    app.config.from_object('configuracion.Configuracion')
    
    
    # Blueprints 
    
    from .main import main as main_blueprint
    
    app.register_blueprint(main_blueprint)
    
    return app