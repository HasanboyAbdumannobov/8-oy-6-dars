from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=150)


    def __str__(self):
        return self.name




class Book(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return self.title