from django.template import loader
from django.http import HttpResponse
from django.shortcuts import render
from .models import Member

def index(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())

def members(request):
    members_list = Member.objects.all()
    return render(request, 'members.html', {'members_list': members_list})