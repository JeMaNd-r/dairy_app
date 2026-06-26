from django.contrib import admin
from django.urls import path, include

from . import views

app_name = "entries"
urlpatterns = [
    path('new-entry/', views.add_entry, name = "add-entry"),
    path('index/', views.EntryListView.as_view(), name = "index"), #leads to entry_list.html
    path('entry/<int:pk>', views.EntryDetailView.as_view(), name = "entry") #leads to entry_detail.html
]