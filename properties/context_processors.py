from .models import SiteConfiguration

def site_config(request):
    """Context processor para hacer disponible la configuración del sitio en todos los templates"""
    try:
        config = SiteConfiguration.get_config()
        return {
            'site_config': config
        }
    except Exception:
        # Si hay algún error, retornar configuración por defecto
        return {
            'site_config': {
                'company_name': 'Monterrosa Propiedades',
                'tagline': 'Tu hogar ideal te espera',
                'phone_primary': '+1 (555) 123-4567',
                'email_primary': 'info@monterrosapropiedades.com',
                'primary_color': '#2C5F41',
                'secondary_color': '#D4AF37',
                'accent_color': '#F8F9FA',
            }
        }

