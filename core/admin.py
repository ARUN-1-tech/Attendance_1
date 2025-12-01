from django.contrib import admin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'username', 'role', 'subject')
    search_fields = ('username', 'name', 'role')
    list_filter = ('role',)

