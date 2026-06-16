from django.shortcuts import render
from .models import Event
def home(request):
    return render(request,'home.html')

def UpcomingEvents(request):
        name = request.GET.get('q')
        if name:
            events = Event.objects.filter(EventName__icontains=name)
        else:
            events = Event.objects.all()
        return render(request,'upcoming_events.html',{'events':events})
    
# Create your views here.
