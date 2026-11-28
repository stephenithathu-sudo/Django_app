from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    institution = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    project = models.FileField(upload_to='projects/')

    def __str__(self):
        return self.title







    
# Create your models here.
