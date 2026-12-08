from django.contrib import admin
from .models import Foodorder, FoodorderAdmin

admin.site.register(Foodorder, FoodorderAdmin)
