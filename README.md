# Monterrosa Propiedades - Sitio Web Inmobiliario

Un sitio web profesional desarrollado en Django para la corredora de propiedades "Monterrosa Propiedades". El sistema permite la gestión completa de propiedades inmobiliarias con un diseño moderno y responsive.

## 🏠 Características Principales

### Frontend
- **Diseño Profesional**: Interfaz moderna y atractiva con colores corporativos
- **Responsive Design**: Optimizado para dispositivos móviles y desktop
- **Navegación Intuitiva**: Menú claro con acceso a todas las secciones
- **Hero Section**: Sección principal impactante con llamadas a la acción
- **Galería de Propiedades**: Visualización atractiva de propiedades disponibles
- **Filtros Avanzados**: Búsqueda por tipo, precio, ubicación y características
- **Formularios de Contacto**: Múltiples puntos de contacto para clientes

### Backend
- **Panel de Administración**: Interface completa para gestión de propiedades
- **Gestión de Propiedades**: CRUD completo con campos detallados
- **Sistema de Imágenes**: Soporte para múltiples imágenes por propiedad
- **Formularios de Contacto**: Gestión de consultas de clientes
- **Filtros y Búsquedas**: Sistema robusto de filtrado
- **Configuración Flexible**: Fácil personalización de contenido

### Funcionalidades
- ✅ Registro y gestión de propiedades
- ✅ Galería de imágenes múltiples por propiedad
- ✅ Sistema de filtros avanzados
- ✅ Formularios de contacto
- ✅ Panel de administración completo
- ✅ Diseño responsive
- ✅ SEO optimizado
- ✅ Páginas institucionales (Sobre Nosotros, Servicios, Contacto)

## 🛠️ Tecnologías Utilizadas

- **Backend**: Django 5.2.6
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Base de Datos**: SQLite (desarrollo) / PostgreSQL (producción recomendada)
- **Imágenes**: Pillow para procesamiento de imágenes
- **Formularios**: Django Crispy Forms
- **Iconos**: Font Awesome
- **Fuentes**: Google Fonts (Poppins)

## 📋 Requisitos del Sistema

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (para clonar el repositorio)

## 🚀 Instalación y Configuración

### 1. Clonar el Repositorio
```bash
git clone <url-del-repositorio>
cd monterrosa_propiedades
```

### 2. Crear Entorno Virtual
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar Dependencias
```bash
pip install django pillow django-crispy-forms crispy-bootstrap5
```

### 4. Configurar Base de Datos
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear Superusuario
```bash
python manage.py createsuperuser
```

### 6. Ejecutar Servidor de Desarrollo
```bash
python manage.py runserver
```

El sitio estará disponible en: `http://localhost:8000`
Panel de administración: `http://localhost:8000/admin`

## 📁 Estructura del Proyecto

```
monterrosa_propiedades/
├── monterrosa_propiedades/          # Configuración principal del proyecto
│   ├── __init__.py
│   ├── settings.py                  # Configuraciones del proyecto
│   ├── urls.py                      # URLs principales
│   └── wsgi.py                      # Configuración WSGI
├── properties/                      # Aplicación principal
│   ├── migrations/                  # Migraciones de base de datos
│   ├── __init__.py
│   ├── admin.py                     # Configuración del panel admin
│   ├── apps.py                      # Configuración de la aplicación
│   ├── forms.py                     # Formularios
│   ├── models.py                    # Modelos de datos
│   ├── urls.py                      # URLs de la aplicación
│   └── views.py                     # Vistas
├── templates/                       # Plantillas HTML
│   ├── base.html                    # Plantilla base
│   └── properties/                  # Plantillas específicas
│       ├── home.html                # Página principal
│       ├── property_list.html       # Lista de propiedades
│       ├── property_detail.html     # Detalle de propiedad
│       ├── contact.html             # Página de contacto
│       ├── about.html               # Sobre nosotros
│       └── services.html            # Servicios
├── static/                          # Archivos estáticos (CSS, JS, imágenes)
├── media/                           # Archivos subidos por usuarios
├── manage.py                        # Script de gestión de Django
└── README.md                        # Este archivo
```

## 🎨 Personalización

### Colores Corporativos
Los colores principales están definidos en el CSS:
- **Verde Principal**: #2d5a3d
- **Verde Secundario**: #f4a261
- **Gris Claro**: #f8f9fa

