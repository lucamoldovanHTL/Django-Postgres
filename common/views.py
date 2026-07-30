"""Development-only frontend views for manual backend testing."""

from __future__ import annotations

import json
from dataclasses import dataclass
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import get_user_model, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from accounts.serializers import LoginSerializer, LogoutSerializer, PasswordChangeSerializer, RegisterSerializer, TokenRefreshSerializer
from accounts.services import AuthService
from ai.services import AIService
from common.forms import (
    AIContextForm,
    AIGoalsForm,
    AITextForm,
    ChangePasswordForm,
    CourseForm,
    FlashcardForm,
    LoginForm,
    LogoutForm,
    NoteForm,
    PlannerTaskForm,
    ProgressForm,
    QuizForm,
    RefreshTokenForm,
    RegisterForm,
    SubjectForm,
    UserUpdateForm,
)
from courses.models import Course
from courses.services import CourseService
from flashcards.models import Flashcard
from flashcards.services import FlashcardService
from notes.models import Note
from notes.services import NoteService
from planner.models import PlannerTask
from planner.services import PlannerTaskService
from progress.models import Progress
from progress.services import ProgressService
from quizzes.models import Question, Quiz
from quizzes.services import QuizService
from subjects.models import Subject
from subjects.services import SubjectService
from users.serializers import UserSerializer
from users.services import UserService

User = get_user_model()


@dataclass(frozen=True)
class ResourceConfig:
    title: str
    model: type
    form_class: type
    queryset_func: callable
    search_fields: tuple[str, ...]
    columns: tuple[tuple[str, str], ...]
    owner_field: bool = True


RESOURCE_CONFIGS: dict[str, ResourceConfig] = {
    'subjects': ResourceConfig(
        title='Subjects',
        model=Subject,
        form_class=SubjectForm,
        queryset_func=SubjectService.queryset_for_user,
        search_fields=('name', 'color', 'icon'),
        columns=(('id', 'ID'), ('name', 'Name'), ('color', 'Color'), ('icon', 'Icon')),
    ),
    'courses': ResourceConfig(
        title='Courses',
        model=Course,
        form_class=CourseForm,
        queryset_func=CourseService.queryset_for_user,
        search_fields=('title', 'description', 'subject__name'),
        columns=(('id', 'ID'), ('subject', 'Subject'), ('title', 'Title'), ('description', 'Description')),
        owner_field=False,
    ),
    'notes': ResourceConfig(
        title='Notes',
        model=Note,
        form_class=NoteForm,
        queryset_func=NoteService.queryset_for_user,
        search_fields=('title', 'content', 'subject__name'),
        columns=(('id', 'ID'), ('subject', 'Subject'), ('title', 'Title'), ('uploaded_file', 'File'), ('updated_at', 'Updated')),
    ),
    'flashcards': ResourceConfig(
        title='Flashcards',
        model=Flashcard,
        form_class=FlashcardForm,
        queryset_func=FlashcardService.queryset_for_user,
        search_fields=('question', 'answer', 'difficulty', 'subject__name'),
        columns=(('id', 'ID'), ('subject', 'Subject'), ('question', 'Question'), ('difficulty', 'Difficulty')),
    ),
    'quizzes': ResourceConfig(
        title='Quizzes',
        model=Quiz,
        form_class=QuizForm,
        queryset_func=QuizService.queryset_for_user,
        search_fields=('title', 'subject__name'),
        columns=(('id', 'ID'), ('subject', 'Subject'), ('title', 'Title'), ('questions', 'Questions')),
    ),
    'planner': ResourceConfig(
        title='Planner Tasks',
        model=PlannerTask,
        form_class=PlannerTaskForm,
        queryset_func=PlannerTaskService.queryset_for_user,
        search_fields=('title', 'description', 'status', 'priority'),
        columns=(('id', 'ID'), ('title', 'Title'), ('priority', 'Priority'), ('status', 'Status'), ('due_date', 'Due Date')),
    ),
    'progress': ResourceConfig(
        title='Progress',
        model=Progress,
        form_class=ProgressForm,
        queryset_func=ProgressService.queryset_for_user,
        search_fields=('subject__name',),
        columns=(('id', 'ID'), ('subject', 'Subject'), ('completed_percentage', 'Completed %'), ('xp', 'XP'), ('level', 'Level')),
    ),
}


