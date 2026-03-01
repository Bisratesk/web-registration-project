from django.db import models

# Create your models here.



class Course(models.Model):
    coursename=models.CharField(max_length=1000)

    def __str__(self):
        return self.coursename
class Department(models.Model):
    departmentname=models.CharField(max_length=100,null=True,blank=True)

    def __str__(self):
        return self.departmentname
    

class Student(models.Model):
    studentname=models.CharField(max_length=1000)
    studentpicture=models.ImageField(upload_to='students')
    studentyear=models.IntegerField()
    studentdepartment=models.ForeignKey(Department,on_delete= models.SET_NULL,null=True)
    studvisibility=models.BooleanField(default=True)

    def __str__(self):
        return self.studentname


