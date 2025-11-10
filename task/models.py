from django.db import models

# Create your models here.
class Movie(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField()
    is_active = models.BooleanField()
    due_end = models.IntegerField()

    def __str__(self):
        return self.name
    
class Performance(models.Model):
    due_date = models.DateField(auto_now=False)
    price = models.IntegerField()
    hall = models.CharField(max_length=50)
    teater = models.CharField(max_length=50)
    is_active = models.BooleanField()
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    def __str__(self):
        return self.hall