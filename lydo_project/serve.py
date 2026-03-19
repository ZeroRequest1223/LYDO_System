from waitress import serve
import sys
import os

# Add the project directory to the system path
sys.path.append(os.path.join(os.path.dirname(__file__), 'lydo_project'))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lydo_project.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

if __name__ == '__main__':
    serve(application, host='127.0.0.1', port=8000)