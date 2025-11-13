from django.contrib import admin
from .models import Publisher

class PublisherAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'status')
    list_filter = ('status',)
    search_fields = ('name', 'email')
    list_editable = ('status',)
    ordering = ('name',)

    fieldsets = (
        ('Información de la Editorial', {
            'fields': ('name', 'address')
        }),
        ('Contacto', {
            'fields': ('email', 'phone')
        }),
        ('Estado', {
            'fields': ('status',)
        }),
    )

    # Mejorar búsqueda
    search_fields = ('name', 'email', 'phone', 'address')

admin.site.register(Publisher, PublisherAdmin)