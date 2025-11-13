from django.contrib import admin
from .models import Book, Category  # ← AGREGAR Category

@admin.register(Category)  # ← REGISTRAR CATEGORY
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'status']
    list_filter = ['status']
    search_fields = ['name']
    list_editable = ['status']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publisher', 'category', 'available', 'status')  # ← AGREGAR category
    list_filter = ('author', 'publisher', 'category', 'available', 'status')  # ← AGREGAR category
    search_fields = ('title', 'isbn', 'author__name')
    list_editable = ('available', 'status')
    ordering = ('title',)

    fieldsets = (
        ('Información Básica', {
            'fields': ('title', 'isbn', 'author', 'publisher', 'category')  # ← AGREGAR category
        }),
        ('Detalles', {
            'fields': ('publication_date', 'pages', 'language')
        }),
        ('Disponibilidad', {
            'fields': ('available', 'status')
        }),
    )

    # Cargar relaciones en una sola consulta
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('author', 'publisher', 'category')  # ← AGREGAR category

    # Búsqueda eficiente para ForeignKey
    autocomplete_fields = ['author', 'publisher', 'category']  # ← AGREGAR category

# admin.site.register(Book, BookAdmin)  # ← ELIMINAR (ya usa @admin.register)