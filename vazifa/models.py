from django.db import models
from accounts.models import CostumUser

class Resume(models.Model):
    full_name = models.CharField(max_length=255)
    profession = models.CharField(max_length=255)
    info_experience = models.TextField()
    email = models.EmailField()
    number = models.BigIntegerField()
    city = models.CharField(max_length=255)
    University = models.CharField(max_length=255)
    Social_media = models.CharField(max_length=255)
    user = models.ForeignKey(CostumUser, related_name="resumes" , on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.full_name} — {self.profession}"


class Vacancy(models.Model):
    salary = models.IntegerField()
    Company = models.CharField(max_length=255)
    Opening_hours = models.BigIntegerField()
    Requirements = models.CharField(max_length=255)
    user = models.ForeignKey(CostumUser,related_name="vacancies" , on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.Company} — {self.salary}$"
