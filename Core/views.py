from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *

def create_note(request):
    if request.method == "POST" :
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("notes")
    else:
      form = NoteForm()

    return render(request, 'create_note.html', {"form":form})


def display_notes(request):
    notes = Note.objects.all()
    return render(request, "homepage.html", {"notes":notes})

def delete_notes(request, pk):
  note = get_object_or_404(Note, pk=pk)
  note.delete()
  return redirect("notes")






