from django.contrib import admin
from crudApp.models import Student
from .models import Contact

# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ('sno', 'sname', 'sclass', 'saddress')

admin.site.register(Student, StudentAdmin)

admin.site.register(Contact)
