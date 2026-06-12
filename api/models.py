from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.PositiveIntegerField()
    level = models.CharField(max_length=50)
    teacher = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"Pk: {self.pk}, Title: {self.title}, Teacher: {self.teacher}"



class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateTimeField()
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=255)
    joined_date = models.DateField(auto_now_add=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def __repr__(self):
        return (f"Pk: {self.pk}, First name: {self.first_name}, Last name: {self.last_name}"
                f"Birth date: {self.birth_date}, Phone: {self.phone}, Email: {self.email}"
                f"Address: {self.address}, Joined: {self.joined_date}")
