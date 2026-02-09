from django.urls import path
from .views import *

urlpatterns = [

    path('', HomeView.as_view(), name='home'),  
    # Trains
    path('trains/', TrainListView.as_view(), name='train_list'),
    path('trains/add/', TrainCreateView.as_view(), name='train_add'),
    path('trains/<int:pk>/edit/', TrainUpdateView.as_view(), name='train_edit'),
    path('trains/<int:pk>/delete/', TrainDeleteView.as_view(), name='train_delete'),

    # Passengers
    path('passengers/', PassengerListView.as_view(), name='passenger_list'),
    path('passengers/add/', PassengerCreateView.as_view(), name='passenger_add'),
    path('passengers/<int:pk>/edit/', PassengerUpdateView.as_view(), name='passenger_edit'),
    path('passengers/<int:pk>/delete/', PassengerDeleteView.as_view(), name='passenger_delete'),

    # Bookings
    path('bookings/', BookingListView.as_view(), name='booking_list'),
    path('bookings/add/', BookingCreateView.as_view(), name='booking_add'),
    path('bookings/<int:pk>/edit/', BookingUpdateView.as_view(), name='booking_edit'),
    path('bookings/<int:pk>/delete/', BookingDeleteView.as_view(), name='booking_delete'),
]
