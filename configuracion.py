import os 
from dotenv import load_dotenv

load_dotenv()

class Configuracion:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    basedir = os.path.abspath(os.path.dirname(__file__))
    
    instance_dir = os.path.join(basedir, 'instance')
    os.makedirs(instance_dir, exist_ok=True)
    
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URI') or 'sqlite:///' + os.path.join(basedir, 'instance', 'site.db') #os.environ.get('DATABASE_URI') es para cuando quieras usar una base de datos diferente que necesite credenciales entonces iria en el .env
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False