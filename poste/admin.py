from django.contrib import admin
from .models import UserApp, Person, PatrolUnit, Incident, Intervention, Arrest, Evidence, WantedPerson

admin.site.register(UserApp)
admin.site.register(Person)
admin.site.register(PatrolUnit)
admin.site.register(Incident)
admin.site.register(Intervention)
admin.site.register(Arrest)
admin.site.register(Evidence)
admin.site.register(WantedPerson)
