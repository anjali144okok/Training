from django.db import models
# model.py use to create database tables

# Create your models here.
class book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
    isbn = models.CharField(max_length=13, unique=True)
    pages = models.IntegerField()
    date_of_entry = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title  