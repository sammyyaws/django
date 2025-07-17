from django.db import models

# Create your models here.

class Data1(models.Model):
    Person_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    program=models.CharField(max_length=100)
    def __str__(self):
        return self.name
 