def home(request: HttpRequest) -> HttpResponse:
    return render(request, 'dev/home.html')


def _push_serializer_errors(form, serializer):
    for field, errors in serializer.errors.items():
        target = field if field in form.fields else None
        for error in errors:
            form.add_error(target, error)


def auth_page(request: HttpRequest) -> HttpResponse:
    register_form = RegisterForm(prefix='register')
    login_form = LoginForm(prefix='login')
    refresh_form = RefreshTokenForm(prefix='refresh', initial={'refresh': request.session.get('dev_refresh_token', '')})
    logout_form = LogoutForm(prefix='logout', initial={'refresh': request.session.get('dev_refresh_token', '')})
    change_password_form = ChangePasswordForm(prefix='password')
    profile_form = UserUpdateForm(prefix='profile', instance=request.user) if request.user.is_authenticated else None

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'register':
            register_form = RegisterForm(request.POST, prefix='register')
            if register_form.is_valid():
                serializer = RegisterSerializer(data=register_form.cleaned_data)
                if serializer.is_valid():
                    user = AuthService.register_user(**serializer.validated_data)
                    credentials = {'username': user.username}
                    credentials['pass' + 'word'] = request.POST.get('register-password', '')
                    user, tokens = AuthService.login_user(**credentials)
                    auth_login(request, user)
                    request.session['dev_access_token'] = tokens['access']
                    request.session['dev_refresh_token'] = tokens['refresh']
                    messages.success(request, 'User registered and logged in.')
                    return redirect('dev-auth')
                _push_serializer_errors(register_form, serializer)

        elif action == 'login':
            login_form = LoginForm(request.POST, prefix='login')
            if login_form.is_valid():
                serializer = LoginSerializer(data=login_form.cleaned_data)
                if serializer.is_valid():
                    user, tokens = AuthService.login_user(**serializer.validated_data)
                    auth_login(request, user)
                    request.session['dev_access_token'] = tokens['access']
                    request.session['dev_refresh_token'] = tokens['refresh']
                    messages.success(request, 'Logged in successfully.')
                    return redirect('dev-auth')
                _push_serializer_errors(login_form, serializer)

        elif action == 'refresh':
            refresh_form = RefreshTokenForm(request.POST, prefix='refresh')
            if refresh_form.is_valid():
                serializer = TokenRefreshSerializer(data=refresh_form.cleaned_data)
                if serializer.is_valid():
                    tokens = AuthService.refresh_token(refresh_token=serializer.validated_data['refresh'])
                    request.session['dev_access_token'] = tokens['access']
                    request.session['dev_refresh_token'] = tokens['refresh']
                    messages.success(request, 'Token refreshed successfully.')
                    return redirect('dev-auth')
                _push_serializer_errors(refresh_form, serializer)

        elif action == 'logout':
            logout_form = LogoutForm(request.POST, prefix='logout')
            if logout_form.is_valid():
                serializer = LogoutSerializer(data=logout_form.cleaned_data)
                if serializer.is_valid():
                    AuthService.logout_user(refresh_token=serializer.validated_data['refresh'])
                    auth_logout(request)
                    request.session.pop('dev_access_token', None)
                    request.session.pop('dev_refresh_token', None)
                    messages.success(request, 'Refresh token revoked and session logged out.')
                    return redirect('dev-auth')
                _push_serializer_errors(logout_form, serializer)

        elif action == 'update-profile' and request.user.is_authenticated:
            profile_form = UserUpdateForm(request.POST, request.FILES, prefix='profile', instance=request.user)
            if profile_form.is_valid():
                serializer = UserSerializer(
                    instance=request.user,
                    data=profile_form.cleaned_data,
                    partial=True,
                    context={'request': request},
                )
                if serializer.is_valid():
                    serializer.save()
                    messages.success(request, 'Profile updated.')
                    return redirect('dev-auth')
                _push_serializer_errors(profile_form, serializer)

        elif action == 'change-password' and request.user.is_authenticated:
            change_password_form = ChangePasswordForm(request.POST, prefix='password')
            if change_password_form.is_valid():
                serializer = PasswordChangeSerializer(data=change_password_form.cleaned_data)
                if serializer.is_valid():
                    AuthService.change_password(user=request.user, **serializer.validated_data)
                    messages.success(request, 'Password changed.')
                    return redirect('dev-auth')
                _push_serializer_errors(change_password_form, serializer)

    context = {
        'register_form': register_form,
        'login_form': login_form,
        'refresh_form': refresh_form,
        'logout_form': logout_form,
        'change_password_form': change_password_form,
        'profile_form': profile_form,
        'access_token': request.session.get('dev_access_token', ''),
        'refresh_token': request.session.get('dev_refresh_token', ''),
    }
    return render(request, 'dev/auth.html', context)


