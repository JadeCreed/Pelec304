from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'user', 'email', 'phone', 'dob')
    search_fields = ('first_name', 'last_name', 'email', 'user__username')
    list_filter = ('dob',)
    ordering = ('last_name',)

admin.site.register(Student, StudentAdmin)
