from django.db import models
from django.contrib import admin

class Zomato(models.Model):
    restaurant_id= models.IntegerField()
    restaurant_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    rating = models.FloatField()
    price = models.IntegerField()

class ZomatoAdmin(admin.ModelAdmin):
    list_display = ('restaurant_id', 'restaurant_name', 'food_name', 'location', 'rating', 'price')