from django.shortcuts import render, redirect, get_object_or_404
from .models import Petition, PetitionVote
from django.contrib.auth.decorators import login_required

def index(request):
    petitions = Petition.objects.all().order_by('-created_at')
    template_data = {
        'title': 'Petitions',
        'petitions': petitions,
    }
    return render(request, 'petitions/index.html', {'template_data': template_data})


@login_required
def create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title and description:
            Petition.objects.create(
                title=title,
                description=description,
                created_by=request.user
            )
            return redirect('petitions.index')

    template_data = {'title': 'New Petition'}
    return render(request, 'petitions/create.html', {'template_data': template_data})


    
@login_required
def vote(request, petition_id):
    petition = get_object_or_404(Petition, id=petition_id)
    vote, created = PetitionVote.objects.get_or_create(
        petition=petition,
        user=request.user
    )
    if not created:
        vote.delete()  # toggle off if already voted
    return redirect('petitions.index')
