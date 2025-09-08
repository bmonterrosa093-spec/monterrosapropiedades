# Guía Rápida de Instalación - Monterrosa Propiedades

## Instalación Rápida (5 minutos)

### 1. Requisitos Previos
- Python 3.8+ instalado
- pip actualizado
- Git instalado

### 2. Comandos de Instalación
```bash
# Clonar el proyecto
git clone <url-del-repositorio>
cd monterrosa_propiedades

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar base de datos
python manage.py makemigrations
python manage.py migrate

# Crear superusuario (seguir instrucciones)
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

### 3. Acceso al Sistema
- **Sitio Web**: http://localhost:8000
- **Panel Admin**: http://localhost:8000/admin

## Configuración para Producción

### 1. Variables de Entorno
Crear archivo `.env` en la raíz del proyecto:
```
SECRET_KEY=tu-clave-secreta-muy-larga-y-segura
DEBUG=False
ALLOWED_HOSTS=tu-dominio.com,www.tu-dominio.com
```

### 2. Base de Datos PostgreSQL
```bash
# Instalar PostgreSQL
sudo apt-get install postgresql postgresql-contrib

# Crear base de datos
sudo -u postgres createdb monterrosa_db
sudo -u postgres createuser monterrosa_user

# Instalar adaptador Python
pip install psycopg2-binary
```

### 3. Servidor Web (Nginx + Gunicorn)
```bash
# Instalar Gunicorn
pip install gunicorn

# Instalar Nginx
sudo apt-get install nginx

# Configurar archivos estáticos
python manage.py collectstatic
```

### 4. Configuración de Nginx
Crear archivo `/etc/nginx/sites-available/monterrosa`:
```nginx
server {
    listen 80;
    server_name tu-dominio.com www.tu-dominio.com;

    location /static/ {
        alias /path/to/monterrosa_propiedades/static/;
    }

    location /media/ {
        alias /path/to/monterrosa_propiedades/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 5. Servicio Systemd
Crear archivo `/etc/systemd/system/monterrosa.service`:
```ini
[Unit]
Description=Monterrosa Propiedades Django App
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/monterrosa_propiedades
Environment="PATH=/path/to/monterrosa_propiedades/venv/bin"
ExecStart=/path/to/monterrosa_propiedades/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:8000 monterrosa_propiedades.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
```

## Primeros Pasos Después de la Instalación

### 1. Configurar Información de la Empresa
- Editar templates en `templates/properties/`
- Actualizar datos de contacto
- Personalizar colores y logos

### 2. Agregar Primera Propiedad
1. Ir a http://localhost:8000/admin
2. Iniciar sesión con superusuario
3. Ir a "Properties" > "Propiedades" > "Añadir"
4. Completar información y subir imágenes
5. Marcar como "Activa" y "Destacada"

### 3. Personalizar Contenido
- **Página Principal**: `templates/properties/home.html`
- **Sobre Nosotros**: `templates/properties/about.html`
- **Servicios**: `templates/properties/services.html`
- **Contacto**: `templates/properties/contact.html`

### 4. Configurar Email (Opcional)
En `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'tu-email@gmail.com'
EMAIL_HOST_PASSWORD = 'tu-password-de-aplicacion'
```

## Solución de Problemas Rápida

### Error: "No module named 'crispy_forms'"
```bash
pip install django-crispy-forms crispy-bootstrap5
```

### Error: "ALLOWED_HOSTS"
En `settings.py`, agregar:
```python
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'tu-dominio.com']
```

### Error: Imágenes no se muestran
```bash
# Verificar configuración de media
python manage.py collectstatic
chmod 755 media/
```

### Error: Base de datos bloqueada
```bash
# Cerrar todas las conexiones y reiniciar
python manage.py migrate --run-syncdb
```

## Contacto de Soporte

Para problemas técnicos o consultas:
- Revisar el archivo README.md completo
- Verificar logs: `python manage.py runserver --verbosity=2`
- Contactar al desarrollador: [email de soporte]

---
¡Listo para usar! 🚀

