from django.shortcuts import render
from .models import Contact
from .forms import ContactForm

# Create your views here.
def contact(request):
    if request.method =="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')
        
        print("Name:", name)
        print("Email:", email)
        print("Message:", message)

        if name and email and message:
            Contact.objects.create(name=name, email=email, message=message)

        return render(request, 'contact/contact.html', {'success': True, 'name':name})
    return render(request, 'contact/contact.html')

# def contact(request):
#     form=ContactForm()
#     if request.method=='POST':
#         form=ContactForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return render(request, 'contact/contact.html', {'form': ContactForm(), 'Success':True})
#     return render(request, 'contact/contact.html', {'form':form})