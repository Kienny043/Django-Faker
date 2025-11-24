from django.contrib import admin
from .models import Course
from .models import Subject
from .models import Guardian
from .models import Location
from .models import AcademicEnrollment

admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(Guardian)
admin.site.register(Location)
admin.site.register(AcademicEnrollment)