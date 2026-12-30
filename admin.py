from django.contrib import admin
from .models import Room, Booking
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "room_type", "price_per_night", "capacity", "is_available")
    list_filter = ("room_type", "is_available")
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("user", "room", "check_in", "check_out", "status")
    list_filter = ("status",)
