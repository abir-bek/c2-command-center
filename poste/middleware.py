import os
from django.shortcuts import redirect
from django.contrib import messages

class DemoSandboxMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and request.user.username == 'demo':
            # Bloquer l'accès à l'administration Django
            admin_url = os.environ.get('ADMIN_URL', 'admin-secret-portal')
            if request.path.startswith(f'/{admin_url}/'):
                messages.error(request, "Accès refusé. L'administration est désactivée dans la version démo.")
                return redirect('dashboard')

            # Limiter à 5 ajouts par formulaire (basé sur la session)
            if request.method == 'POST' and '/ajouter/' in request.path:
                # Extraire le nom du module depuis l'URL (ex: 'personel', 'service', etc.)
                form_name = request.path.strip('/').split('/')[-1]
                session_key = f'demo_add_count_{form_name}'
                
                count = request.session.get(session_key, 0)
                
                if count >= 5:
                    messages.error(request, "Limite de démonstration atteinte (5 ajouts maximum par formulaire).")
                    return redirect(request.path)
                
                # Continuer le traitement de la requête
                response = self.get_response(request)
                
                # Si la réponse est 302 (Redirect), c'est que le formulaire a été sauvegardé avec succès
                if response.status_code == 302:
                    request.session[session_key] = count + 1
                    
                return response
                
        return self.get_response(request)
