from django.shortcuts import render

# Create your views here.
def index(request):
    template_data = {'title':'Movies Store'}
    return render(request, 'home/index.html',
                  {'template_data':template_data})

def about(request):
    data = {'Name':['ABC','XYZ'],'Num':5}
    return render(request, 'home/about.html',
                  {'d':data})