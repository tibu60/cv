from django.views.generic import View
from django.shortcuts import render,redirect

from newsletters.models import NewsletterUser
from newsletters.models import Newsletter

from newsletters.forms import NewsletterUserSignUpForm,NewsletterCreationForm
from django.conf import settings
from django.template.loader import render_to_string
from django.core.mail import send_mail,EmailMessage
from django.contrib import messages


class HomeView(View):
    def get(self, request, *args, **kwags):
        context={
            
        }
        return render(request, 'index.html', context)
    
    
class ProyectView(View):
    def get(self, request, *args, **kwargs):
        context={
            
        }
        return render(request, 'proyect.html', context)    
    
    
class ContactView(View):
    def get(self, request, *args, **kwargs):
        context={
        }
        return render(request, 'contact.html', context)  
    
    def post(self, request, *args, **kwargs):
        
        
        form = NewsletterUserSignUpForm(request.POST or None)
        
        if request.method=='POST':
            if form.is_valid():
                email = form.cleaned_data.get('email')
                if NewsletterUser.objects.filter(email=email).exists():
                    messages.warning(request, 'El email ya existe!')
                else:
                    instance = form.save()
                    
                    
                    
                        
        
        message_name = request.POST['nombre']
        message_email = request.POST['email']
        message_phone = request.POST['numero']
        message = request.POST['mensaje']
        
        send_mail(
            message_name,
            message,
            message_email,
            ['metabit96@gmail.com'],
        )
        messages.success(request, 'Tu mensaje fue enviado correctamente. ¡Gracias por contactarme!')
        
        context={
        }
        return render(request, 'contact.html', context)
    
    
    
class Tecnologys(View):
    def get(self, request, *args, **kwargs):
        context={
            
        }
        return render(request, 'tecnologys.html', context)      