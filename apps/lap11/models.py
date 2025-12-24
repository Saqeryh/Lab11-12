from django.db import models

class Address(models.Model):
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.city} - {self.street}"

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    # OneToOne ensures one address belongs to only one student
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Address2(models.Model):
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.city} - {self.street}"

class Student2(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    # ManyToManyField handles the relationship
    addresses = models.ManyToManyField(Address2)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    # ImageField requires 'Pillow' library (pip install Pillow)
    avatar = models.ImageField(upload_to='profiles/') 

    def __str__(self):
        return self.name