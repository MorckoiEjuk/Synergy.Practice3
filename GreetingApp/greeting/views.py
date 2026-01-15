from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import NameForm
from .models import UserName

def home(request):
    latest_name = UserName.objects.last()

    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f'Привет, {form.cleaned_data["name"]}!')
            return redirect('greeting:home')
        else:
            messages.error(request, 'Имя не может быть пустым!')
    else:
        form = NameForm()

    return render(request, 'greeting/home.html', {
        'form': form,
        'latest_name': latest_name
    })
