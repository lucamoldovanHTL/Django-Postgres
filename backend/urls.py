"""URL configuration for LearnIT backend project."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/users/', include('users.urls')),
    path('api/subjects/', include('subjects.urls')),
    path('api/courses/', include('courses.urls')),
    path('api/notes/', include('notes.urls')),
    path('api/flashcards/', include('flashcards.urls')),
    path('api/quizzes/', include('quizzes.urls')),
    path('api/planner/', include('planner.urls')),
    path('api/progress/', include('progress.urls')),
    path('api/ai/', include('ai.urls')),
    path('', include('common.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
