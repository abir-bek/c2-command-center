from django.contrib import admin
from .models import LoginLog

admin.site.site_header = "Gestion de Poste Polise"  # Titre principal en haut du panneau
admin.site.site_title = "Panneau d'Administration"          # Titre sur l'onglet du navigateur
admin.site.index_title = "Tableau de Bord"
@admin.register(LoginLog)
class LoginLogAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "login_time",
        "logout_time",
        "session_duration",
    )

    readonly_fields = (
        "user",
        "login_time",
        "logout_time",
    )

    search_fields = (
        "user__username",
    )

    list_filter = (
        "login_time",
        "logout_time",
    )

    def session_duration(self, obj):
        return obj.duration()

    session_duration.short_description = "Duration"