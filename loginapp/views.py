from django.shortcuts import render
from .forms import RegistrationForm

def register(request):
    message = ""

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            full_name = form.cleaned_data['full_name']
            message = f"Thanks for registering, {full_name}"
            form = RegistrationForm()  # clear form after success
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {
        'form': form,
        'message': message
    })
