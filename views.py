from django.shortcuts import render,redirect
from django.db.models import Q,Sum
from .models import Property,Customer,RentalPayment,Inquiry
def dashboard(request):
 return render(request,'estate/dashboard.html',{'property_count':Property.objects.count(),'available_count':Property.objects.filter(status='Available').count(),'customer_count':Customer.objects.count(),'rent_total':RentalPayment.objects.aggregate(t=Sum('amount'))['t'] or 0,'latest':Property.objects.order_by('-created_at')[:6]})
def properties(request):
 q=request.GET.get('q','')
 rows=Property.objects.all().order_by('-created_at')
 if q: rows=rows.filter(Q(title__icontains=q)|Q(address__icontains=q))
 return render(request,'estate/properties.html',{'rows':rows,'q':q})
def add_property(request):
 if request.method=='POST':
  d=request.POST
  Property.objects.create(title=d['title'],property_type=d['property_type'],listing_type=d['listing_type'],price=d['price'],address=d['address'],status=d['status'],bedrooms=d.get('bedrooms') or 0,bathrooms=d.get('bathrooms') or 0,description=d.get('description',''),image=request.FILES.get('image'))
  return redirect('properties')
 return render(request,'estate/add_property.html')
def customers(request):
 return render(request,'estate/customers.html',{'rows':Customer.objects.all()})
def add_customer(request):
 if request.method=='POST':
  d=request.POST
  Customer.objects.create(full_name=d['full_name'],phone=d['phone'],email=d.get('email',''),customer_type=d['customer_type'],notes=d.get('notes',''))
  return redirect('customers')
 return render(request,'estate/add_customer.html')
def payments(request):
 return render(request,'estate/payments.html',{'rows':RentalPayment.objects.select_related('property','customer').all()})
def inquiries(request):
 return render(request,'estate/inquiries.html',{'rows':Inquiry.objects.select_related('property','customer').all()})
