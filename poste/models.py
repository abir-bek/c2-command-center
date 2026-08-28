from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
import random


def generate_unique_id(prefix, model_class):
    chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
    while True:  
        code = f"{prefix}-{''.join(random.choices(chars, k=7))}"
        if not model_class.objects.filter(code=code).exists():
            return code


class UserApp(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=20, unique=True, editable=False)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    phone_number = models.CharField(max_length=15, blank=True)
    is_active = models.BooleanField(default=True)
    insert_in = models.DateTimeField(auto_now_add=True)
    update_in = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('USR', UserApp)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.user.username


class Person(models.Model):
    class Role(models.TextChoices):
        REPORTER = 'reporter', 'Déclarant'
        VICTIM = 'victim', 'Victime'
        WITNESS = 'witness', 'Témoin'
        SUSPECT = 'suspect', 'Suspect'

    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.REPORTER)
    name = models.CharField(max_length=255, blank=True, null=True)
    nin = models.CharField(max_length=50, blank=True, null=True, verbose_name="Numéro d'Identité")
    phone = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('PER', Person)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"


class PatrolUnit(models.Model):
    class Type(models.TextChoices):
        CAR = 'car', 'Voiture'
        MOTORCYCLE = 'moto', 'Moto'
        FOOT = 'foot', 'Pédestre'

    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    callsign = models.CharField(max_length=100, blank=True, null=True, verbose_name="Indicatif (ex: Alpha-1)")
    type = models.CharField(max_length=20, choices=Type.choices, default=Type.CAR)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('UNT', PatrolUnit)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.callsign}"


class Incident(models.Model):
    class Type(models.TextChoices):
        THEFT = 'theft', 'Vol'
        ASSAULT = 'assault', 'Agression'
        ACCIDENT = 'accident', 'Accident'
        OTHER = 'other', 'Autre'

    class Status(models.TextChoices):
        PENDING = 'pending', 'En attente'
        DISPATCHED = 'dispatched', 'En cours'
        RESOLVED = 'resolved', 'Résolu'

    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    type = models.CharField(max_length=20, choices=Type.choices)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    
    location = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    
    reported_by = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, blank=True, related_name='reported_incidents')
    
    timestamp = models.DateTimeField(default=timezone.now)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='incident_addedby') 

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('INC', Incident)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Incident {self.code} - {self.get_type_display()}"


class Intervention(models.Model):
    class Status(models.TextChoices):
        EN_ROUTE = 'en_route', 'En Route'
        ON_SCENE = 'on_scene', 'Sur Place'
        CLEARED = 'cleared', 'Terminé'

    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    incident = models.ForeignKey(Incident, on_delete=models.CASCADE, related_name='interventions')
    unit = models.ForeignKey(PatrolUnit, on_delete=models.CASCADE)
    
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.EN_ROUTE)
    observation = models.TextField(blank=True, null=True)

    timestamp = models.DateTimeField(default=timezone.now)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='intervention_addedby') 
    created_at = models.DateTimeField(auto_now_add=True) 

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('INT', Intervention)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.unit} sur {self.incident}"


class Arrest(models.Model):
    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    suspect = models.ForeignKey(Person, on_delete=models.CASCADE, limit_choices_to={'role': 'suspect'})
    incident = models.ForeignKey(Incident, on_delete=models.SET_NULL, null=True, blank=True)
    
    reason = models.CharField(max_length=255, blank=True, null=True)
    cell_number = models.CharField(max_length=50, blank=True, null=True)
    rights_read = models.BooleanField(default=True)
    observation = models.TextField(blank=True, null=True)

    timestamp = models.DateTimeField(default=timezone.now)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='arrest_addedby') 
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('ARR', Arrest)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Arrestation: {self.suspect}"


class Evidence(models.Model):
    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    incident = models.ForeignKey(Incident, on_delete=models.CASCADE, related_name='evidence')
    
    description = models.CharField(max_length=255, blank=True, null=True)
    storage_location = models.CharField(max_length=255, blank=True, null=True)
    observation = models.TextField(blank=True, null=True)

    timestamp = models.DateTimeField(default=timezone.now)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='evidence_addedby') 
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('EVD', Evidence)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Pièce: {self.description} ({self.incident})"


class WantedPerson(models.Model):
    code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    name = models.CharField(max_length=255, blank=True, null=True)
    nin = models.CharField(max_length=255, blank=True, null=True)
    
    warrant_details = models.TextField(blank=True, null=True)
    danger_level = models.CharField(max_length=50, blank=True, null=True, default="Standard")
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_id('WNT', WantedPerson)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Recherché: {self.name}"
