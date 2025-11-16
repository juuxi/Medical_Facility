from django import forms

from .models import Appointments


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointments
        fields = '__all__'
        widgets = {
            'location': forms.Textarea(attrs={"rows":2, "cols":20}),
        }