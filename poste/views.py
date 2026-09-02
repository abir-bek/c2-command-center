from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .decorators import group_required
from django.contrib.auth.models import User
from django.db import transaction
from django.contrib import messages
from django.core.paginator import Paginator
import pandas as pd
from django.views.decorators.cache import never_cache

from .models import (Person, PatrolUnit, Incident, Intervention, Arrest, Evidence, WantedPerson, UserApp)
from django.db.models import Q
from authenticate.models import LoginLog
from django.utils import timezone
from datetime import datetime

from .forms import (IncidentForm, InterventionForm, ArrestForm, EvidenceForm, WantedPersonForm, PersonForm, UserAppForm, UserAppEditForm)

from django.utils.timezone import now
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa


@never_cache
@group_required('admin')
@login_required
def home(request):
    incident_count = Incident.objects.count()
    intervention_count = Intervention.objects.count()
    arrest_count = Arrest.objects.count()
    evidence_count = Evidence.objects.count()
    user_number = UserApp.objects.count()
    wanted_count = WantedPerson.objects.count()

    today = now().date()
    incident_today = Incident.objects.filter(timestamp__date=today).count()
    intervention_today = Intervention.objects.filter(timestamp__date=today).count()
    arrest_today = Arrest.objects.filter(timestamp__date=today).count()
    evidence_today = Evidence.objects.filter(timestamp__date=today).count()

    context = {
        'personel': incident_count, 
        'visite': evidence_count,
        'service': intervention_count,
        'fournisseur': arrest_count,
        
        'incident_count': incident_count,
        'intervention_count': intervention_count,
        'arrest_count': arrest_count,
        'evidence_count': evidence_count,
        'interdit_number': wanted_count,
        'wanted_count': wanted_count,
        'user_number': user_number,
        
        'personel_today': incident_today,
        'visite_today': evidence_today,
        'service_today': intervention_today,
        'fournisseur_today': arrest_today,
        
        'incident_today': incident_today,
        'intervention_today': intervention_today,
        'arrest_today': arrest_today,
        'evidence_today': evidence_today,
    }

    return render(request, 'dashborad.html', context)


@never_cache
@login_required
def welcome(request):
    return render(request, 'welcome.html')


# ================== INCIDENTS ==================
@never_cache
@login_required
def incident_list(request):
    trac = Incident.objects.select_related('reported_by').all().order_by('-timestamp')
    query = request.GET.get('search')
    status_filter = request.GET.get('status')

    if query:
        trac = trac.filter(
            Q(reported_by__name__icontains=query) |
            Q(location__icontains=query) |
            Q(code__icontains=query)
        )
    if status_filter:
        trac = trac.filter(status=status_filter)

    paginator = Paginator(trac, 10) 
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {'trac': page_obj, 'page_obj': page_obj, 'query': query, 'status': status_filter}
    return render(request, 'personel/list.html', context)

@never_cache
@login_required
@group_required('agent')
def incident_add(request):
    if request.method == 'POST':
        form = IncidentForm(request.POST)
        if form.is_valid():
            form.save(user=request.user)
            messages.success(request, "Incident ajouté avec succès")
            return redirect('incident-list')
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = IncidentForm()
    return render(request, 'personel/add.html', {'form': form})

@never_cache
@login_required
def incident_details(request, code):
    trac = get_object_or_404(Incident, code=code)
    return render(request, 'personel/detail.html', {'trac': trac})


# ================== INTERVENTIONS ==================
@never_cache
@login_required
def intervention_list(request):
    trac = Intervention.objects.select_related('incident', 'unit').all().order_by('-timestamp')
    query = request.GET.get('search')
    status_filter = request.GET.get('status')

    if query:
        trac = trac.filter(
            Q(unit__callsign__icontains=query) |
            Q(incident__code__icontains=query) |
            Q(code__icontains=query)
        )
    if status_filter:
        trac = trac.filter(status=status_filter)

    paginator = Paginator(trac, 10)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {'trac': page_obj, 'page_obj': page_obj, 'query': query, 'status': status_filter}
    return render(request, 'service/list.html', context)

@never_cache
@login_required
@group_required('agent')
def intervention_add(request):
    if request.method == 'POST':
        form = InterventionForm(request.POST)
        if form.is_valid():
            form.save(user=request.user)
            messages.success(request, "Intervention ajoutée avec succès")
            return redirect('intervention-list')
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = InterventionForm()
    return render(request, 'service/add.html', {'form': form})

@never_cache
@login_required
def intervention_details(request, code):
    trac = get_object_or_404(Intervention, code=code)
    return render(request, 'service/detail.html', {'trac': trac})


# ================== ARRESTATIONS ==================
@never_cache
@login_required
def arrest_list(request):
    trac = Arrest.objects.select_related('suspect', 'incident').all().order_by('-timestamp')
    query = request.GET.get('search')

    if query:
        trac = trac.filter(
            Q(suspect__name__icontains=query) |
            Q(reason__icontains=query) |
            Q(code__icontains=query)
        )

    paginator = Paginator(trac, 10)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'fournisseur/list.html', {'trac': page_obj, 'page_obj': page_obj, 'search': query or ''})

