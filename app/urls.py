#app/urls.py
from django.urls import path
from .api import api   # or from .views import api if you put it there

urlpatterns = [
    path("", api.urls),   # all Ninja endpoints live at /api/<your-routes>
]