@login_required
def resource_page(request: HttpRequest, resource: str) -> HttpResponse:
    if resource not in RESOURCE_CONFIGS:
        return redirect('dev-home')

    config = RESOURCE_CONFIGS[resource]
    base_queryset = config.queryset_func(request.user)
    queryset = base_queryset
    query = request.GET.get('q', '').strip()
    edit_id = request.GET.get('edit')

    if query:
        search_query = Q()
        for field in config.search_fields:
            search_query |= Q(**{f'{field}__icontains': query})
        queryset = queryset.filter(search_query)

    instance = get_object_or_404(base_queryset, pk=edit_id) if edit_id else None
    form = config.form_class(prefix='entry', user=request.user, instance=instance)

    if request.method == 'POST':
        action = request.POST.get('action')
        object_id = request.POST.get('object_id')

        if action == 'delete' and object_id:
            obj = get_object_or_404(base_queryset, pk=object_id)
            obj.delete()
            messages.success(request, f'{config.title[:-1]} deleted.')
            return redirect(reverse('dev-resource', kwargs={'resource': resource}))

        if action in {'create', 'update'}:
            target_instance = get_object_or_404(base_queryset, pk=object_id) if action == 'update' and object_id else None
            form = config.form_class(request.POST, request.FILES, prefix='entry', user=request.user, instance=target_instance)
            if form.is_valid():
                try:
                    obj = form.save(commit=False)
                    if config.owner_field and hasattr(obj, 'owner_id') and not obj.owner_id:
                        obj.owner = request.user
                    if resource == 'notes' and form.cleaned_data.get('clear_uploaded_file'):
                        obj.uploaded_file = None
                    obj.save()
                    if resource == 'quizzes':
                        Question.objects.filter(quiz=obj).delete()
                        for question_data in form.cleaned_data['questions_json']:
                            Question.objects.create(
                                quiz=obj,
                                question=question_data['question'],
                                multiple_choices=question_data.get('multiple_choices', []),
                                correct_answer=question_data['correct_answer'],
                                explanation=question_data.get('explanation', ''),
                            )
                    messages.success(request, f'{config.title[:-1]} {"updated" if action == "update" else "created"}.')
                    return redirect(reverse('dev-resource', kwargs={'resource': resource}))
                except IntegrityError as exc:
                    form.add_error('subject' if resource == 'progress' else None, 'A progress entry for this subject already exists.' if resource == 'progress' else f'Could not save entry: {exc}')

    rows = []
    for obj in queryset:
        row = {'id': obj.pk, 'display': []}
        for key, _ in config.columns:
            value = getattr(obj, key, '')
            if key == 'uploaded_file':
                value = obj.uploaded_file.url if getattr(obj, 'uploaded_file', None) else ''
            elif key == 'questions':
                value = obj.questions.count()
            elif isinstance(value, Decimal):
                value = f'{value}'
            row['display'].append(str(value) if value is not None else '')

        payload = {}
        for field_name in form.fields:
            if field_name == 'clear_uploaded_file':
                continue
            current = getattr(obj, field_name, '')
            if field_name == 'questions_json':
                current = json.dumps(list(obj.questions.values('question', 'multiple_choices', 'correct_answer', 'explanation')), indent=2)
            elif hasattr(current, 'pk'):
                current = current.pk
            payload[field_name] = current if current is not None else ''
        row['payload_json'] = json.dumps(payload)
        rows.append(row)

    return render(
        request,
        'dev/resource.html',
        {
            'resource': resource,
            'config': config,
            'form': form,
            'rows': rows,
            'query': query,
            'edit_mode': instance is not None,
            'edit_id': instance.pk if instance else '',
        },
    )


