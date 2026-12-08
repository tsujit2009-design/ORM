from django.db import models
from django.contrib import admin

class Foodorder(models.Model):
    name = models.CharField(max_length=100)
    fooditem = models.CharField(max_length=100)
    quantity = models.IntegerField()
    mobno = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name

class FoodorderAdmin(admin.ModelAdmin):
    list_display = ('name', 'fooditem', 'quantity', 'mobno', 'email')

