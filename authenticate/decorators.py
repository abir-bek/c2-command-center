from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required

def group_user(group_name):
    def decrator(view_func):
        @login_required
        def wrapper(request, *args, **kwargs):
            if request.user.authenticated and request.user.groups.filter(name=group_name).exists():
                return view_func(request, *args, **kwargs)
            else:
                return HttpResponseRedirect('/home/')
        return wrapper
    return decrator


