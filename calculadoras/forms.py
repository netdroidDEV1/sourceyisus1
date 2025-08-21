# calculadoras/forms.py
from django import forms
from datetime import date

class GestacionForm(forms.Form):
    metodo = forms.ChoiceField(
        choices=[('FUM', 'Fecha Última Menstruación'), ('eco', 'Ecografía')],
        widget=forms.RadioSelect
    )
    fum = forms.DateField(
        label="Fecha Última Menstruación (FUM)",
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    longitud_embrion = forms.FloatField(
        label="Longitud embrionaria (mm)",
        required=False,
        min_value=2,
        max_value=100,
        help_text="Entre 2 y 100 mm"
    )

class GestanteForm(forms.Form):
    nombre_completo = forms.CharField(max_length=100, label="Nombre Completo")
    fecha_nacimiento = forms.DateField(
        label="Fecha de Nacimiento",
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    telefono = forms.CharField(
        max_length=15, 
        required=False, 
        label="Teléfono"
    )
    email = forms.EmailField(
        required=False, 
        label="Correo Electrónico"
    )

class ControlPrenatalForm(forms.Form):
    fecha_control = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    peso = forms.FloatField(
        min_value=30, 
        max_value=150,
        help_text="Entre 30 y 150 kg"
    )
    talla = forms.IntegerField(
        min_value=120, 
        max_value=220,
        help_text="Entre 120 y 220 cm"
    )
    fum = forms.DateField(
        label="Fecha Última Menstruación",
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    presion_arterial = forms.CharField(
        max_length=10, 
        required=False,
        help_text="Ej: 120/80"
    )
    notas = forms.CharField(
        widget=forms.Textarea, 
        required=False,
        help_text="Observaciones del control"
    )