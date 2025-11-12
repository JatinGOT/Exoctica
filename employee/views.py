from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
import requests

# Dashboard view
def dashboard(request):
    employees_count = Employee.objects.count()
    city = "Chandigarh"
    api_key = "c267a0ff99842befede9402693ed4332"  # your API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q=Chandigarh&appid=c267a0ff99842befede9402693ed4332&units=metric"
    response = requests.get(url).json()

    weather = {
        'city': city,
        'temperature': response['main']['temp'],
        'description': response['weather'][0]['description']
    }

    return render(request, 'dashboard.html', {
        'employees_count': employees_count,
        'weather': weather
    })


# Show all employees
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})


# Add a new employee
def add_employee(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        position = request.POST['position']
        salary = request.POST['salary']
        Employee.objects.create(name=name, email=email, position=position, salary=salary)
        return redirect('employee_list')
    return render(request, 'add_employee.html')


# Edit employee
def edit_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == "POST":
        employee.name = request.POST['name']
        employee.email = request.POST['email']
        employee.position = request.POST['position']
        employee.salary = request.POST['salary']
        employee.save()
        return redirect('employee_list')
    return render(request, 'edit_employee.html', {'employee': employee})


# Delete employee
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return redirect('employee_list')
