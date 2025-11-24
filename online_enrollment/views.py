
from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Subject, Guardian, Location, AcademicEnrollment
from .forms import Courseform, Subjectform, Guardianform, Locationform, Academicform

def course_list(request):
  course = Course.objects.all()
  return render (request, "student_course.html", {"Course": course})
    
def subject_list(request):
  subject = Subject.objects.all()
  return render (request, "student_subject.html", {"Subject": subject})

def guardian_list(request):
  guardian = Guardian.objects.all()
  return render (request, "student_guardian.html", {"Guardian": guardian})

def location_list(request):
  location = Location.objects.all()
  return render (request, "student_location.html", {"Location": location})

def academic_list(request):
  academic = AcademicEnrollment.objects.all()
  return render (request, "student_academic.html", {"Academic Enrollment": academic})



#---------------COURSE

def course_list1(request):
    course = Course.objects.all()
    return render(request, 'students/student_course.html', {'course':course})

def add_course(request):
    if request.method == 'POST':
        form = Courseform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list1')
        
    else:
        form = Courseform()
    return render(request, 'students/add_course.html', {'form': form})


def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = Courseform(request.POST or None, instance=course)
    if form.is_valid():
        form.save()
        return redirect('course_list1')
    return render(request, 'students/edit_course.html', {'form': form})

def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        return redirect('course_list1')
    return render(request, 'students/delete_course.html', {'course': course})


#---------------SUBJECT

def subject_list1(request):
    subject = Subject.objects.all()
    return render(request, 'students/student_subject.html', {'subject':subject})

def add_subject(request):
    if request.method == 'POST':
        form = Subjectform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('subject_list1')
    else:
        form = Subjectform()
    return render(request, 'students/add_subject.html', {'form': form})

def edit_subject(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    form = Subjectform(request.POST or None, instance=subject)
    if form.is_valid():
        form.save()
        return redirect('subject_list1')
    return render(request, 'students/edit_subject.html', {'form': form})

def delete_subject(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':   
        subject.delete()
        return redirect('subject_list1')
    return render(request, 'students/delete_subject.html', {'subject': subject})


#---------------GUARDIAN


def guardian_list1(request):
    guardian = Guardian.objects.all()
    return render(request, 'students/student_guardian.html', {'guardian':guardian})

def add_guardian(request):
    if request.method == 'POST':
        form = Guardianform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('guardian_list1')
    else:
        form = Guardianform()
    return render(request, 'students/add_guardian.html', {'form': form})

def edit_guardian(request, pk):
    guardian = get_object_or_404(Guardian, pk=pk)
    form = Subjectform(request.POST or None, instance=guardian)
    if form.is_valid():
        form.save()
        return redirect('guardian_list1')
    return render(request, 'students/edit_guardian.html', {'form': form})

def delete_guardian(request, pk):
    guardian = get_object_or_404(Guardian, pk=pk)
    if request.method == 'POST':   
        guardian.delete()
        return redirect('guardian_list1')
    return render(request, 'students/delete_guardian.html', {'guardian': guardian})


#---------------LOCATION


def location_list1(request):
    location = Location.objects.all()
    return render(request, 'students/student_location.html', {'location':location})

def add_location(request):
    if request.method == 'POST':
        form = Locationform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('location_list1')
    else:
        form = Locationform()
    return render(request, 'students/add_location.html', {'form': form})

def edit_location(request, pk):
    location = get_object_or_404(Location, pk=pk)
    form = Locationform(request.POST or None, instance=location)
    if form.is_valid():
        form.save()
        return redirect('location_list1')
    return render(request, 'students/edit_location.html', {'form': form})

def delete_location(request, pk):
    location = get_object_or_404(Location, pk=pk)
    if request.method == 'POST':   
        location.delete()
        return redirect('location_list1')
    return render(request, 'students/delete_location.html', {'location': location})


#---------------LOCATION


def academic_list1(request):
    academic = AcademicEnrollment.objects.all()
    return render(request, 'students/student_academic.html', {'academic':academic})

def add_academic(request):
    if request.method == 'POST':
        form = Academicform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('academic_list1')
    else:
        form = Academicform()
    return render(request, 'students/add_academic.html', {'form': form})

def edit_academic(request, pk):
    academic = get_object_or_404(AcademicEnrollment, pk=pk)
    form = Academicform(request.POST or None, instance=academic)
    if form.is_valid():
        form.save()
        return redirect('academic_list1')
    return render(request, 'students/edit_academic.html', {'form': form})

def delete_academic(request, pk):
    academic = get_object_or_404(AcademicEnrollment, pk=pk)
    
    if request.method == 'POST':
        academic.delete()
        return redirect('academic_list1') 
    
    return render(request, 'students/delete_academic.html', {'academic': academic})