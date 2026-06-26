from django.shortcuts import render
from django.utils import timezone
from django.http import HttpResponseRedirect
from django.views import generic
from django.urls import reverse
from django.core.exceptions import ValidationError

from . import models
from . import forms


def add_entry(request):
    if request.method == "GET":
        context = {
            "today": timezone.localdate(),
        }
        return render(request, 'entries/add_entry.html', context)

    elif request.method == "POST":
        form = forms.EntryForm(request.POST)
        if form.is_valid():
            form.created = timezone.localtime()
            form.save()
            return HttpResponseRedirect(reverse('entries:index'))
    else:
        form = forms.EntryForm()
        
    return render(request, 'entries/add_entry.html', {"form": form})
    


#def entry_added(request, entry_id):

    #return HttpResponseRedirect(reverse("entries:entry-added", args=(entries.id,)))


class EntryListView(generic.ListView):
    model = models.Entry

class EntryDetailView(generic.DetailView):
    model = models.Entry