from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def cars(request):
    return render(request, 'car.html')

def car_detail(request):
    return render(request, 'car-detail.html')

def booking(request):
    return render(request, 'booking.html')

def team(request):
    return render(request, 'team.html')

def testimonial(request):
    return render(request, 'testimonial.html')

def contact(request):
    return render(request, 'contact.html')