### Modificar Contenido
1. **Información de la empresa**: Editar templates en `templates/properties/`
2. **Datos de contacto**: Actualizar en `templates/properties/contact.html`
3. **Servicios**: Modificar `templates/properties/services.html`
4. **Sobre nosotros**: Editar `templates/properties/about.html`

### Agregar Nuevos Campos
1. Modificar `models.py` para agregar campos al modelo Property
2. Crear y aplicar migraciones: `python manage.py makemigrations && python manage.py migrate`
3. Actualizar `admin.py` para mostrar los nuevos campos
4. Modificar templates según sea necesario

## 📊 Gestión de Propiedades

### Agregar Propiedades
1. Acceder al panel de administración: `/admin`
2. Ir a "Properties" > "Propiedades" > "Añadir"
3. Completar todos los campos requeridos
4. Subir imagen principal y imágenes adicionales
5. Guardar la propiedad

### Campos Disponibles
- **Información Básica**: Título, descripción, tipo de propiedad
- **Precios**: Venta y/o alquiler
- **Ubicación**: Dirección, barrio, ciudad
- **Características**: Dormitorios, baños, áreas, estacionamiento
- **Amenidades**: Piscina, jardín, terraza, balcón, ascensor, seguridad
- **Contacto**: Teléfono y email específicos (opcional)
- **Configuración**: Destacada, activa

### Gestión de Imágenes
- **Imagen Principal**: Se muestra en listados y como imagen destacada
- **Imágenes Adicionales**: Galería completa en la página de detalle
- **Formatos Soportados**: JPG, PNG, WebP
- **Optimización**: Las imágenes se redimensionan automáticamente

## 🌐 Despliegue en Producción

### Configuraciones Recomendadas

#### 1. Variables de Entorno
Crear archivo `.env` con:
```
SECRET_KEY=tu-clave-secreta-muy-segura
DEBUG=False
ALLOWED_HOSTS=tu-dominio.com,www.tu-dominio.com
DATABASE_URL=postgresql://usuario:password@localhost/monterrosa_db
```

#### 2. Base de Datos PostgreSQL
```python
# En settings.py para producción
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'monterrosa_db',
        'USER': 'tu_usuario',
        'PASSWORD': 'tu_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### 3. Archivos Estáticos
```bash
python manage.py collectstatic
```

#### 4. Servidor Web
Configurar con Nginx + Gunicorn o Apache + mod_wsgi

### Servicios de Hosting Recomendados
- **DigitalOcean**: Droplets con Ubuntu
- **Heroku**: Despliegue fácil con PostgreSQL
- **AWS**: EC2 + RDS
- **PythonAnywhere**: Hosting especializado en Python

## 🔧 Mantenimiento

### Respaldos
- **Base de Datos**: `python manage.py dumpdata > backup.json`
- **Archivos Media**: Respaldar carpeta `media/`
- **Código**: Usar control de versiones (Git)

### Actualizaciones
1. Respaldar base de datos y archivos
2. Actualizar código
3. Ejecutar migraciones: `python manage.py migrate`
4. Recolectar archivos estáticos: `python manage.py collectstatic`
5. Reiniciar servidor web

### Monitoreo
- Revisar logs de Django y servidor web
- Monitorear uso de disco (imágenes)
- Verificar rendimiento de base de datos

## 🐛 Solución de Problemas

### Problemas Comunes

#### Error de Imágenes
```bash
# Verificar permisos de carpeta media
chmod 755 media/
chown -R www-data:www-data media/
```

#### Error de Base de Datos
```bash
# Recrear migraciones
python manage.py makemigrations --empty properties
python manage.py migrate
```

#### Error de Archivos Estáticos
```bash
# Recolectar archivos estáticos
python manage.py collectstatic --clear
```

## 📞 Soporte

Para soporte técnico o consultas sobre el desarrollo:
- **Desarrollador**: [Tu nombre/empresa]
- **Email**: [tu-email@ejemplo.com]
- **Documentación**: Este archivo README.md

## 📄 Licencia

Este proyecto fue desarrollado específicamente para Monterrosa Propiedades. Todos los derechos reservados.

---

**Monterrosa Propiedades** - Tu hogar ideal te espera

