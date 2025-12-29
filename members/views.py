from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member

def members(request):
    members = Member.objects.all().values()
    template = loader.get_template('members.html')
    
    return HttpResponse(template.render({'members': members}))

def details(request, id):
    member = Member.objects.get(id=id)
    template = loader.get_template('details.html')
    
    return HttpResponse(template.render({'member': member}))

def main(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())