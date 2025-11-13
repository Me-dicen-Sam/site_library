from django.contrib import admin
from .models import Loan

class LoanAdmin(admin.ModelAdmin):
    list_display = ('student', 'book', 'loan_date', 'return_date', 'returned', 'status')
    list_filter = ('returned', 'status', 'loan_date')
    search_fields = ('student__name', 'book__title')
    list_editable = ('returned', 'status')
    ordering = ('-loan_date',)
    date_hierarchy = 'loan_date'

    fieldsets = (
        ('Información del Préstamo', {
            'fields': ('student', 'book')
        }),
        ('Fechas', {
            'fields': ('loan_date', 'return_date')
        }),
        ('Estado', {
            'fields': ('returned', 'status')
        }),
    )

    readonly_fields = ('loan_date',)

    # Cargar todas las relaciones
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('student', 'book')

    # Búsqueda eficiente para ForeignKey
    autocomplete_fields = ['student', 'book']

admin.site.register(Loan, LoanAdmin)