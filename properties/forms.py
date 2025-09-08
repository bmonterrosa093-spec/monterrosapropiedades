from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field
from .models import Contact, Property

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'message', 'property_interest']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'tu@email.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu teléfono (opcional)'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Escribe tu consulta aquí...'}),
            'property_interest': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'Nombre',
            'email': 'Email',
            'phone': 'Teléfono',
            'message': 'Mensaje',
            'property_interest': 'Propiedad de interés (opcional)',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Row(
                Column('name', css_class='form-group col-md-6 mb-3'),
                Column('email', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Row(
                Column('phone', css_class='form-group col-md-6 mb-3'),
                Column('property_interest', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Field('message', css_class='form-group mb-3'),
            Submit('submit', 'Enviar Consulta', css_class='btn btn-primary btn-lg')
        )
        
        # Filtrar solo propiedades activas para el select
        self.fields['property_interest'].queryset = Property.objects.filter(is_active=True)
        self.fields['property_interest'].empty_label = "Selecciona una propiedad (opcional)"

class PropertyFilterForm(forms.Form):
    PROPERTY_TYPE_CHOICES = [
        ('', 'Todos los tipos'),
        ('casa', 'Casa'),
        ('departamento', 'Departamento'),
        ('terreno', 'Terreno'),
        ('local', 'Local Comercial'),
        ('oficina', 'Oficina'),
    ]
    
    TRANSACTION_TYPE_CHOICES = [
        ('', 'Venta y Alquiler'),
        ('venta', 'Venta'),
        ('alquiler', 'Alquiler'),
    ]
    
    BEDROOM_CHOICES = [
        ('', 'Cualquier cantidad'),
        ('1', '1+'),
        ('2', '2+'),
        ('3', '3+'),
        ('4', '4+'),
    ]
    
    property_type = forms.ChoiceField(
        choices=PROPERTY_TYPE_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    transaction_type = forms.ChoiceField(
        choices=TRANSACTION_TYPE_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    min_price = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Precio mínimo'})
    )
    
    max_price = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Precio máximo'})
    )
    
    bedrooms = forms.ChoiceField(
        choices=BEDROOM_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'get'
        self.helper.layout = Layout(
            Row(
                Column('property_type', css_class='form-group col-md-3 mb-3'),
                Column('transaction_type', css_class='form-group col-md-3 mb-3'),
                Column('bedrooms', css_class='form-group col-md-3 mb-3'),
                Column(Submit('submit', 'Filtrar', css_class='btn btn-primary'), css_class='form-group col-md-3 mb-3 d-flex align-items-end'),
                css_class='form-row'
            ),
            Row(
                Column('min_price', css_class='form-group col-md-6 mb-3'),
                Column('max_price', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            )
        )

