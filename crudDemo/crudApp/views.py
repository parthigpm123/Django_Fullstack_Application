from django.shortcuts import render, redirect
from django.http import HttpResponse
from crudApp.models import Student
from crudApp.forms import StudentForm
from .models import Contact
from django.core.mail import send_mail

# Create your views here.

def retrieve_view(request):
      student= Student.objects.all()
      return render(request, 'crudApp/index.html', {'student': student})

def create_view(request):
      form = StudentForm()
      if request.method == 'POST':
            form = StudentForm(request.POST)
            if form.is_valid():
                  form.save()  
                  return redirect('/student')
      return render(request, 'crudApp/create.html', {'form': form})


def Delete_view(request, id):
      student= Student.objects.get(id=id)
      student.delete()
      return redirect('/student')


def update_view(request, id):
      student = Student.objects.get(id=id)
      if request.method == 'POST':
            form = StudentForm(request.POST, instance=student)
            if form.is_valid():
                  form.save()  
                  return redirect('/student')      
      return render(request, 'crudApp/update.html', {'student': student})

def about_view(request):
      return render(request, 'crudApp/about.html')

def course_view(request):
      return render(request, 'crudApp/course.html')

'''
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return render(request, "crudApp/contact.html", {
            "success": True
        })

    return render(request, "crudApp/contact.html")
'''

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Save to database
        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        # Send email notification
        send_mail(
            subject=f"New Contact Message from {name}",
            message=f"""
Name: {name}
Email: {email}

Message:
{message}
            """,
            from_email=None,
            recipient_list=["midnightcoder7@gmail.com"],
            fail_silently=False,
        )

        return redirect("contact")

    return render(request, "crudApp/contact.html")




      
      
      
