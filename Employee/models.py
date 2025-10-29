from django.db import models

# Create your models here.

class EmpData(models.Model):
    ID=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    position=models.CharField(max_length=100)
    salary=models.IntegerField()
    def __str__(self):
        return self.name
    