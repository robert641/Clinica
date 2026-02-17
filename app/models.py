from . import db
from datetime import datetime
from flask_login import UserMixin



class Usuario(db.Model, UserMixin):
    __tablename__ = 'usuarios'
    
    usuario_id = db.Column(db.Integer, primary_key=True)
    correo = db.Column(db.String(255), nullable=False, unique=True)
    contraseña_hash = db.Column(db.String(128), nullable=False, unique=False)
    ultimo_acceso = db.Column(db.DateTime, nullable=True, default=None)
    
    roles = db.relationship('UsuarioRoles', back_populates='usuario')
    
    def get_id(self):
        return str(self.usuario_id)
    
    def __repr__(self):
        return f'correo: {self.correo}'
    

class Roles(db.Model):
    __tablename__ = 'roles'
    
    rol_id = db.Column(db.Integer, primary_key=True)
    nombre_rol = db.Column(db.String(28), unique=True, nullable=False)
    descripcion = db.Column(db.Text, unique=False, nullable=False)
    
    usuarios = db.relationship('UsuarioRoles', back_populates='rol')
    
    def __repr__(self):
        return f'nombre del rol: {self.nombre_rol}'
    
class UsuarioRoles(db.Model): # Tabla intermedia
    __tablaname__ = 'usuario_roles'
    
    usuario_id = db.Column(db.Integer,db.ForeignKey('usuarios.usuario_id'), primary_key=True)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.rol_id'), primary_key=True)
    
    usuario = db.relationship('Usuario', back_populates='roles')
    rol = db.relationship('UsuarioRoles', back_populates='usuarios')
