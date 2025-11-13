from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'name', 'last_name', 'email', 'career', 'status')
    list_filter = ('career', 'status')
    search_fields = ('student_id', 'name', 'last_name', 'email')
    list_editable = ('status',)
    ordering = ('name', 'last_name')

    fieldsets = (
        ('Información Personal', {
            'fields': ('student_id', 'name', 'last_name')
        }),
        ('Contacto', {
            'fields': ('email', 'phone')
        }),
        ('Académico', {
            'fields': ('career', 'status')
        }),
    )

    # Búsqueda más específica
    search_fields = ('student_id', 'name', 'last_name', 'email', 'career')

admin.site.register(Student, StudentAdmin)