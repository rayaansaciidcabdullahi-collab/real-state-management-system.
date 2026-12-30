from datetime import date
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Booking

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["check_in", "check_out", "guests"]
        widgets = {"check_in": forms.DateInput(attrs={"type": "date"}),
                   "check_out": forms.DateInput(attrs={"type": "date"})}
    def clean(self):
        data = super().clean()
        start, end = data.get("check_in"), data.get("check_out")
        if start and start < date.today():
            self.add_error("check_in", "Check-in cannot be in the past.")
        if start and end and end <= start:
            self.add_error("check_out", "Check-out must be after check-in.")
        return data