@never_cache
@login_required
@group_required('agent')
def arrest_add(request):
    if request.method == 'POST':
        form = ArrestForm(request.POST)
        if form.is_valid():
            form.save(user=request.user)
            messages.success(request, "Arrestation enregistrée avec succès")
            return redirect('arrest-list')
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = ArrestForm()
    return render(request, 'fournisseur/add.html', {'form': form})

@never_cache
@login_required
def arrest_details(request, code):
    trac = get_object_or_404(Arrest, code=code)
    return render(request, 'fournisseur/detail.html', {'trac': trac})


# ================== PIECES A CONVICTION (EVIDENCE) ==================
@never_cache
@login_required
def evidence_list(request):
    trac = Evidence.objects.select_related('incident').all().order_by('-timestamp')
    query = request.GET.get('search')

    if query:
        trac = trac.filter(
            Q(description__icontains=query) |
            Q(incident__code__icontains=query) |
            Q(code__icontains=query)
        )

    paginator = Paginator(trac, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'visite/list.html', {'trac': page_obj, 'page_obj': page_obj, 'search': query or ''})

@never_cache
@login_required
def evidence_add(request):
    if request.method == 'POST':
        form = EvidenceForm(request.POST)
        if form.is_valid():
            form.save(user=request.user)
            messages.success(request, "Pièce à conviction ajoutée avec succès")
            return redirect('evidence-list')
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = EvidenceForm()
    return render(request, 'visite/add.html', {'form': form})

@never_cache
@login_required
def evidence_details(request, code):
    trac = get_object_or_404(Evidence, code=code)
    return render(request, 'visite/detail.html', {'trac': trac})


# ================== WANTED PERSONS (BLACKLIST) ==================
@never_cache
@login_required
def wanted_list(request):
    trac = WantedPerson.objects.all().order_by('-created_at')
    query = request.GET.get('search')

    if query:
        trac = trac.filter(
            Q(code__icontains=query) | 
            Q(name__icontains=query) | 
            Q(nin__icontains=query)
        )
    paginator = Paginator(trac, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'bl/list.html', {'trac': page_obj, 'page_obj': page_obj, 'search': query or ''})

@never_cache
@login_required
@group_required('admin')
def wanted_import_excel(request):
    if request.method == "POST":
        file = request.FILES.get("file")
        if not file:
            messages.error(request, "Aucun fichier sélectionné")
            return redirect('wanted-list')
        try:
            df = pd.read_excel(file)
            with transaction.atomic():
                for _, row in df.iterrows():
                    WantedPerson.objects.get_or_create(
                        name=row.get("name"),
                        nin=row.get("nin"),
                        defaults={
                            "danger_level": row.get("danger_level", "Standard"),
                            "warrant_details": row.get("warrant_details"),
                        }
                    )
            messages.success(request, "Import terminé avec succès")
        except Exception as e:
            messages.error(request, f"Erreur import: {str(e)}")
        return redirect('wanted-list')
    return redirect('wanted-list')

@never_cache
@login_required
@group_required('admin')
def wanted_add(request):
    if request.method == 'POST':
        form = WantedPersonForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Avis de recherche ajouté avec succès")
            return redirect('wanted-list')
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = WantedPersonForm()
    return render(request, 'bl/add.html', {'form': form})

@never_cache
@login_required
def wanted_details(request, code):
    trac = get_object_or_404(WantedPerson, code=code)
    return render(request, 'bl/detail.html', {'trac': trac})


