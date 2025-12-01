from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Cartype(models.Model):
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Car(models.Model):
    title = models.CharField(max_length=100)
    model = models.ForeignKey(Cartype, on_delete=models.CASCADE, related_name="models")
    colour = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(upload_to='photos/%Y/%m/%d', blank=True, null=True)

    def __str__(self):
        return self.title

class CommitCar(models.Model):
    title = models.TextField()
    movie = models.ForeignKey(Car, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)