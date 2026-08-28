from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.models import User
import random
from datetime import timedelta

from poste.models import Person, PatrolUnit, Incident, Intervention, Arrest, Evidence, WantedPerson

class Command(BaseCommand):
    help = 'Injects dummy demo data into the DB idempotently.'

    def handle(self, *args, **options):
        # 1. Skip if already injected
        if Incident.objects.count() > 0:
            self.stdout.write(self.style.WARNING("Demo data already exists (Incidents found). Skipping injection."))
            return

        self.stdout.write("Injecting demo data for C2 Dispatch System...")

        # Get the first active superuser to attribute data to
        admin_user = User.objects.filter(is_superuser=True).first()
        if not admin_user:
            admin_user = User.objects.first()

        now = timezone.now()

        # Create Patrol Units
        units = []
        for callsign in ['Alpha-1', 'Bravo-2', 'Charlie-3', 'Delta-4']:
            unit, created = PatrolUnit.objects.get_or_create(
                callsign=callsign,
                defaults={'type': random.choice(['car', 'moto'])}
            )
            units.append(unit)

        # Create Persons
        persons = []
        names = ["Jean Dupont", "Marie Curie", "Ahmed Benali", "Sarah Connor", "John Doe", "Ali Yilmaz"]
        for name in names:
            person, created = Person.objects.get_or_create(
                name=name,
                defaults={
                    'role': random.choice(['reporter', 'victim', 'witness', 'suspect']),
                    'phone': f"0{random.randint(500000000, 799999999)}",
                    'nin': str(random.randint(1000000000, 9999999999))
                }
            )
            persons.append(person)

        # Ensure we have at least one suspect
        suspect = persons[-1]
        suspect.role = 'suspect'
        suspect.save()

        # Create Incidents & Interventions
        incident_types = ['theft', 'assault', 'accident', 'other']
        statuses = ['pending', 'dispatched', 'resolved']

        for i in range(15):
            incident_time = now - timedelta(days=random.randint(0, 10), hours=random.randint(0, 23))
            
            incident = Incident.objects.create(
                type=random.choice(incident_types),
                status=random.choice(statuses),
                location=f"Rue {random.randint(1, 100)}, Quartier Central",
                description=f"Signalement d'incident automatique N° {i}",
                reported_by=random.choice(persons),
                timestamp=incident_time,
                added_by=admin_user
            )

            # Create Interventions for some incidents
            if incident.status in ['dispatched', 'resolved']:
                Intervention.objects.create(
                    incident=incident,
                    unit=random.choice(units),
                    status='cleared' if incident.status == 'resolved' else 'on_scene',
                    observation="Intervention en cours ou terminée.",
                    timestamp=incident_time + timedelta(minutes=15),
                    added_by=admin_user
                )

            # Create Arrests for some resolved assaults or thefts
            if incident.status == 'resolved' and incident.type in ['theft', 'assault'] and random.random() > 0.5:
                Arrest.objects.create(
                    suspect=suspect,
                    incident=incident,
                    reason=f"Suspect appréhendé suite à {incident.get_type_display()}",
                    cell_number=f"C-{random.randint(1,5)}",
                    timestamp=incident_time + timedelta(minutes=45),
                    added_by=admin_user
                )

            # Create Evidence for some incidents
            if random.random() > 0.6:
                Evidence.objects.create(
                    incident=incident,
                    description=random.choice(['Arme blanche', 'Téléphone volé', 'Drogue', 'Véhicule saisi']),
                    storage_location=f"Casier {random.randint(10, 99)}",
                    timestamp=incident_time + timedelta(minutes=30),
                    added_by=admin_user
                )

        # Create Wanted Persons
        WantedPerson.objects.get_or_create(
            name="Rachid L'évadé",
            defaults={
                'nin': "9876543210",
                'danger_level': "Elevé",
                'warrant_details': "Recherché pour vol à main armée."
            }
        )

        self.stdout.write(self.style.SUCCESS('Successfully injected demo data!'))
