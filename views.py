from datetime import date
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BookingForm, RegisterForm
from .models import Booking, Room

def home(request):
    return render(request, "booking/home.html", {"rooms": Room.objects.filter(is_available=True)})

def room_detail(request, room_id):
    room = get_object_or_404(Room, pk=room_id, is_available=True)
    return render(request, "booking/room_detail.html", {"room": room})

@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, pk=room_id, is_available=True)
    form = BookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        start, end = form.cleaned_data["check_in"], form.cleaned_data["check_out"]
        guests = form.cleaned_data["guests"]
        if guests > room.capacity:
            form.add_error("guests", f"This room allows up to {room.capacity} guests.")
        elif Booking.objects.filter(room=room, status__in=["Pending", "Confirmed"],
                                    check_in__lt=end, check_out__gt=start).exists():
            form.add_error(None, "This room is already booked for those dates.")
        else:
            booking = form.save(commit=False)
            booking.user, booking.room = request.user, room
            booking.save()
            messages.success(request, "Booking request submitted.")
            return redirect("my_bookings")
    return render(request, "booking/book_room.html", {"room": room, "form": form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related("room").order_by("-created_at")
    return render(request, "booking/my_bookings.html", {"bookings": bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    if request.method == "POST":
        booking.status = "Cancelled"
        booking.save(update_fields=["status"])
    return redirect("my_bookings")

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")
    return render(request, "registration/register.html", {"form": form})

@user_passes_test(lambda user: user.is_staff)
def dashboard(request):
    return render(request, "booking/dashboard.html", {
        "rooms": Room.objects.count(), "available": Room.objects.filter(is_available=True).count(),
        "bookings": Booking.objects.count(), "pending": Booking.objects.filter(status="Pending").count(),
        "recent": Booking.objects.select_related("user", "room").order_by("-created_at")[:10],
    })
