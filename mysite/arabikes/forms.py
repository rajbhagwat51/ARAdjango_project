from django.forms import ModelForm
from .models import custumer, booking

class custumerform(ModelForm):
  class Meta:
    model=custumer
    fields='__all__'


class bookingform(ModelForm):
  class Meta:
    model=booking
    fields='__all__'