from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('hello/', views.hello, name='hello'),
    path('doctors/', views.list_doctors, name='list_doctors'),
    path('doctors/text/', views.list_doctors_text, name='list_doctors_text'),
    path('doctors/<int:doctor_id>/', views.doctor_detail, name='doctor_detail'),
    re_path(r'^doctor/(?P<doctor_id>[0-9]+)/$', views.doctor_detail, name='doctor_detail_regex'),
    path('patients/', views.list_patients, name='list_patients'),
    path('specialties/', views.list_specialties, name='list_specialties'),
]
