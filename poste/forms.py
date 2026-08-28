from django import forms
from .models import Person, PatrolUnit, Incident, Intervention, Arrest, Evidence, WantedPerson, UserApp
from django.utils import timezone
from django.contrib.auth.models import Group, User
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction


class IncidentForm(forms.Form):
    reporter_name = forms.CharField(max_length=255, required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du déclarant'}))
    reporter_phone = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Téléphone'}))

    type = forms.ChoiceField(choices=Incident.Type.choices, widget=forms.Select(attrs={'class': 'form-control'}))
    status = forms.ChoiceField(choices=Incident.Status.choices, widget=forms.Select(attrs={'class': 'form-control'}))
    location = forms.CharField(max_length=255, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu'}))
    description = forms.CharField(
        widget=forms.Textarea(attrs={"class":"form-control", "rows": 4, "placeholder": "Description de l'incident..."}),
        required=False
    )
    timestamp = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'})
    )

    def save(self, user=None):
        reporter = None
        if self.cleaned_data.get('reporter_name'):
            reporter = Person.objects.create(
                name=self.cleaned_data.get('reporter_name'),
                phone=self.cleaned_data.get('reporter_phone'),
                role='reporter'
            )

        incident = Incident.objects.create(
            type=self.cleaned_data.get('type'),
            status=self.cleaned_data.get('status'),
            location=self.cleaned_data.get('location'),
            description=self.cleaned_data.get('description'),
            reported_by=reporter,
            timestamp=self.cleaned_data.get('timestamp') or timezone.now(),
            added_by=user
        )
        return incident


class InterventionForm(forms.Form):
    unit_callsign = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Indicatif (ex: Alpha-1)'}))
    unit_type = forms.ChoiceField(choices=PatrolUnit.Type.choices, widget=forms.Select(attrs={'class': 'form-control'}))
    
    incident = forms.ModelChoiceField(queryset=Incident.objects.all(), widget=forms.Select(attrs={'class': 'form-control'}))
    status = forms.ChoiceField(choices=Intervention.Status.choices, widget=forms.Select(attrs={'class': 'form-control'}))
    
    observation = forms.CharField(
        widget=forms.Textarea(attrs={"class":"form-control", "rows": 4, "placeholder": "Observation..."}),
        required=False
    )
    timestamp = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'})
    )

    def save(self, user=None):
        unit, created = PatrolUnit.objects.get_or_create(
            callsign=self.cleaned_data.get('unit_callsign'),
            defaults={'type': self.cleaned_data.get('unit_type')}
        )

        intervention = Intervention.objects.create(
            incident=self.cleaned_data.get('incident'),
            unit=unit,
            status=self.cleaned_data.get('status'),
            observation=self.cleaned_data.get('observation'),
            timestamp=self.cleaned_data.get('timestamp') or timezone.now(),
            added_by=user
        )
        return intervention


class ArrestForm(forms.Form):
    suspect_name = forms.CharField(max_length=255, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du suspect'}))
    suspect_nin = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'NIN'}))
    
    incident = forms.ModelChoiceField(queryset=Incident.objects.all(), required=False, widget=forms.Select(attrs={'class': 'form-control'}))
    reason = forms.CharField(max_length=255, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Motif de l\'arrestation'}))
    cell_number = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Numéro de cellule'}))
    
    observation = forms.CharField(
        widget=forms.Textarea(attrs={"class":"form-control", "rows": 4, "placeholder": "Observation..."}),
        required=False
    )
    timestamp = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'})
    )

    def save(self, user=None):
        suspect = Person.objects.create(
            name=self.cleaned_data.get('suspect_name'),
            nin=self.cleaned_data.get('suspect_nin'),
            role='suspect'
        )

        arrest = Arrest.objects.create(
            suspect=suspect,
            incident=self.cleaned_data.get('incident'),
            reason=self.cleaned_data.get('reason'),
            cell_number=self.cleaned_data.get('cell_number'),
            observation=self.cleaned_data.get('observation'),
            timestamp=self.cleaned_data.get('timestamp') or timezone.now(),
            added_by=user
        )
        return arrest


class EvidenceForm(forms.Form):
    incident = forms.ModelChoiceField(queryset=Incident.objects.all(), widget=forms.Select(attrs={'class': 'form-control'}))
    description = forms.CharField(max_length=255, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Description de l\'objet'}))
    storage_location = forms.CharField(max_length=255, required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de stockage'}))
    
    observation = forms.CharField(
        widget=forms.Textarea(attrs={"class":"form-control", "rows": 4, "placeholder": "Observation..."}),
        required=False
    )
    timestamp = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'})
    )

    def save(self, user=None):
        evidence = Evidence.objects.create(
            incident=self.cleaned_data.get('incident'),
            description=self.cleaned_data.get('description'),
            storage_location=self.cleaned_data.get('storage_location'),
            observation=self.cleaned_data.get('observation'),
            timestamp=self.cleaned_data.get('timestamp') or timezone.now(),
            added_by=user
        )
        return evidence


class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['role', 'name', 'nin', 'phone']
        widgets = {
            'role': forms.Select(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'nin': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'NIN'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Téléphone'}),
        }


class WantedPersonForm(forms.ModelForm):
    class Meta:
        model = WantedPerson
        fields = ['name', 'nin', 'danger_level', 'warrant_details']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'nin': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'NIN'}),
            'danger_level': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Niveau de danger'}),
            'warrant_details': forms.Textarea(attrs={'class': 'form-control', "rows": 4, 'placeholder': "Détails du mandat..."}),
        }


class UserAppForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

    group = forms.ModelChoiceField(
        queryset=Group.objects.filter(name='agent'),
        required=True,
        empty_label="Choisis le role",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = UserApp
        fields = ['first_name', 'last_name', 'phone_number']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom', 'required': 'True'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom', 'required': 'True'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Numéro'}),
        }

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError("Username déjà utilisé")
        return username
    
    def save(self, user=None):
        try:
            user = User.objects.create_user(
                username=self.cleaned_data['username'],
                password=self.cleaned_data['password']
            )

            group = self.cleaned_data['group']
            user.groups.add(group)

            instance = super().save(commit=False)
            instance.user = user
            instance.save()

            return instance
        except IntegrityError:
            raise ValidationError("Erreur lors de la création de l'utilisateur")


class UserAppEditForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
        'placeholder': 'Laisser vide si inchangé'
    }),
        required=False
    )

    group = forms.ModelChoiceField(
        queryset=Group.objects.filter(name__in=['admin', 'agent']),
        required=True,
        empty_label="Choisis le role"
    )

    class Meta:
        model = UserApp
        fields = ['first_name', 'last_name', 'phone_number']

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exclude(id=self.instance.user.id).exists():
            raise ValidationError("Username déjà utilisé")
        return username

    def save(self, user=None, commit=True):
        try:
            with transaction.atomic():
                instance = super().save(commit=False)
                user_obj = instance.user
                user_obj.username = self.cleaned_data['username']
                password = self.cleaned_data.get('password')
                if password:
                    user_obj.set_password(password)
                user_obj.save()
                group = self.cleaned_data['group']
                user_obj.groups.clear()
                user_obj.groups.add(group)
                if commit:
                    instance.save()
                return instance
        except Exception as e:
            raise ValidationError(f"Erreur: {str(e)}")
