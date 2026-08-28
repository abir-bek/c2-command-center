from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

def group_required(*group_name):
    def decorator(view_func):
        @login_required
        def _wrapped_view(request, *args, **kwargs):
            if request.user.is_superuser or request.user.groups.filter(name__in=group_name).exists():
                return view_func(request, *args, **kwargs)
            return HttpResponseForbidden('forbidden vous avez pas acces')
        return _wrapped_view
    return decorator
