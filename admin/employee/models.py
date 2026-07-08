from django.db import models

# Create your models here.
class Employee(models.Model):
    eid=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=30)
    age=models.IntegerField()
    city=models.CharField(max_length=30)
    email=models.EmailField(max_length=30,unique=True)
    mobile=models.CharField(max_length=10,unique=True)
    salary=models.FloatField()

    class Meta:
        db_table="empdata"


