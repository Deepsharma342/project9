from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Create or reset the local development demo administrator."

    def handle(self, *args, **options):
        User = get_user_model()
        user, created = User.objects.get_or_create(username="admin", defaults={
            "email": "admin@localhost", "is_staff": True, "is_superuser": True,
            "is_active": True,
        })
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.set_password("Admin@12345")
        user.save()
        self.stdout.write(self.style.SUCCESS(
            "Demo admin ready: username=admin password=Admin@12345 (local development only)."
        ))
