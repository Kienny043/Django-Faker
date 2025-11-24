from django.urls import path
from . import views

urlpatterns = [
  path('course_list1/', views.course_list1,name ="course_list1"),
  path('addcourse/', views.add_course,name ="add_course"),
  path('courses/edit/<int:pk>', views.edit_course,name ="edit_course"),
  path('courses/delete/<int:pk>/', views.delete_course, name="delete_course"),


  path('subject_list1/', views.subject_list1,name ="subject_list1"),
  path('addsubject/', views.add_subject,name ="add_subject"),
  path('subject/edit/<int:pk>', views.edit_subject,name ="edit_subject"),
  path('subjects/delete/<int:pk>/', views.delete_subject, name="delete_subject"),


  path('location_list1/', views.location_list1,name ="location_list1"),
  path('addlocation/', views.add_location,name ="add_location"),
  path('location/edit/<int:pk>', views.edit_location,name ="edit_location"),
  path('locations/delete/<int:pk>/', views.delete_location, name="delete_location"), 


  path('guardian_list1/', views.guardian_list1,name ="guardian_list1"),
  path('addguardian/', views.add_guardian,name ="add_guardian"),
  path('guardian/edit/<int:pk>', views.edit_guardian,name ="edit_guardian"),
  path('guardians/delete/<int:pk>/', views.delete_guardian, name="delete_guardian"), 


  path('academic_list1/', views.academic_list1,name ="academic_list1"),
  path('addacademic/', views.add_academic,name ="add_academic"),
  path('academic/edit/<int:pk>', views.edit_academic,name ="edit_academic"),
  path('academics/delete/<int:pk>/', views.delete_academic, name="delete_academic"), 
]