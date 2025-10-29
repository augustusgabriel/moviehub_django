from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


admin_fields = list(UserAdmin.fieldsets)
new_field = ("Watched movies", {'fields': ('history',)})
admin_fields.append(new_field)

UserAdmin.fieldsets = tuple(admin_fields)

admin.site.register(User, UserAdmin)
