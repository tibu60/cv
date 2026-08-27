from django.contrib import admin
from .models import Newsletter,NewsletterUser

# Register your models here.

admin.site.register(NewsletterUser)
admin.site.register(Newsletter)
