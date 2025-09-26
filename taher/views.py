from django.shortcuts import render
from django.http import HttpResponse

def hello_taher(request):
    return HttpResponse('hello taher')
