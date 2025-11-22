from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import CourrierEntrant
from .models import CourrierSortant

@login_required
def dashboard(request):
    context = {
        "entrants_count": 15,
    }
    return render(request, "courriels/dashboard.html", context)


def courriers_entrants(request):
    courriers = CourrierEntrant.objects.all().order_by('-date_reception')
    return render(request, "courriels/courriers_entrants.html", {"courriers": courriers})

def courriers_sortants(request):
    courriers = CourrierSortant.objects.all().order_by('-date_envoi')
    return render(request, "courriels/courriers_sortants.html", {"courriers": courriers})
