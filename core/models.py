from django.db import models

class Students(models.Model):
    student_name = models.CharField(max_length=100)
    student_number = models.IntegerField()

    def __str__(self):
        return self.student_name