from django.db import models

class Course(models.Model):
  course_id = models.CharField(max_length=50)
  course_name = models.CharField(max_length=100)
  units = models.IntegerField()
  room_number = models.CharField(max_length=50)
  instructor =  models.CharField(max_length=100)

  def __str__(self):
    return f"{self.course_id} {self.course_name} {self.units} {self.room_number} {self.instructor}"
   

class Subject(models.Model):
  subject_code = models.CharField(max_length=50)
  sub_name = models.CharField(max_length=100)
  semester = models.CharField(max_length=50)
  year_level = models.IntegerField()
  subject_type = models.CharField(max_length=50)

  def __str__(self):
    return f"{self.subject_code} {self.sub_name} {self.semester} {self.year_level} {self.subject_type}"
  

class Guardian(models.Model):
  Full_name = models.CharField(max_length=50)
  address= models.CharField(max_length=100)
  contact_number = models.CharField(max_length=20)
  occupation = models.CharField(max_length=50)
  relationship = models.CharField(max_length=50)

  def __str__(self):
    return f"{self.Full_name} {self.address} {self.contact_number} {self.occupation} {self.relationship}"
  
class Location(models.Model):
  region = models.CharField(max_length=50)
  city_municipality = models.CharField(max_length=100)
  barangay = models.CharField(max_length=50)
  postal_code = models.CharField(max_length=5)
  province = models.CharField(max_length=50)

  def __str__(self):
    return f"{self.region} {self.city_municipality} {self.barangay} {self.postal_code} {self.province}"

class AcademicEnrollment(models.Model):
  Name = models.CharField(max_length=50)
  program_code = models.CharField(max_length=100)
  year_level = models.IntegerField()
  enrollment_status = models.CharField(max_length=50)
  scholarship_applied = models.CharField(max_length=50)

  def __str__(self):
    return f"{self.Name} {self.program_code} {self.year_level} {self.enrollment_status} {self.scholarship_applied}"

