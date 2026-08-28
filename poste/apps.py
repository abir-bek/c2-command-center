from django.apps import AppConfig


class PosteConfig(AppConfig):
    name = 'poste'
    def ready(self):
        import poste.signals