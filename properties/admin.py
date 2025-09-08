from django.contrib import admin
from .models import Property, PropertyImage, Contact

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 3
    fields = ('image', 'caption', 'order')

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'property_type', 'transaction_type', 'get_price_display', 'neighborhood', 'is_featured', 'is_active', 'created_at')
    list_filter = ('property_type', 'transaction_type', 'is_featured', 'is_active', 'city', 'neighborhood')
    search_fields = ('title', 'description', 'address', 'neighborhood')
    list_editable = ('is_featured', 'is_active')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('title', 'description', 'property_type', 'transaction_type')
        }),
        ('Precios', {
            'fields': ('price_sale', 'price_rent'),
            'description': 'Ingrese el precio según el tipo de transacción seleccionado'
        }),
        ('Ubicación', {
            'fields': ('address', 'neighborhood', 'city', ('latitude', 'longitude')),
            'description': 'Las coordenadas se obtienen automáticamente. Puede ingresarlas manualmente para mayor precisión.'
        }),
        ('Características', {
            'fields': ('bedrooms', 'bathrooms', 'area_total', 'area_built', 'parking_spaces')
        }),
        ('Características Adicionales', {
            'fields': ('has_pool', 'has_garden', 'has_terrace', 'has_balcony', 'has_elevator', 'has_security'),
            'classes': ('collapse',)
        }),
        ('Imagen Principal', {
            'fields': ('main_image',)
        }),
        ('Contacto Específico', {
            'fields': ('contact_phone', 'contact_email'),
            'classes': ('collapse',),
            'description': 'Información de contacto específica para esta propiedad (opcional)'
        }),
        ('Configuración', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Metadatos', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    inlines = [PropertyImageInline]
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related()

@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ('property', 'caption', 'order')
    list_filter = ('property__property_type',)
    search_fields = ('property__title', 'caption')
    list_editable = ('order',)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'property_interest', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at', 'property_interest__property_type')
    search_fields = ('name', 'email', 'message')
    list_editable = ('is_read',)
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Información del Contacto', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Consulta', {
            'fields': ('message', 'property_interest')
        }),
        ('Estado', {
            'fields': ('is_read', 'created_at')
        })
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('property_interest')

# Personalización del sitio de administración
admin.site.site_header = "Monterrosa Propiedades - Administración"
admin.site.site_title = "Monterrosa Propiedades"
admin.site.index_title = "Panel de Administración"


# Importar los nuevos modelos
from .models import SiteConfiguration, HomePageSection, Statistic, Service, Testimonial

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Información de la Empresa', {
            'fields': ('company_name', 'tagline', 'logo', 'favicon')
        }),
        ('Información de Contacto', {
            'fields': ('phone_primary', 'phone_secondary', 'email_primary', 'email_secondary')
        }),
        ('Dirección de Oficina', {
            'fields': ('office_address', 'office_city', 'office_postal_code')
        }),
        ('Horarios de Atención', {
            'fields': ('business_hours_weekdays', 'business_hours_saturday', 'business_hours_sunday')
        }),
        ('Redes Sociales', {
            'fields': ('facebook_url', 'instagram_url', 'whatsapp_number', 'linkedin_url'),
            'classes': ('collapse',)
        }),
        ('Colores del Sitio', {
            'fields': ('primary_color', 'secondary_color', 'accent_color'),
            'description': 'Use el formato hexadecimal (#RRGGBB) para los colores'
        }),
        ('SEO', {
            'fields': ('meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Configuración Adicional', {
            'fields': ('properties_per_page', 'show_featured_only_home', 'enable_contact_form'),
            'classes': ('collapse',)
        }),
    )
    
    def has_add_permission(self, request):
        # Solo permitir una configuración
        return not SiteConfiguration.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # No permitir eliminar la configuración
        return False

@admin.register(HomePageSection)
class HomePageSectionAdmin(admin.ModelAdmin):
    list_display = ('section_type', 'title', 'is_active', 'order')
    list_filter = ('section_type', 'is_active')
    list_editable = ('is_active', 'order')
    ordering = ('order', 'section_type')
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('section_type', 'title', 'subtitle', 'content')
        }),
        ('Configuración Visual', {
            'fields': ('background_image', 'background_color', 'text_color'),
            'classes': ('collapse',)
        }),
        ('Botón de Acción', {
            'fields': ('button_text', 'button_url', 'button_style'),
            'classes': ('collapse',)
        }),
        ('Configuración', {
            'fields': ('is_active', 'order')
        }),
    )

@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ('title', 'value', 'description', 'is_active', 'order')
    list_filter = ('is_active',)
    list_editable = ('is_active', 'order')
    ordering = ('order',)
    
    fields = ('title', 'value', 'description', 'icon_class', 'is_active', 'order')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_featured', 'is_active', 'order')
    list_filter = ('is_featured', 'is_active')
    list_editable = ('is_featured', 'is_active', 'order')
    ordering = ('order',)
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('title', 'description', 'icon_class', 'image')
        }),
        ('Configuración', {
            'fields': ('is_featured', 'is_active', 'order')
        }),
    )

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'client_title', 'rating', 'is_featured', 'is_active', 'order')
    list_filter = ('rating', 'is_featured', 'is_active')
    list_editable = ('is_featured', 'is_active', 'order')
    ordering = ('order', '-created_at')
    
    fieldsets = (
        ('Información del Cliente', {
            'fields': ('client_name', 'client_title', 'client_photo')
        }),
        ('Testimonio', {
            'fields': ('content', 'rating')
        }),
        ('Configuración', {
            'fields': ('is_featured', 'is_active', 'order')
        }),
    )

