from django.db import models



class Student(models.Model):
    Student_id = models.CharField(max_length=10)
    name = models.CharField(max_length=50)
    brach = models.CharField(max_length=20)

    def __str__(self):
        return self.name
