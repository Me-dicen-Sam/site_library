from django.contrib import admin
from .models import Author

class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'nationality', 'birth_date', 'status')
    list_filter = ('nationality', 'status')
    search_fields = ('name', 'nationality')
    list_editable = ('status',)
    ordering = ('name',)

    fieldsets = (
        ('Información Personal', {
            'fields': ('name', 'birth_date', 'nationality')
        }),
        ('Información Adicional', {
            'fields': ('biography',),
            'classes': ('collapse',)
        }),
        ('Estado', {
            'fields': ('status',)
        }),
    )

    # Mejorar búsquedas
    search_fields = ('name', 'nationality', 'biography')

admin.site.register(Author, AuthorAdmin)