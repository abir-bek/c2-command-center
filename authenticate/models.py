from django.db import models
from django.contrib.auth.models import User

from django.db import models
from django.contrib.auth.models import User


class LoginLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    login_time = models.DateTimeField(auto_now_add=True)
    logout_time = models.DateTimeField(null=True, blank=True)

    def duration(self):
        if not self.logout_time:
            return "Still connected"

        total_seconds = int(
            (self.logout_time - self.login_time).total_seconds()
        )

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        return f"{hours}h {minutes}m {seconds}s"

    def __str__(self):
        return f"{self.user.username} - {self.login_time}"