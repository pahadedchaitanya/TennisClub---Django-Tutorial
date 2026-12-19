from django.template import loader
from django.http import HttpResponse
from django.shortcuts import render
from .models import Member

def index(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('members.html')
    context = {
    'mymembers': mymembers,
  }
    return HttpResponse(template.render(context, request))