from django import forms
from datetime import date

class GestacionForm(forms.Form):
    fum = forms.DateField(
        label="Fecha Última Menstruación",
        widget=forms.DateInput(attrs={'type': 'date', 'max': date.today()}),
    )
    longitud_embrion = forms.FloatField(
        label="Longitud cráneo-rabadilla (mm)",
        required=False,
        widget=forms.NumberInput(attrs={'step': '0.1', 'min': '2', 'max': '100'}),
    )
    metodo = forms.ChoiceField(
        label="Método",
        choices=[('FUM', 'FUM'), ('ECO', 'Ecografía')],
        widget=forms.RadioSelect
    )

    def clean_fum(self):
        fum = self.cleaned_data['fum']
        if fum > date.today():
            raise forms.ValidationError("La fecha no puede ser futura.")
        return fum
