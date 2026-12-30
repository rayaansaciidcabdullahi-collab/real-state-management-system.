from django.conf import settings
from django.db import models

class Room(models.Model):
    TYPES = [("Single", "Single"), ("Double", "Double"), ("Deluxe", "Deluxe"), ("Suite", "Suite")]
    name = models.CharField(max_length=100)
    room_type = models.CharField(max_length=20, choices=TYPES)
    description = models.TextField()
    price_per_night = models.DecimalField(max_digits=9, decimal_places=2)
    capacity = models.PositiveIntegerField(default=2)
    image_url = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS = [("Pending", "Pending"), ("Confirmed", "Confirmed"), ("Cancelled", "Cancelled")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.PROTECT)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)
    @property
    def nights(self):
        return (self.check_out - self.check_in).days
    @property
    def total_price(self):
        return self.nights * self.room.price_per_night
    def __str__(self):
        return f"{self.user} - {self.room}"
