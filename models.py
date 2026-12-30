from django.db import models
class Property(models.Model):
 TYPES=[('House','House'),('Apartment','Apartment'),('Land','Land'),('Commercial','Commercial')]
 LISTINGS=[('For Sale','For Sale'),('For Rent','For Rent')]
 STATUS=[('Available','Available'),('Rented','Rented'),('Sold','Sold'),('Pending','Pending')]
 title=models.CharField(max_length=160)
 property_type=models.CharField(max_length=30,choices=TYPES)
 listing_type=models.CharField(max_length=20,choices=LISTINGS)
 status=models.CharField(max_length=20,choices=STATUS,default='Available')
 price=models.DecimalField(max_digits=14,decimal_places=2)
 address=models.CharField(max_length=255)
 bedrooms=models.PositiveSmallIntegerField(default=0)
 bathrooms=models.PositiveSmallIntegerField(default=0)
 description=models.TextField(blank=True)
 image=models.ImageField(upload_to='properties/',blank=True,null=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.title
class Customer(models.Model):
 TYPES=[('Buyer','Buyer'),('Tenant','Tenant'),('Owner','Owner'),('Seller','Seller')]
 full_name=models.CharField(max_length=120)
 phone=models.CharField(max_length=30)
 email=models.EmailField(blank=True)
 customer_type=models.CharField(max_length=20,choices=TYPES)
 notes=models.TextField(blank=True)
 def __str__(self): return self.full_name
class RentalPayment(models.Model):
 property=models.ForeignKey(Property,on_delete=models.PROTECT)
 customer=models.ForeignKey(Customer,on_delete=models.PROTECT)
 amount=models.DecimalField(max_digits=12,decimal_places=2)
 payment_date=models.DateField()
 period=models.CharField(max_length=50)
 reference=models.CharField(max_length=100,blank=True)
 def __str__(self): return f'{self.customer} - {self.period}'
class Inquiry(models.Model):
 property=models.ForeignKey(Property,on_delete=models.CASCADE)
 customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
 message=models.TextField(blank=True)
 inquiry_date=models.DateTimeField(auto_now_add=True)
 status=models.CharField(max_length=20,choices=[('New','New'),('Contacted','Contacted'),('Closed','Closed')],default='New')
