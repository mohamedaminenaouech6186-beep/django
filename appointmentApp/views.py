from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from .models import Doctor, Patient, Specialty


def hello(request):
    return HttpResponse('Hello world! Cabinet Medical')


@staff_member_required
def index(request):
    context = {'data': {'Doctors': Doctor.objects.count(), 'Patients': Patient.objects.count(), 'Specialties': Specialty.objects.count()}}
    return render(request, 'accountApp/index.html', context)


@staff_member_required
def list_doctors_text(request):
    doctors_list = Doctor.objects.all()
    if not doctors_list:
        return HttpResponse('No doctors available.', content_type='text/plain')
    return HttpResponse(', '.join([d.username for d in doctors_list]), content_type='text/plain')


@staff_member_required
def list_doctors(request):
    return render(request, 'accountApp/list_doctors.html', {'doctors_list': Doctor.objects.all()})


@staff_member_required
def doctor_detail(request, doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404('Doctor does not exist')
    return render(request, 'accountApp/doctor_detail.html', {'doctor': doctor})


@staff_member_required
def list_patients(request):
    return render(request, 'accountApp/list_patients.html', {'patients_list': Patient.objects.all()})


@staff_member_required
def list_specialties(request):
    return render(request, 'accountApp/list_specialties.html', {'specialties_list': Specialty.objects.all()})
