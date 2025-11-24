from django import forms
from.models import Course, Subject, Guardian, Location, AcademicEnrollment

class Courseform (forms.ModelForm):
  class Meta:
    model = Course
    fields = ['course_id', 'course_name', 'units', 'room_number', 'instructor']

class Subjectform (forms.ModelForm):
  class Meta:
    model = Subject
    fields = ['subject_code', 'sub_name', 'semester', 'year_level', 'subject_type']

class Guardianform (forms.ModelForm):
  class Meta:
    model = Guardian
    fields = ['Full_name', 'address', 'contact_number', 'occupation', 'relationship']

class Locationform (forms.ModelForm):
  class Meta:
    model = Location
    fields = ['region', 'city_municipality', 'barangay', 'postal_code', 'province']

class Academicform (forms.ModelForm):
  class Meta:
    model = AcademicEnrollment
    fields = ['Name', 'program_code', 'year_level', 'enrollment_status', 'scholarship_applied']

