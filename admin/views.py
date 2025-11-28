from django.shortcuts import get_object_or_404, redirect, render

from admin.models import Contact

# Create your views here.
def admin(request):
    contacts =Contact.objects.all()
    return render(request, 'admin.html', {'contacts': contacts})

def delete_contact(request, id):
    contact = get_object_or_404(Contact, id=id)
    contact.delete()
    return redirect('admin')

def add_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        notes = request.POST.get('notes')

        Contact.objects.create(name=name, email=email, phone=phone, notes=notes)
        return redirect('admin')
    return render(request, 'add_contact.html')

def edit_contact(request, id):
    contact = get_object_or_404(Contact, id=id)
    if request.method == 'POST':
        contact.name = request.POST.get('name')
        contact.email = request.POST.get('email')
        contact.phone = request.POST.get('phone')
        contact.notes = request.POST.get('notes')
        contact.save()
        return redirect('admin')
    return render(request, 'update_contact.html', {'contact': contact})