# ================== USER MANAGEMENT (UNCHANGED) ==================
@never_cache
@login_required
@group_required('admin')
def user_list(request):
    trac = UserApp.objects.all().order_by('-insert_in')
    
    # Protect superuser from being seen by normal admins
    if not request.user.is_superuser:
        trac = trac.exclude(user__is_superuser=True)

    query = request.GET.get('search', '')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')

    if query:
        trac = trac.filter(
            Q(user__username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    if date_from:
        date_from = datetime.strptime(date_from, "%Y-%m-%d")
        date_from = timezone.make_aware(date_from)
    if date_to:
        date_to = datetime.strptime(date_to, "%Y-%m-%d")
        date_to = timezone.make_aware(date_to)
        date_to = date_to.replace(hour=23, minute=59, second=59)

    if date_from and date_to:
        trac = trac.filter(user__loginlog__login_time__range=(date_from, date_to)).distinct()
    elif date_from:
        trac = trac.filter(user__loginlog__login_time__gte=date_from).distinct()
    elif date_to:
        trac = trac.filter(user__loginlog__login_time__lte=date_to).distinct()

    paginator = Paginator(trac, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'user/list.html', {
        'trac': page_obj, 'page_obj': page_obj, 'search': query,
        'date_from': request.GET.get('date_from', ''),
        'date_to': request.GET.get('date_to', ''),
    })

@never_cache
@login_required
@group_required('admin')
def user_add(request):
    if request.method == 'POST':
        form = UserAppForm(request.POST)
        if form.is_valid():
            form.save(user=request.user)
            messages.success(request, "Utilisateur ajouter avec succès")
            return redirect('user-list')
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = UserAppForm()
    return render(request, 'user/add.html', {'form': form})

@login_required
@never_cache
@group_required('admin')
def user_details(request, code):
    trac = get_object_or_404(UserApp, code=code)
    
    if trac.user.is_superuser and not request.user.is_superuser:
        messages.error(request, "Accès refusé. Vous ne pouvez pas voir le profil d'un superutilisateur.")
        return redirect('user-list')
        
    logs = LoginLog.objects.filter(user=trac.user).order_by('-login_time')
    total_logins = logs.count()
    last_login = logs.first()
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')

    if date_from:
        logs = logs.filter(login_time__date__gte=date_from)
    if date_to:
        logs = logs.filter(login_time__date__lte=date_to)

    paginator = Paginator(logs, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'trac': trac, 'logs': page_obj, 'page_obj': page_obj,
        'date_from': date_from, 'date_to': date_to,
        'total_logins': total_logins, 'last_login': last_login,
    }
    return render(request, 'user/detail.html', context)

@never_cache
@login_required
@group_required('admin')
def user_edit(request, code):
    trac = get_object_or_404(UserApp, code=code)
    
    if trac.user.is_superuser and not request.user.is_superuser:
        messages.error(request, "Accès refusé. Vous ne pouvez pas modifier un superutilisateur.")
        return redirect('user-list')
        
    if request.method == 'POST':
        form = UserAppEditForm(request.POST, instance=trac)
        if form.is_valid():
            form.save()
            messages.success(request, "Utilisateur modifié avec succès")
            return redirect('user-edit', code=code)
        else:
            messages.error(request, "Erreur dans le formulaire")
    else:
        form = UserAppEditForm(instance=trac, initial={
            'username': trac.user.username,
            'group': trac.user.groups.first(),
        })
    return render(request, 'user/edit.html', {'trac': trac, 'form': form})

@login_required
@group_required('admin')
def user_desactive(request, code):
    user_app = get_object_or_404(UserApp, code=code)
    
    if user_app.user.is_superuser and not request.user.is_superuser:
        messages.error(request, "Accès refusé. Vous ne pouvez pas désactiver un superutilisateur.")
        return redirect('user-list')
        
    user_app.is_active = False
    user_app.save()
    user_app.user.is_active = False
    user_app.user.save()
    messages.success(request, "Utilisateur désactivé avec succès.")
    return redirect('user-list')

@login_required
@group_required('admin')
def user_active(request, code):
    user_app = get_object_or_404(UserApp, code=code)
    
    if user_app.user.is_superuser and not request.user.is_superuser:
        messages.error(request, "Accès refusé. Vous ne pouvez pas activer un superutilisateur.")
        return redirect('user-list')
        
    user_app.is_active = True
    user_app.save()
    user_app.user.is_active = True
    user_app.user.save()
    messages.success(request, "Utilisateur activé avec succès.")
    return redirect('user-list')


# ================== PDF REPORTS ==================
def generate_pdf_report(request, model_class, template_name, title_prefix):
    current_session = LoginLog.objects.filter(user=request.user).order_by('-login_time').first()
    if not current_session:
        messages.error(request, "Aucune session trouvée.")
        return redirect('home')

    # Evidence has created_at instead of timestamp? Wait, Evidence has timestamp and created_at. Incident has timestamp.
    # WantedPerson has created_at. I'll use `timestamp` dynamically.
    if hasattr(model_class, 'timestamp'):
        time_field = 'timestamp'
    else:
        time_field = 'created_at'

    filters = {'added_by': request.user, f'{time_field}__gte': current_session.login_time}
    
    movements = model_class.objects.filter(**filters).order_by(f'-{time_field}')

    context = {
        'movements': movements,
        'session': current_session,
        'today': timezone.now().date(),
        'user': request.user,
        'stats': {'total': movements.count()}
    }

    response = HttpResponse(content_type='application/pdf')
    filename = f"{title_prefix}_Report_{request.user.username}.pdf"
    
    if request.GET.get('action') == 'view':
        response['Content-Disposition'] = f'inline; filename="{filename}"'
    else:
        response['Content-Disposition'] = f'attachment; filename="{filename}"'

    template = get_template(template_name)
    html = template.render(context)
    pisa_status = pisa.CreatePDF(html, dest=response)

    if pisa_status.err:
        return HttpResponse("Error generating PDF", status=500)
    return response

@login_required
@group_required('agent')
def incident_session_report(request):
    return generate_pdf_report(request, Incident, 'personel/session_report.html', 'Incident')

@login_required
@group_required('agent')
def intervention_session_report(request):
    return generate_pdf_report(request, Intervention, 'service/session_report.html', 'Intervention')

@login_required
@group_required('agent')
def arrest_session_report(request):
    return generate_pdf_report(request, Arrest, 'fournisseur/session_report.html', 'Arrestation')

@login_required
@group_required('agent')
def evidence_session_report(request):
    return generate_pdf_report(request, Evidence, 'visite/session_report.html', 'Piece_Conviction')

@login_required
def cloture_session_page(request):
    return render(request, 'cloture_session.html')
