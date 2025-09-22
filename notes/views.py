from django.shortcuts import render, get_object_or_404, redirect

# Create your views here, function based views
from notes.models import Note
from datetime import datetime
from django.contrib.auth.decorators import login_required  
from django.http import Http404
from django.contrib import messages


# @login_required(login_url='/admin/login/')
# def list_page(request):
#     notes = Note.objects.all().order_by('-created_at')
#     current_time = datetime.now()
#     return render(request, 'notes/notes_list.html', {'notes': notes, 'current_time': current_time})


# @login_required(login_url='/admin/login/')
# def detail_page(request, note_id):
#     try:
#         note = Note.objects.get(id=note_id)
#     except Note.DoesNotExist:
#         raise Http404("Note not found")
#     return render(request, 'notes/note_detail.html', {'note': note})

# class based views
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.views.generic.edit import DeleteView
from django.views import View
from notes.models import Note
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import NoteForm


class NoteListView(LoginRequiredMixin, ListView):
    model = Note
    template_name = 'notes/notes_list.html'
    context_object_name = 'notes'
    login_url = '/admin/login/'
    ordering = ['-created_at']


class NoteDetailView(LoginRequiredMixin, DetailView):
    model = Note
    template_name = 'notes/note_detail.html'
    context_object_name = 'note'
    login_url = '/admin/login/'


class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    template_name = 'notes/notes_form.html'
    form_class = NoteForm
    success_url = '/notes/'  # Redirect to notes list after creation
    login_url = '/admin/login/'


class NoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Note
    template_name = 'notes/notes_form.html'
    form_class = NoteForm
    success_url = '/notes/'  # Redirect to notes list after update
    login_url = '/admin/login/'


class NoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Note
    template_name = 'notes/note_confirm_delete.html'
    success_url = '/notes/'  # Redirect to notes list after deletion
    login_url = '/admin/login/' 


class AddLikeView(LoginRequiredMixin, View):
    login_url = '/admin/login/'

    def post(self, request, pk):
        note = get_object_or_404(Note, pk=pk)
        note.likes += 1
        note.save()
        messages.success(request, f'You liked "{note.title}"!')
        return redirect('notes:list')


class PopularNoteListView(LoginRequiredMixin, ListView):
    model = Note
    template_name = 'notes/notes_list.html'
    context_object_name = 'notes'
    login_url = '/admin/login/'
    ordering = ['-created_at']
    queryset = Note.objects.filter(likes__gt=10)  # Example filter for popular notes
