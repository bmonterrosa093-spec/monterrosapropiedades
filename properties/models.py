from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from PIL import Image
import os

class Property(models.Model):
    PROPERTY_TYPES = [
        ('casa', 'Casa'),
        ('departamento', 'Departamento'),
        ('terreno', 'Terreno'),
        ('local', 'Local Comercial'),
        ('oficina', 'Oficina'),
    ]
    
    TRANSACTION_TYPES = [
        ('venta', 'Venta'),
        ('alquiler', 'Alquiler'),
        ('ambos', 'Venta/Alquiler'),
    ]
    
    # Información básica
    title = models.CharField(max_length=200, verbose_name="Título")
    description = models.TextField(verbose_name="Descripción")
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES, verbose_name="Tipo de Propiedad")
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES, verbose_name="Tipo de Transacción")
    
    # Precios
    price_sale = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name="Precio de Venta")
    price_rent = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Precio de Alquiler")
    
    # Ubicación
    address = models.CharField(max_length=300, verbose_name="Dirección")
    neighborhood = models.CharField(max_length=100, verbose_name="Barrio/Zona")
    city = models.CharField(max_length=100, default="", verbose_name="Ciudad")
    latitude = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True, verbose_name="Latitud")
    longitude = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True, verbose_name="Longitud")
    
    # Características
    bedrooms = models.PositiveIntegerField(null=True, blank=True, verbose_name="Dormitorios")
    bathrooms = models.PositiveIntegerField(null=True, blank=True, verbose_name="Baños")
    area_total = models.PositiveIntegerField(null=True, blank=True, verbose_name="Área Total (m²)")
    area_built = models.PositiveIntegerField(null=True, blank=True, verbose_name="Área Construida (m²)")
    parking_spaces = models.PositiveIntegerField(default=0, verbose_name="Espacios de Estacionamiento")
    
    # Características adicionales
    has_pool = models.BooleanField(default=False, verbose_name="Piscina")
    has_garden = models.BooleanField(default=False, verbose_name="Jardín")
    has_terrace = models.BooleanField(default=False, verbose_name="Terraza")
    has_balcony = models.BooleanField(default=False, verbose_name="Balcón")
    has_elevator = models.BooleanField(default=False, verbose_name="Ascensor")
    has_security = models.BooleanField(default=False, verbose_name="Seguridad 24h")
    
    # Imagen principal
    main_image = models.ImageField(upload_to='properties/', null=True, blank=True, verbose_name="Imagen Principal")
    
    # Metadatos
    is_featured = models.BooleanField(default=False, verbose_name="Propiedad Destacada")
    is_active = models.BooleanField(default=True, verbose_name="Activa")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Última Actualización")
    
    # Información de contacto específica (opcional)
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="Teléfono de Contacto")
    contact_email = models.EmailField(blank=True, verbose_name="Email de Contacto")
    
    class Meta:
        verbose_name = "Propiedad"
        verbose_name_plural = "Propiedades"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.get_property_type_display()}"
    
    def get_absolute_url(self):
        return reverse('property_detail', kwargs={'pk': self.pk})
    
    def get_price_display(self):
        """Retorna el precio formateado según el tipo de transacción"""
        if self.transaction_type == 'venta' and self.price_sale:
            return f"${self.price_sale:,.0f}"
        elif self.transaction_type == 'alquiler' and self.price_rent:
            return f"${self.price_rent:,.0f}/mes"
        elif self.transaction_type == 'ambos':
            prices = []
            if self.price_sale:
                prices.append(f"Venta: ${self.price_sale:,.0f}")
            if self.price_rent:
                prices.append(f"Alquiler: ${self.price_rent:,.0f}/mes")
            return " | ".join(prices)
        return "Consultar precio"
    
    def get_coordinates(self):
        """Obtiene las coordenadas de la propiedad usando geocodificación"""
        if self.latitude and self.longitude:
            return float(self.latitude), float(self.longitude)
        
        # Intentar geocodificar la dirección
        import requests
        import time
        
        try:
            # Construir la dirección completa
            full_address = f"{self.address}, {self.neighborhood}, {self.city}"
            
            # Usar Nominatim de OpenStreetMap (gratuito)
            url = "https://nominatim.openstreetmap.org/search"
            params = {
                'q': full_address,
                'format': 'json',
                'limit': 1,
                'addressdetails': 1
            }
            
            headers = {
                'User-Agent': 'MonterrosaProperties/1.0'
            }
            
            response = requests.get(url, params=params, headers=headers, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data:
                    lat = float(data[0]['lat'])
                    lon = float(data[0]['lon'])
                    
                    # Guardar las coordenadas
                    self.latitude = lat
                    self.longitude = lon
                    self.save(update_fields=['latitude', 'longitude'])
                    
                    return lat, lon
            
            # Si no se encuentra la dirección exacta, intentar con la ciudad
            city_params = {
                'q': self.city,
                'format': 'json',
                'limit': 1
            }
            
            time.sleep(1)  # Respetar límites de la API
            response = requests.get(url, params=city_params, headers=headers, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data:
                    lat = float(data[0]['lat'])
                    lon = float(data[0]['lon'])
                    return lat, lon
                    
        except Exception as e:
            print(f"Error en geocodificación: {e}")
        
        # Coordenadas por defecto (centro de una ciudad genérica)
        return -34.6037, -58.3816  # Buenos Aires como ejemplo
    
    def get_map_zoom(self):
        """Determina el nivel de zoom del mapa según si tiene coordenadas exactas"""
        if self.latitude and self.longitude:
            return 16  # Zoom alto para dirección exacta
        return 12  # Zoom medio para ciudad/área general
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        
        # Redimensionar imagen principal si es muy grande
        if self.main_image:
            img_path = self.main_image.path
            if os.path.exists(img_path):
                with Image.open(img_path) as img:
                    if img.height > 800 or img.width > 1200:
                        # Mantener proporción
                        img.thumbnail((1200, 800), Image.Resampling.LANCZOS)
                        img.save(img_path, optimize=True, quality=85)


class PropertyImage(models.Model):
    """Modelo para imágenes adicionales de propiedades"""
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images', verbose_name="Propiedad")
    image = models.ImageField(upload_to='properties/gallery/', verbose_name="Imagen")
    caption = models.CharField(max_length=200, blank=True, verbose_name="Descripción")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")
    
    class Meta:
        verbose_name = "Imagen de Propiedad"
        verbose_name_plural = "Imágenes de Propiedades"
        ordering = ['order']
    
    def __str__(self):
        return f"Imagen de {self.property.title}"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        
        # Redimensionar imagen si es muy grande
        if self.image:
            img_path = self.image.path
            if os.path.exists(img_path):
                with Image.open(img_path) as img:
                    if img.height > 800 or img.width > 1200:
                        img.thumbnail((1200, 800), Image.Resampling.LANCZOS)
                        img.save(img_path, optimize=True, quality=85)


class Contact(models.Model):
    """Modelo para consultas de contacto"""
    name = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Teléfono")
    message = models.TextField(verbose_name="Mensaje")
    property_interest = models.ForeignKey(Property, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Propiedad de Interés")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Consulta")
    is_read = models.BooleanField(default=False, verbose_name="Leído")
    
    class Meta:
        verbose_name = "Consulta"
        verbose_name_plural = "Consultas"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Consulta de {self.name} - {self.created_at.strftime('%d/%m/%Y')}"



class SiteConfiguration(models.Model):
    """Configuración general del sitio web"""
    
    # Información de la empresa
    company_name = models.CharField(max_length=200, default="Monterrosa Propiedades", verbose_name="Nombre de la Empresa")
    tagline = models.CharField(max_length=300, default="Tu hogar ideal te espera", verbose_name="Eslogan")
    logo = models.ImageField(upload_to='site/', blank=True, null=True, verbose_name="Logo")
    favicon = models.ImageField(upload_to='site/', blank=True, null=True, verbose_name="Favicon")
    
    # Información de contacto
    phone_primary = models.CharField(max_length=20, default="+1 (555) 123-4567", verbose_name="Teléfono Principal")
    phone_secondary = models.CharField(max_length=20, blank=True, verbose_name="Teléfono Secundario")
    email_primary = models.EmailField(default="info@monterrosapropiedades.com", verbose_name="Email Principal")
    email_secondary = models.EmailField(blank=True, verbose_name="Email Secundario")
    
    # Dirección de oficina
    office_address = models.CharField(max_length=300, default="Av. Principal 123", verbose_name="Dirección de Oficina")
    office_city = models.CharField(max_length=100, default="Ciudad", verbose_name="Ciudad")
    office_postal_code = models.CharField(max_length=20, blank=True, verbose_name="Código Postal")
    
    # Horarios de atención
    business_hours_weekdays = models.CharField(max_length=100, default="Lunes - Viernes: 9:00 AM - 6:00 PM", verbose_name="Horarios Entre Semana")
    business_hours_saturday = models.CharField(max_length=100, default="Sábados: 9:00 AM - 2:00 PM", verbose_name="Horarios Sábado")
    business_hours_sunday = models.CharField(max_length=100, default="Domingos: Cerrado", verbose_name="Horarios Domingo")
    
    # Redes sociales
    facebook_url = models.URLField(blank=True, verbose_name="Facebook URL")
    instagram_url = models.URLField(blank=True, verbose_name="Instagram URL")
    whatsapp_number = models.CharField(max_length=20, blank=True, verbose_name="WhatsApp")
    linkedin_url = models.URLField(blank=True, verbose_name="LinkedIn URL")
    
    # Colores del sitio
    primary_color = models.CharField(max_length=7, default="#2C5F41", verbose_name="Color Primario", help_text="Formato: #RRGGBB")
    secondary_color = models.CharField(max_length=7, default="#D4AF37", verbose_name="Color Secundario", help_text="Formato: #RRGGBB")
    accent_color = models.CharField(max_length=7, default="#F8F9FA", verbose_name="Color de Acento", help_text="Formato: #RRGGBB")
    
    # SEO
    meta_description = models.TextField(max_length=160, default="Monterrosa Propiedades - Encuentra tu hogar ideal con más de 10 años de experiencia en el mercado inmobiliario.", verbose_name="Meta Descripción")
    meta_keywords = models.CharField(max_length=300, default="propiedades, inmobiliaria, casas, departamentos, alquiler, venta", verbose_name="Palabras Clave")
    
    # Configuración adicional
    properties_per_page = models.PositiveIntegerField(default=12, verbose_name="Propiedades por Página")
    show_featured_only_home = models.BooleanField(default=True, verbose_name="Mostrar Solo Destacadas en Inicio")
    enable_contact_form = models.BooleanField(default=True, verbose_name="Habilitar Formulario de Contacto")
    
    # Metadatos
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Configuración del Sitio"
        verbose_name_plural = "Configuración del Sitio"
    
    def __str__(self):
        return f"Configuración - {self.company_name}"
    
    def save(self, *args, **kwargs):
        # Asegurar que solo haya una configuración
        if not self.pk and SiteConfiguration.objects.exists():
            raise ValueError("Solo puede existir una configuración del sitio")
        super().save(*args, **kwargs)
    
    @classmethod
    def get_config(cls):
        """Obtiene la configuración del sitio, creando una por defecto si no existe"""
        config, created = cls.objects.get_or_create(pk=1)
        return config


class HomePageSection(models.Model):
    """Secciones configurables de la página principal"""
    
    SECTION_TYPES = [
        ('hero', 'Sección Principal (Hero)'),
        ('stats', 'Estadísticas'),
        ('services', 'Servicios'),
        ('about', 'Sobre Nosotros'),
        ('testimonials', 'Testimonios'),
        ('cta', 'Llamada a la Acción'),
    ]
    
    section_type = models.CharField(max_length=20, choices=SECTION_TYPES, unique=True, verbose_name="Tipo de Sección")
    title = models.CharField(max_length=200, verbose_name="Título")
    subtitle = models.CharField(max_length=300, blank=True, verbose_name="Subtítulo")
    content = models.TextField(verbose_name="Contenido")
    
    # Configuración visual
    background_image = models.ImageField(upload_to='home_sections/', blank=True, null=True, verbose_name="Imagen de Fondo")
    background_color = models.CharField(max_length=7, blank=True, verbose_name="Color de Fondo", help_text="Formato: #RRGGBB")
    text_color = models.CharField(max_length=7, blank=True, verbose_name="Color del Texto", help_text="Formato: #RRGGBB")
    
    # Botones de acción
    button_text = models.CharField(max_length=50, blank=True, verbose_name="Texto del Botón")
    button_url = models.CharField(max_length=200, blank=True, verbose_name="URL del Botón")
    button_style = models.CharField(max_length=20, choices=[
        ('primary', 'Primario'),
        ('secondary', 'Secundario'),
        ('outline', 'Contorno'),
    ], default='primary', verbose_name="Estilo del Botón")
    
    # Configuración
    is_active = models.BooleanField(default=True, verbose_name="Activa")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")
    
    # Metadatos
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Sección de Página Principal"
        verbose_name_plural = "Secciones de Página Principal"
        ordering = ['order', 'section_type']
    
    def __str__(self):
        return f"{self.get_section_type_display()} - {self.title}"


class Statistic(models.Model):
    """Estadísticas mostradas en la página principal"""
    
    title = models.CharField(max_length=100, verbose_name="Título")
    value = models.CharField(max_length=20, verbose_name="Valor", help_text="Ej: 150+, $50M+, 98%")
    description = models.CharField(max_length=200, verbose_name="Descripción")
    icon_class = models.CharField(max_length=50, default="fas fa-home", verbose_name="Clase del Icono", help_text="Ej: fas fa-home, fas fa-users")
    
    # Configuración
    is_active = models.BooleanField(default=True, verbose_name="Activa")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")
    
    # Metadatos
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Estadística"
        verbose_name_plural = "Estadísticas"
        ordering = ['order']
    
    def __str__(self):
        return f"{self.title}: {self.value}"


class Service(models.Model):
    """Servicios ofrecidos por la empresa"""
    
    title = models.CharField(max_length=100, verbose_name="Título")
    description = models.TextField(verbose_name="Descripción")
    icon_class = models.CharField(max_length=50, default="fas fa-home", verbose_name="Clase del Icono")
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Imagen")
    
    # Configuración
    is_featured = models.BooleanField(default=False, verbose_name="Destacado")
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")
    
    # Metadatos
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios"
        ordering = ['order']
    
    def __str__(self):
        return self.title


class Testimonial(models.Model):
    """Testimonios de clientes"""
    
    client_name = models.CharField(max_length=100, verbose_name="Nombre del Cliente")
    client_title = models.CharField(max_length=100, blank=True, verbose_name="Título/Profesión")
    client_photo = models.ImageField(upload_to='testimonials/', blank=True, null=True, verbose_name="Foto del Cliente")
    
    content = models.TextField(verbose_name="Testimonio")
    rating = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)], default=5, verbose_name="Calificación")
    
    # Configuración
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    is_featured = models.BooleanField(default=False, verbose_name="Destacado")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")
    
    # Metadatos
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Testimonio"
        verbose_name_plural = "Testimonios"
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return f"Testimonio de {self.client_name}"
    
    def get_stars_range(self):
        """Retorna un rango para mostrar las estrellas en el template"""
        return range(self.rating)

