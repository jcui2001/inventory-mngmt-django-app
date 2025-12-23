from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import InventoryItem

from.forms import ContactForm

# Create your views here.
# Views will satisfy the request based on model.py
def index(request):
    items = InventoryItem.objects.all()
    context = {'items': items}
    return render(request, 'inventoryitems/index.html', context)

# Handles simple home view
def home_view(request):
    return render(request, 'inventoryitems/home.html')

# Define the contact_view to handle contact form
def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.send_email()
            # return redirect('inventorymngntapp/contact-success.html')
            return redirect('contact-success')
    else:
        form = ContactForm()
    context = {'form': form}
    return render(request, 'inventoryitems/contact.html', context)

# Handles contact success view
def contact_success_view(request):
    return render(request, 'inventoryitems/contact-success.html')