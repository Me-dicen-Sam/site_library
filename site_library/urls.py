from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('authors/', include('Apps.authors.urls')),
    path('books/', include('Apps.books.urls')),
    path('students/', include('Apps.students.urls')),
    path('loans/', include('Apps.loans.urls')),
    path('publishers/', include('Apps.publishers.urls')),

   # APIs - URLs ESPECÍFICAS por enfoque:
    
     # Para ViewSet:
    path('api/viewset/authors/', include('Apps.authors.urls_viewset')),
    path('api/viewset/books/', include('Apps.books.urls_viewset')),
    path('api/viewset/students/', include('Apps.students.urls_viewset')),
    path('api/viewset/loans/', include('Apps.loans.urls_viewset')),
    path('api/viewset/publishers/', include('Apps.publishers.urls_viewset')),
    
    # Para GenericAPIView:
    path('api/generic/', include('Apps.authors.urls_generic')),  # Solo authors
    path('api/generic/', include('Apps.books.urls_generic')),    # Solo books
    path('api/generic/', include('Apps.students.urls_generic')),  # Solo students
    path('api/generic/', include('Apps.loans.urls_generic')),    # Solo loans 
    path('api/generic/', include('Apps.publishers.urls_generic')),  # Solo publishers

    
    # Para APIView:
    path('api/apiview/', include('Apps.authors.urls_apiview')),  # Solo authors  
    path('api/apiview/', include('Apps.books.urls_apiview')),    # Solo books
    path('api/apiview/', include('Apps.students.urls_apiview')),  # Solo students
    path('api/apiview/', include('Apps.loans.urls_apiview')),    # Solo loans
    path('api/apiview/', include('Apps.publishers.urls_apiview')),  # Solo publishers

]