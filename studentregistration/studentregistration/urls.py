"""
URL configuration for studentregistration project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from registrationapp.views import home,registration,about,addstudents,deletestudents,editstudents

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name="home_url"),
    path('registration',registration,name='registration_url'),
    path('about us',about,name='about_url'),
    path('addingstudents',addstudents,name='addstudents_url'),
    path('deletestudents/<int:id>/',deletestudents,name='deletestudents_url'),
    path('editstudents/<int:id>/',editstudents,name='editstudents_url')
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
 