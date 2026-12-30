from django.contrib import admin
from .models import Property,Customer,RentalPayment,Inquiry
admin.site.register(Property)
admin.site.register(Customer)
admin.site.register(RentalPayment)
admin.site.register(Inquiry)
