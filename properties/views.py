from django.shortcuts import render
from django.views.generic import ListView, DetailView, TemplateView, CreateView
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Property, Contact, HomePageSection, Statistic, Service, Testimonial
from .forms import ContactForm

class HomeView(TemplateView):
    template_name = 'properties/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Obtener propiedades destacadas
        context['featured_properties'] = Property.objects.filter(
            is_featured=True, 
            is_active=True
        )[:4]
        
        # Obtener secciones de la página principal
        context['home_sections'] = HomePageSection.objects.filter(is_active=True).order_by('order')
        
        # Obtener estadísticas
        context['statistics'] = Statistic.objects.filter(is_active=True).order_by('order')
        
        # Obtener servicios
        context['services'] = Service.objects.filter(is_active=True).order_by('order')
        
        # Obtener testimonios destacados
        context['testimonials'] = Testimonial.objects.filter(
            is_active=True, 
            is_featured=True
        ).order_by('order')[:3]
        
        return context

class PropertyListView(ListView):
    model = Property
    template_name = 'properties/property_list.html'
    context_object_name = 'properties'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Property.objects.filter(is_active=True)
        
        # Filtros
        property_type = self.request.GET.get('type')
        transaction_type = self.request.GET.get('transaction')
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        bedrooms = self.request.GET.get('bedrooms')
        
        if property_type:
            queryset = queryset.filter(property_type=property_type)
        
        if transaction_type:
            queryset = queryset.filter(transaction_type__in=[transaction_type, 'ambos'])
        
        if min_price:
            if transaction_type == 'alquiler':
                queryset = queryset.filter(price_rent__gte=min_price)
            else:
                queryset = queryset.filter(price_sale__gte=min_price)
        
        if max_price:
            if transaction_type == 'alquiler':
                queryset = queryset.filter(price_rent__lte=max_price)
            else:
                queryset = queryset.filter(price_sale__lte=max_price)
        
        if bedrooms:
            queryset = queryset.filter(bedrooms__gte=bedrooms)
        
        return queryset.order_by('-created_at')

class PropertyDetailView(DetailView):
    model = Property
    template_name = 'properties/property_detail.html'
    context_object_name = 'property'
    
    def get_queryset(self):
        return Property.objects.filter(is_active=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Agregar propiedades relacionadas
        context['related_properties'] = Property.objects.filter(
            property_type=self.object.property_type,
            is_active=True
        ).exclude(pk=self.object.pk)[:3]
        
        # Formulario de contacto
        context['contact_form'] = ContactForm()
        return context

class ContactView(CreateView):
    model = Contact
    form_class = ContactForm
    template_name = 'properties/contact.html'
    success_url = reverse_lazy('contact')
    
    def form_valid(self, form):
        messages.success(self.request, '¡Gracias por tu consulta! Te contactaremos pronto.')
        return super().form_valid(form)

class AboutView(TemplateView):
    template_name = 'properties/about.html'

class ServicesView(TemplateView):
    template_name = 'properties/services.html'


from django.http import JsonResponse
import requests
import time

def geocode_api(request):
    """API endpoint para geocodificación de direcciones"""
    address = request.GET.get('address', '')
    city = request.GET.get('city', '')
    
    if not address and not city:
        return JsonResponse({'success': False, 'error': 'No address provided'})
    
    try:
        # Construir la dirección completa
        full_address = f"{address}, {city}" if address else city
        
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
                
                # Determinar si es ubicación exacta o aproximada
                exact = bool(address and len(address.strip()) > 0)
                zoom = 16 if exact else 12
                
                return JsonResponse({
                    'success': True,
                    'lat': lat,
                    'lng': lon,
                    'zoom': zoom,
                    'exact': exact
                })
        
        # Si no se encuentra, intentar solo con la ciudad
        if address:  # Si había dirección específica, intentar solo con ciudad
            time.sleep(1)  # Respetar límites de la API
            city_params = {
                'q': city,
                'format': 'json',
                'limit': 1
            }
            
            response = requests.get(url, params=city_params, headers=headers, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data:
                    lat = float(data[0]['lat'])
                    lon = float(data[0]['lon'])
                    
                    return JsonResponse({
                        'success': True,
                        'lat': lat,
                        'lng': lon,
                        'zoom': 12,
                        'exact': False
                    })
        
        return JsonResponse({'success': False, 'error': 'Location not found'})
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})

