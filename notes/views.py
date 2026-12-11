import platform

import django
from django.db import connection
from django.shortcuts import render

from .models import Note


def home(request):
    return render(
        request,
        "notes/home.html",
        {
            "notes": Note.objects.all()[:10],
            "database": connection.vendor,
            "python": platform.python_version(),
            "django": django.get_version(),
        },
    )
