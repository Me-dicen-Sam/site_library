from django.http import HttpResponse

def home(request):
    return HttpResponse("""
<!DOCTYPE html>
<html>
<head>
    <title>Sistema de Biblioteca</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; text-align: center; }
        .section { margin: 20px 0; border: 1px solid #ddd; border-radius: 5px; }
        .section-header { background: #3498db; color: white; padding: 15px; cursor: pointer; font-weight: bold; }
        .section-content { padding: 15px; display: none; background: #f8f9fa; }
        .section-content.show { display: block; }
        ul { list-style: none; padding: 0; }
        li { margin: 10px 0; }
        a { color: #2980b9; text-decoration: none; padding: 8px 15px; display: block; border-left: 4px solid #3498db; background: #ecf0f1; }
        a:hover { background: #d6eaf8; border-left-color: #2980b9; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏛️ Sistema de Biblioteca</h1>
        <p>Bienvenido al sistema de gestión de biblioteca - Selecciona una sección:</p>
        
        <div class="section">
            <div class="section-header" onclick="toggleSection('authors')">👨‍💼 Autores</div>
            <div class="section-content" id="authors-content">
                <ul>
                    <li><a href="/authors/inicio/">📝 Vista Autores</a></li>
                    <li><a href="/api/viewset/authors/">🔗 API Autores (ViewSet)</a></li>
                    <li><a href="/api/generic/authors/">⚡ API Autores (Generic)</a></li>
                    <li><a href="/api/apiview/authors/">🎯 API Autores (APIView)</a></li>
                    <li><a href="/admin/Apps/authors/author/">⚙️ Admin Autores</a></li>
                </ul>
            </div>
        </div>

        <div class="section">
            <div class="section-header" onclick="toggleSection('books')">📚 Libros</div>
            <div class="section-content" id="books-content">
                <ul>
                    <li><a href="/books/inicio/">📖 Vista Libros</a></li>
                    <li><a href="/api/viewset/books/">🔗 API Libros (ViewSet)</a></li>
                    <li><a href="/api/generic/books/">⚡ API Libros (Generic)</a></li>
                    <li><a href="/api/apiview/books/">🎯 API Libros (APIView)</a></li>
                    <li><a href="/admin/Apps/books/book/">⚙️ Admin Libros</a></li>
                </ul>
            </div>
        </div>

        <div class="section">
            <div class="section-header" onclick="toggleSection('students')">👨‍🎓 Estudiantes</div>
            <div class="section-content" id="students-content">
                <ul>
                    <li><a href="/students/inicio/">🎓 Vista Estudiantes</a></li>
                    <li><a href="/api/viewset/students/">🔗 API Estudiantes (ViewSet)</a></li>
                    <li><a href="/api/generic/students/">⚡ API Estudiantes (Generic)</a></li>
                    <li><a href="/api/apiview/students/">🎯 API Estudiantes (APIView)</a></li>
                    <li><a href="/admin/Apps/students/student/">⚙️ Admin Estudiantes</a></li>
                </ul>
            </div>
        </div>

        <div class="section">
            <div class="section-header" onclick="toggleSection('loans')">📖 Préstamos</div>
            <div class="section-content" id="loans-content">
                <ul>
                    <li><a href="/loans/inicio/">📋 Vista Préstamos</a></li>
                    <li><a href="/api/viewset/loans/">🔗 API Préstamos (ViewSet)</a></li>
                    <li><a href="/api/generic/loans/">⚡ API Préstamos (Generic)</a></li>
                    <li><a href="/api/apiview/loans/">🎯 API Préstamos (APIView)</a></li>
                    <li><a href="/admin/Apps/loans/loan/">⚙️ Admin Préstamos</a></li>
                </ul>
            </div>
        </div>

        <div class="section">
            <div class="section-header" onclick="toggleSection('publishers')">🏢 Editoriales</div>
            <div class="section-content" id="publishers-content">
                <ul>
                    <li><a href="/publishers/inicio/">🏢 Vista Editoriales</a></li>
                    <li><a href="/api/viewset/publishers/">🔗 API Editoriales (ViewSet)</a></li>
                    <li><a href="/api/generic/publishers/">⚡ API Editoriales (Generic)</a></li>
                    <li><a href="/api/apiview/publishers/">🎯 API Editoriales (APIView)</a></li>
                    <li><a href="/admin/Apps/publishers/publisher/">⚙️ Admin Editoriales</a></li>
                </ul>
            </div>
        </div>

        <div class="section">
            <div class="section-header" onclick="toggleSection('general')">⚙️ General</div>
            <div class="section-content" id="general-content">
                <ul>
                    <li><a href="/admin/">🔧 Panel de Administración Completo</a></li>
                    <li><a href="/api/viewset/">🌐 API Root (ViewSet)</a></li>
                </ul>
            </div>
        </div>
    </div>

    <script>
        function toggleSection(sectionId) {
            const content = document.getElementById(sectionId + '-content');
            content.classList.toggle('show');
        }
        document.addEventListener('DOMContentLoaded', function() {
            toggleSection('authors');
        });
    </script>
</body>
</html>
    """)