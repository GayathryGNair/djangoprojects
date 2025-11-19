from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

from app1.models import CustomUser

# Unregister the default admin
admin.site.register(CustomUser)