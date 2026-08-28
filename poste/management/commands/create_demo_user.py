import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from poste.models import UserApp

class Command(BaseCommand):
    help = 'Create a demo user for Render production safely and idempotently'

    def handle(self, *args, **kwargs):
        password = os.environ.get('DEMO_USER_PASSWORD')
        if not password:
            self.stdout.write(self.style.WARNING("DEMO_USER_PASSWORD environment variable not set. Skipping demo user creation."))
            return

        self.stdout.write("Initializing demo user setup...")

        # Ensure groups exist
        admin_group, _ = Group.objects.get_or_create(name='admin')
        agent_group, _ = Group.objects.get_or_create(name='agent')

        # Get or create the demo user
        demo_user, created = User.objects.get_or_create(
            username='demo',
            defaults={'email': 'demo@postepolice.com'}
        )

        if created:
            self.stdout.write("New 'demo' user created. Configuring...")
        else:
            self.stdout.write("'demo' user already exists. Updating permissions/roles to ensure consistency.")

        # Always update password and permissions to ensure consistency across deployments
        demo_user.set_password(password)
        demo_user.is_superuser = True
        demo_user.is_staff = True
        demo_user.save()

        # Ensure both groups are assigned for full access
        demo_user.groups.add(admin_group, agent_group)

        # Ensure UserApp exists so it shows up in dashboard properly
        UserApp.objects.get_or_create(
            user=demo_user,
            defaults={'first_name': 'Demo', 'last_name': 'Account'}
        )

        self.stdout.write(self.style.SUCCESS("Successfully configured the 'demo' user!"))
