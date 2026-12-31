from django.shortcuts import render

# Home page view
def index(request):
    '''
    View returns the index page of the app
    '''
    return render(request, 'home/index.html')
