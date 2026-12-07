# Ex01 Django ORM Web Application
## Date:21.11.26 

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
```Python
admin.py
from django.contrib import admin
from .models import Foodorder, FoodorderAdmin

admin.site.register(Foodorder, FoodorderAdmin)

models.py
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

```

## OUTPUT
<img width="1130" height="456" alt="image" src="https://github.com/user-attachments/assets/72f4191b-1574-466c-807b-7b585ce76834" />



## RESULT
Thus the program for creating a database using ORM hass been executed successfully
