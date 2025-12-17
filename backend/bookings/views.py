from django.http import HttpResponse


def hello(request):
    return HttpResponse("creating a first function")
