from django.db import models

# Create your models here.

#Category --> Gym
class Category(models.Model):
    category = models.CharField(max_length=250)

    def __str__(self):
        return self.category

#Record --> firstname, lastname, phone, address, tall, weight, date
class Record(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    firstname = models.CharField(max_length=250) 
    lastname = models.CharField(max_length=250) 
    phone = models.CharField(max_length=100)
    address = models.CharField(max_length=500)
    tall = models.DecimalField(max_digits=5, decimal_places=2)
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.firstname +" "+ self.lastname
     
