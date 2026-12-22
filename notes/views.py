from django.db import connection
from django.shortcuts import render

from .models import Note


def home(request):
    if request.method == 'POST':
        Note.objects.create(body=request.POST.get('body', 'hello')[:200])
    return render(request, 'notes/home.html', {'notes': Note.objects.order_by('-id')[:20], 'database': connection.vendor})
