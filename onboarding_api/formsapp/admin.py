from django.contrib import admin
from .models import LoanApplication, SavingsAccount, BusinessRegistration, Document

# Register your models here.
admin.site.register(LoanApplication)
admin.site.register(SavingsAccount)
admin.site.register(BusinessRegistration)
admin.site.register(Document)