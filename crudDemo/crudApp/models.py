from django.db import models

# Create your models here.

class Student(models.Model):
      sno = models.IntegerField()
      sname = models.CharField(max_length=100)
      sclass = models.IntegerField()
      saddress = models.CharField(max_length=100)



from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
