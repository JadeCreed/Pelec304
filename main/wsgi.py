import os
import sys

# Path to your project folder (where manage.py is located)
project_home = '/home/Tripixjade07/online_enrollment'
if project_home not in sys.path:
    sys.path.append(project_home)

# Set the Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'main.settings'

# Load Django
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