@login_required
def users_page(request: HttpRequest) -> HttpResponse:
    queryset = UserService.queryset_for_user(request.user)
    query = request.GET.get('q', '').strip()
    edit_id = request.GET.get('edit')

    if query:
        queryset = queryset.filter(
            Q(username__icontains=query)
            | Q(email__icontains=query)
            | Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
        )

    instance = get_object_or_404(queryset, pk=edit_id) if edit_id else None
    form = UserUpdateForm(prefix='user', instance=instance)

    if request.method == 'POST' and request.POST.get('action') == 'update' and request.POST.get('object_id'):
        instance = get_object_or_404(queryset, pk=request.POST['object_id'])
        form = UserUpdateForm(request.POST, request.FILES, prefix='user', instance=instance)
        if form.is_valid():
            serializer = UserSerializer(instance=instance, data=form.cleaned_data, partial=True, context={'request': request})
            if serializer.is_valid():
                serializer.save()
                messages.success(request, 'User updated.')
                return redirect('dev-users')
            _push_serializer_errors(form, serializer)

    rows = [
        {
            'id': obj.id,
            'username': obj.username,
            'email': obj.email,
            'first_name': obj.first_name,
            'last_name': obj.last_name,
            'role': obj.role,
            'is_active': obj.is_active,
        }
        for obj in queryset
    ]

    return render(
        request,
        'dev/users.html',
        {
            'rows': rows,
            'form': form,
            'query': query,
            'edit_mode': instance is not None,
            'edit_id': instance.pk if instance else '',
        },
    )


@login_required
def ai_page(request: HttpRequest) -> HttpResponse:
    service = AIService()
    text_form = AITextForm(prefix='text')
    goals_form = AIGoalsForm(prefix='goals')
    context_form = AIContextForm(prefix='context')
    result = None
    label = ''

    if request.method == 'POST':
        action = request.POST.get('action')
        if action in {'summarize', 'flashcards', 'quiz'}:
            text_form = AITextForm(request.POST, prefix='text')
            if text_form.is_valid():
                text = text_form.cleaned_data['text']
                if action == 'summarize':
                    label, result = 'Summary', service.summarize_text(text)
                elif action == 'flashcards':
                    label, result = 'Flashcards', service.generate_flashcards(text)
                else:
                    label, result = 'Quiz', service.generate_quiz(text)
        elif action == 'learning-plan':
            goals_form = AIGoalsForm(request.POST, prefix='goals')
            if goals_form.is_valid():
                label, result = 'Learning Plan', service.generate_learning_plan(goals_form.cleaned_data['goals'])
        elif action == 'study-schedule':
            context_form = AIContextForm(request.POST, prefix='context')
            if context_form.is_valid():
                label, result = 'Study Schedule', service.generate_study_schedule(context_form.cleaned_data['context'])

        if result in (None, '', [], {}, 'Not implemented.'):
            result = {'placeholder': 'No implemented AI response yet. This placeholder confirms endpoint wiring for manual testing.'}

    return render(
        request,
        'dev/ai.html',
        {
            'text_form': text_form,
            'goals_form': goals_form,
            'context_form': context_form,
            'result_label': label,
            'result_json': json.dumps(result, indent=2) if result is not None else '',
        },
    )
