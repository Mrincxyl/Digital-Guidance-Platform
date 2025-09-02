from django.shortcuts import render, redirect
from .forms import AptitudeQuizForm
from .models import Course, College, TimelineEvent, UserProfile
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')

def quiz_view(request):
    if request.method == 'POST':
        form = AptitudeQuizForm(request.POST)
        if form.is_valid():
            scores = {'Science': 0, 'Arts': 0, 'Commerce': 0}
            if form.cleaned_data['enjoy_math']: scores['Science'] += 2; scores['Commerce'] += 1
            if form.cleaned_data['interest_biology']: scores['Science'] += 2
            if form.cleaned_data['like_literature']: scores['Arts'] += 2
            if form.cleaned_data['good_with_numbers']: scores['Commerce'] += 2
            if form.cleaned_data['enjoy_creative_writing']: scores['Arts'] += 2
            if form.cleaned_data['curious_physics_chemistry']: scores['Science'] += 2
            if form.cleaned_data['like_business_economics']: scores['Commerce'] += 2
            if form.cleaned_data['interested_social_studies']: scores['Arts'] += 2

            max_score = max(scores.values())
            suggested_streams = [s for s, score in scores.items() if score == max_score]
            suggested_courses = Course.objects.filter(stream__in=suggested_streams)

            if request.user.is_authenticated:
                profile, _ = UserProfile.objects.get_or_create(user=request.user)
                profile.academic_interests = ', '.join(suggested_streams)
                profile.save()

            return render(request, 'suggestions.html', {'streams': suggested_streams, 'courses': suggested_courses})
    else:
        form = AptitudeQuizForm()
    return render(request, 'quiz.html', {'form': form})

def college_directory(request):
    location = request.GET.get('location', '')
    colleges = College.objects.filter(location__icontains=location) if location else College.objects.all()
    return render(request, 'directory.html', {'colleges': colleges})

def timeline(request):
    events = TimelineEvent.objects.order_by('date')
    return render(request, 'timeline.html', {'events': events})