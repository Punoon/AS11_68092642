from unicodedata import name

from django.shortcuts import render, redirect
from django.http import HttpResponse
from myapp.models import Person

# หน้าแรก
def index(request):
    all_Person = Person.objects.all()
    return render(request, "index.html", {"all_person": all_Person})

def about(request):
    return render(request, "about.html")

def form(request):
    if request.method == "POST":
        # รับข้อมูลจากฟอร์ม
        name = request.POST.get("name")
        age = request.POST.get("age")
        # บันทึกข้อมูลลงฐานข้อมูล
        person = Person.objects.create(
                    name=name,
                    age=age
                )
        # เปลี่ยนเส้นทางไปหน้าแรก
        return redirect("/")
    else:
        return render(request, "form.html")


# เพิ่มสองอันนี้
def edit(request, id):
    person = Person.objects.get(id=id)
    if request.method == "POST":
        # รับข้อมูลจากฟอร์ม
        name = request.POST.get("name")
        age = request.POST.get("age")
        # อัปเดตข้อมูล
        person.name = name
        person.age = age
        person.save()
        return redirect('/')
    return render(request, "form.html", {"person": person})


def delete(request, id):
    person = Person.objects.get(id=id)
    person.delete()
    return redirect('/')