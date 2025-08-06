from django.contrib import admin
from .models import Customers,Team,Works, Expertise

# Register your models here.
admin.site.register(Customers)
admin.site.register(Team)
admin.site.register(Works)
admin.site.register(Expertise)