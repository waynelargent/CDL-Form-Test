from django.shortcuts import render, redirect
from .models import PreInspect
from django.contrib.auth.decorators import login_required, user_passes_test
from . import forms

def group_required(*group_names):
    """
    Custom Decorator that checks if the user belongs to at least one of the specified groups.
    If the user is a superuser, they are also granted access.
    """
    def in_groups(user):
        if user.is_authenticated:
            if user.is_superuser or bool(user.groups.filter(name__in=group_names)):
                return True
        return False
    return user_passes_test(in_groups, login_url='/') # Customize login_url as needed

# Create your views here.
@login_required(login_url="/users/login")
def ratings_list(request):
    ratings = PreInspect.objects.all()
    print(len(ratings))
    return render(request, 'ratings/ratings_list.html', { 'ratings': ratings })

def view_my_ratings(request):
    ratings = PreInspect.objects.filter(student=request.user).order_by('-rating_date')
    return render(request, 'ratings/view_my_ratings.html', {'ratings': ratings})

def pre_trip_inspect(request):
    if request.method=="POST":
        form = forms.CreatePreInspect(request.POST)
        if form.is_valid():
            newrating = form.save(commit=False)  
            newrating.instructor = request.user   
            newrating.save()
            return redirect('/')
    else:
        form = forms.CreatePreInspect()
    return render(request, 'ratings/pre_trip_inspect.html', { 'form': form })

def narrative(request):
    print(request.method)
    if request.method=='POST':
        form = forms.CreateNarrative(request.POST)
        if form.is_valid():
            newrating = form.save(commit=False)
            newrating.save()
            return redirect('/')
    else:
        form = forms.CreateNarrative()
    return render(request, 'ratings/narrative.html', { 'form': form })

@group_required('instructors')
def ratings_new(request):
    return render(request, 'ratings/ratings_new.html')