"""oi_bus URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/1.11/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  url(r'^$', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  url(r'^$', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.conf.urls import url, include
    2. Add a URL to urlpatterns:  url(r'^blog/', include('blog.urls'))
"""
from django.conf import settings
from django.urls import re_path
from django.contrib import admin
from oi_seattracker import views as seattracker
from oi_ghostwriter import views as ghostwriter

urlpatterns = [
    re_path(r'^admin/', admin.site.urls),

    re_path(r'^$', seattracker.dashboard, name='dashboard'),
    re_path(r'^register$', seattracker.register, name='register'),
    re_path(r'^assign$', seattracker.assign, name='assign'),
    re_path(r'^healthcheck$', seattracker.healthcheck, name='healthcheck'),
    re_path(r'^ipauthsync/list$', seattracker.ipauthsync_list, name='ipauthsync_list'),

    re_path(r'^print$', ghostwriter.print, name='print'),
    re_path(r'^backups$', ghostwriter.backups, name='backups'),
    re_path(r'^backups/(?P<ident>\d+)$', ghostwriter.download_backup, name='download_backup'),
]

if settings.TEAPOT:
    handler404 = 'oi_seattracker.views.teapot'
