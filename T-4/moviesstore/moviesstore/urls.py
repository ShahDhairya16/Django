"""
URL configuration for moviesstore project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.conf.urls.static import static
from django.conf import settings
from home import views
from movies import views as MV
from accounts import views as AV

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home.index'),
    path('about', views.about, name='home.about'),
    path('movies/', MV.index, name='movies.index'),
    path('register/',AV.register, name='register'),
    path('login/', AV.login, name='login'),
    path('logout/', AV.logout_user, name='logout')
]

urlpatterns += static(settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT)