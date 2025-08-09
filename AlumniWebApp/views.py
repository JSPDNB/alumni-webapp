from django.http import HttpResponse

from django.shortcuts import render, redirect, get_object_or_404
from .forms import AlumniRegistrationForm
from django.contrib import messages
from .models import Alumni, GraduatedList
from django.contrib.auth.hashers import make_password

#public views
def alumni_home(request):
    return render(request, 'public/home.html')

def alumni_login(request):
    return render(request, 'public/login.html')

def alumni_register(request):
    if request.method == 'POST':
        form = AlumniRegistrationForm(request.POST)
        if form.is_valid():
            alumni = form.save(commit=False)
            alumni.password = make_password(form.cleaned_data['password'])
            alumni.save()
            messages.success(request, "Registration successful!")
            return redirect('alumni_login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = AlumniRegistrationForm()

    return render(request, 'public/register.html', {'form': form})

def alumni_dashboard(request):
    return render(request, 'alumni/dashboard.html')

#alumni views

def alumni_dashboard(request):
    return render(request, 'alumni/dashboard.html')

#admin views

def registration_list_view(request):
    pending_alumni = Alumni.objects.all()
    alumni_with_status = []

    for alumni in pending_alumni:
        # Check if a matching record exists in GraduatedList
        match_exists = GraduatedList.objects.filter(
            first_name__iexact=alumni.first_name.strip(),
            last_name__iexact=alumni.last_name.strip(),
            middle_name__iexact=alumni.middle_name.strip() if alumni.middle_name else '',
            birthdate=alumni.birthdate,
            program__iexact=alumni.program.strip(),
            batch_year=int(alumni.batch_year)  # Convert to int for comparison
        ).exists()

        alumni.verification_status = 'match' if match_exists else 'review'
        alumni_with_status.append(alumni)

    return render(request, 'admin/registration_list.html', {
        'pending_list': alumni_with_status
    })


def approve_alumni(request, alumni_id):
    alumni = get_object_or_404(Alumni, id=alumni_id)

    # Optional: Add to GraduatedList if not already there
    GraduatedList.objects.get_or_create(
        first_name=alumni.first_name.strip(),
        middle_name=alumni.middle_name.strip() if alumni.middle_name else '',
        last_name=alumni.last_name.strip(),
        program=alumni.program.strip(),
        birthdate=alumni.birthdate,
        batch_year=int(alumni.batch_year)
    )

    # Then delete from pending Alumni table
    alumni.delete()

    return redirect('registration_list')


def reject_alumni(request, alumni_id):
    alumni = get_object_or_404(Alumni, id=alumni_id)
    alumni.delete()
    return redirect('registration_list')


#employer views