from django.shortcuts import get_object_or_404, redirect, render
from studentpre.forms import profileForm
from studentpre.models import Student


def home(request):
    candidates = Student.objects.all()
    form = profileForm()
    if request.method == 'POST':
        form = profileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request, 'studentpre/home.html', {'form': form, 'candidates': candidates})

def candidate_details(request,pk):
    candidate = get_object_or_404(Student, stu_id=pk)
    return render(request,'studentpre/candidate.html', {'candidate': candidate})
