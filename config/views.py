from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from farmers.models import Farmer
from fertilizers.models import Fertilizer
from distribution.models import Distribution


@login_required(login_url='login')
def home(request):

    profile = getattr(request.user, 'profile', None)

    if profile is None:
        return render(request, 'access_denied.html')

    if profile.role == 'FARMER':

        try:
            farmer = request.user.farmer_record
        except Farmer.DoesNotExist:
            return render(request, 'farmer_dashboard.html', {
                'farmer': None,
                'distributions': [],
            })

        distributions = Distribution.objects.filter(
            farmer=farmer
        ).select_related(
            'fertilizer'
        ).order_by('-created_at')

        context = {
            'farmer': farmer,
            'distributions': distributions,
        }

        return render(
            request,
            'farmer_dashboard.html',
            context
        )

    if profile.role in ['ADMIN', 'STAFF']:

        context = {
            'farmer_count': Farmer.objects.count(),
            'fertilizer_count': Fertilizer.objects.count(),
            'distribution_count': Distribution.objects.count(),
            'farmers': Farmer.objects.all().order_by('-registered_at'),
            'fertilizers': Fertilizer.objects.all().order_by('-created_at'),
            'recent_distributions': Distribution.objects.select_related(
                'farmer', 'fertilizer'
            ).order_by('-created_at'),
        }

        return render(request, 'index.html', context)

    return render(request, 'access_denied.html')
