from django.http import HttpResponse
import http.server
import socketserver
from django.urls import path
from django.core.wsgi import get_wsgi_application
import os
def handle_html(request):
    if request.method == 'POST':
        html = request.POST.get('html', '')
        return HttpResponse(html, content_type='text/html')
    else:
        return HttpResponse('Not Found', status=404)

urlpatterns = [
    path('/html', handle_html, name='handle_html'),
]

# os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
application = get_wsgi_application()
PORT = 5530
Handler = http.server.WSGIHandler(application)
httpd = socketserver.TCPServer(("", PORT), Handler)
print("serving at port", PORT)
httpd.serve_forever()