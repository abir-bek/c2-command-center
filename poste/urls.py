from django.urls import path
from .views import (
    home,
    welcome,
    incident_list,
    incident_add,
    incident_details,
    intervention_add,
    intervention_details,
    intervention_list,
    arrest_add,
    arrest_details,
    arrest_list,
    evidence_list,
    evidence_add,
    evidence_details,
    wanted_details,
    wanted_list,
    wanted_add,
    user_details,
    user_list,
    user_add,
    user_edit,
    user_desactive,
    wanted_import_excel,
    user_active,
    incident_session_report,
    arrest_session_report,
    intervention_session_report,
    evidence_session_report,
    cloture_session_page
)

urlpatterns = [

    # Project
    path('', welcome, name='welcome'),
    path('dashboard/', home, name='dashboard'),
    path('rapport/', cloture_session_page, name='rapport'),

    # incidents
    path('lists/personel/', incident_list, name='incident-list'),
    path('ajouter/personel/', incident_add, name='incident-add'),
    path('details/personel/<str:code>', incident_details, name='incident-details'),
    path("personel/session-report/", incident_session_report, name="incident-session-report"),

    # interventions
    path('lists/service/', intervention_list, name='intervention-list'),
    path('ajouter/service/', intervention_add, name='intervention-add'),
    path('details/service/<str:code>', intervention_details, name='intervention-details'),
    path("service/session-report/", intervention_session_report, name="intervention-session-report"),

    # arrest
    path('lists/fournisseur/', arrest_list, name='arrest-list'),
    path('ajouter/fournisseur/', arrest_add, name='arrest-add'),
    path('details/fournisseur/<str:code>', arrest_details, name='arrest-details'),
    path("fournisseur/session-report/", arrest_session_report, name="arrest-session-report"),
    
    # evidence
    path('lists/visite/', evidence_list, name='evidence-list'),
    path('ajouter/visite/', evidence_add, name='evidence-add'),
    path('details/visite/<str:code>', evidence_details, name='evidence-details'),    
    path("visite/session-report/", evidence_session_report, name="evidence-session-report"),

    # wanted
    path('lists/interdit/', wanted_list, name='wanted-list'),
    path('ajouter/interdit/', wanted_add, name='wanted-add'),
    path('details/interdit/<str:code>', wanted_details, name='wanted-details'),
    path('import/interdit/', wanted_import_excel, name='wanted-import'),   

    # user
    path('lists/utilisateur/', user_list, name='user-list'),
    path('ajouter/utilisateur/', user_add, name='user-add'),
    path('details/utilisateur/<str:code>', user_details, name='user-details'),
    path('modifier/utilisateur/<str:code>', user_edit, name='user-edit'),
    path('desactive/utilisateur/<str:code>', user_desactive, name='user-desactive'),
    path('active/utilisateur/<str:code>', user_active, name='user-active'),
]