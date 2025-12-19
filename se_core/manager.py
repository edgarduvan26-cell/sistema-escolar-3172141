from django.contrib.auth.base_user import BaseUserManager
from django.utils.translation import gettext_lazy as _

class UsuarioManager(BaseUserManager):
    """
        clase para la personalizacion de usuarios donde el correo
        es el unico identificador para la autentificacion de un usuario
        para el aplicativo
    """
    def create_user(self, correo, password=None, **extra_fields):
        """
        esto es una funcion para crear o guardar un usuario ingresando un correo y contrseña
        
        :param self: objeto propio de la clase
        :param correo: correo elelctronico del usuario
        :param password: contraseña del usuario
        :param extra_fields: parametros adicionales
        """
        if not correo:
            raise ValueError(_('El correo es obligatorio'))
        correo= self.normalize_email(correo)
        user = self.model(correo=correo, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, correo, password=None, **extra_fields):
        """
        esta es la funcion para la creacion del superusuario
        
        :param self: objeto propio de la clase
        :param correo: correo elelctronico del superusuario
        :param password: contraseña del superusuario
        :param extra_fields: parametros adicionales
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('el superusuario debe tener el campo is_staff=True'))
        
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('el superusuario debe tener el campo is_superuser=True'))
        return self.create_user(correo, password, **extra_fields)
