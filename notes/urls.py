from django.urls import path
from . import views

app_name = 'notes'
urlpatterns = [
    # function based views
    # http://127.0.0.1:8000/notes/
    # path('', views.list_page, name='list'),
    # path('<int:note_id>/', views.detail_page, name='detail'),  # e.g., /notes/1/

    # class based views
    path('', views.NoteListView.as_view(), name='list'),
    path('<int:pk>/', views.NoteDetailView.as_view(), name='detail'),  # e.g., /notes/1/
    path('create/', views.NoteCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.NoteUpdateView.as_view(), name='edit'),  # e.g., /notes/1/edit/
    path('<int:pk>/delete/', views.NoteDeleteView.as_view(), name='delete'),  # e.g., /notes/1/delete/
    path('<int:pk>/like/', views.AddLikeView.as_view(), name='like'),  # e.g., /notes/1/like/  
    path('popular/', views.PopularNoteListView.as_view(), name='popular'),
]