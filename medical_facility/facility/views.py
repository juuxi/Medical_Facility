from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView, ListView, DetailView
from django import forms
from django.urls import reverse_lazy

from .forms import AppointmentForm
from .models import Doctors, Patients, Medications, Prescriptions, Symptoms, Appointments

def add_appointment(request):
    form = AppointmentForm(request.POST or None)
    if form.is_valid():
        form.save()
    context = {'form': form}
    return render(request, 'facility/add_appointment.html', context) 

def homepage(request):
    return render(request, 'facility/homepage.html')

class AddDoctor(CreateView):
    model = Doctors
    ordering = ('id')
    fields = ('full_name',)
    success_url = reverse_lazy('facility:homepage')
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['full_name'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        return form


class AddPatient(CreateView):
    model = Patients
    ordering = ('id')
    fields = ('full_name',)
    success_url = reverse_lazy('facility:homepage')
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['full_name'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        return form


class AddMedication(CreateView):
    model = Medications
    ordering = ('id')
    fields = '__all__'
    success_url = reverse_lazy('facility:homepage')
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['name'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        form.fields['usage_method'].widget = forms.Textarea(attrs={'rows': 2, 'cols': 40})
        form.fields['description'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        form.fields['side_effects'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        return form


class AddPrescription(CreateView):
    model = Prescriptions
    ordering = ('id')
    fields = ('name',)
    success_url = reverse_lazy('facility:homepage')
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['name'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        return form


class AddSymptom(CreateView):
    model = Symptoms
    ordering = ('id')
    fields = ('name',)
    success_url = reverse_lazy('facility:homepage')
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['name'].widget = forms.Textarea(attrs={'rows': 1, 'cols': 40})
        return form
    

class ListAppointments(ListView):
    model = Appointments
    ordering = ('date_time',)
    paginate_by = 10


class AppointmentsDetailView(DetailView):
    model = Appointments

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['prescriptions'] = self.object.prescription.all()
        return context
