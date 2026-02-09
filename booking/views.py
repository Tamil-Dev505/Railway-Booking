from django.views.generic import ListView, CreateView, UpdateView, DeleteView,TemplateView
from django.urls import reverse_lazy
from .models import Train, Passenger, Booking
from.forms import TrainForm


class HomeView(TemplateView):
    template_name = 'booking/home.html'

# Train Views
class TrainListView(ListView):
    model = Train
    template_name = 'booking/train_list.html'

class TrainCreateView(CreateView):
    model = Train
    form_class = TrainForm
    template_name = 'booking/train_form.html'
    success_url = reverse_lazy('train_list')

class TrainUpdateView(UpdateView):
    model = Train
    form_class = TrainForm
    template_name = 'booking/train_form.html'
    success_url = reverse_lazy('train_list')

class TrainDeleteView(DeleteView):
    model = Train
    template_name = 'booking/train_confirm_delete.html'
    success_url = reverse_lazy('train_list')

# Passenger Views
class PassengerListView(ListView):
    model = Passenger
    template_name = 'booking/passenger_list.html'

class PassengerCreateView(CreateView):
    model = Passenger
    fields = '__all__'
    template_name = 'booking/passenger_form.html'
    success_url = reverse_lazy('passenger_list')

class PassengerUpdateView(UpdateView):
    model = Passenger
    fields = '__all__'
    template_name = 'booking/passenger_form.html'
    success_url = reverse_lazy('passenger_list')

class PassengerDeleteView(DeleteView):
    model = Passenger
    template_name = 'booking/passenger_confirm_delete.html'
    success_url = reverse_lazy('passenger_list')

# Booking Views
class BookingListView(ListView):
    model = Booking
    template_name = 'booking/booking_list.html'

class BookingCreateView(CreateView):
    model = Booking
    fields = '__all__'
    template_name = 'booking/booking_form.html'
    success_url = reverse_lazy('booking_list')

class BookingUpdateView(UpdateView):
    model = Booking
    fields = '__all__'
    template_name = 'booking/booking_form.html'
    success_url = reverse_lazy('booking_list')

class BookingDeleteView(DeleteView):
    model = Booking
    template_name = 'booking/booking_confirm_delete.html'
    success_url = reverse_lazy('booking_list')
