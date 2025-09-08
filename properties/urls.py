from django.urls import path
from . import views

urlpatterns = [
    # Página principal
    path('', views.HomeView.as_view(), name='home'),
    
    # Listado de propiedades
    path('propiedades/', views.PropertyListView.as_view(), name='property_list'),
    
    # Detalle de propiedad
    path('propiedad/<int:pk>/', views.PropertyDetailView.as_view(), name='property_detail'),
    
    # Contacto
    path('contacto/', views.ContactView.as_view(), name='contact'),
    
    # Sobre nosotros
    path('sobre-nosotros/', views.AboutView.as_view(), name='about'),
    
    # Servicios
    path('servicios/', views.ServicesView.as_view(), name='services'),
    
    # API de geocodificación
    path('api/geocode/', views.geocode_api, name='geocode_api'),
]

