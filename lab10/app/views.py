from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import NoteForm


def notes_page(request):

    notes = Note.objects.all()

    if request.method == "POST":

        form = NoteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('notes')

    else:
        form = NoteForm()

    return render(request, "notes.html", {
        "form": form,
        "notes": notes
    })


def delete_note(request, id):

    note = get_object_or_404(Note, id=id)
    note.delete()

    return redirect('notes')


def edit_note(request, id):

    note = get_object_or_404(Note, id=id)

    if request.method == "POST":

        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect('notes')

    else:
        form = NoteForm(instance=note)

    notes = Note.objects.all()

    return render(request, "notes.html", {
        "form": form,
        "notes": notes
    })