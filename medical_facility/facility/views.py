from django.shortcuts import render, get_object_or_404, redirect

from .forms import AppointmentForm

def add_appointment(request):
    form = AppointmentForm(request.POST or None)
    if form.is_valid():
        form.save()
    context = {'form': form}
    return render(request, 'facility/add_appointment.html', context) 

def homepage(request):
    return render(request, 'facility/homepage.html')
