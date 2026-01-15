from django.contrib import admin
from django.urls import path
from spk import views   # ⬅️ BENAR, ini wajib

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('hapus/<int:id>/', views.hapus_hp, name='hapus_hp'),
]
