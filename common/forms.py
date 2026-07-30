from __future__ import annotations

import json

from django import forms
from django.contrib.auth import get_user_model

from courses.models import Course
from flashcards.models import Flashcard, FlashcardDifficulty
from notes.models import Note
from planner.models import PlannerTask, PlannerTaskPriority, PlannerTaskStatus
from progress.models import Progress
from quizzes.models import Quiz
from subjects.models import Subject

User = get_user_model()


class UserBoundFormMixin:
    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)
    password = forms.CharField(widget=forms.PasswordInput)


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)


class RefreshTokenForm(forms.Form):
    refresh = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}))


class LogoutForm(forms.Form):
    refresh = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}))


class ChangePasswordForm(forms.Form):
    old_password = forms.CharField(widget=forms.PasswordInput)
    new_password = forms.CharField(widget=forms.PasswordInput)


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'profile_picture']


class SubjectForm(UserBoundFormMixin, forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'color', 'icon']


class SubjectBoundForm(UserBoundFormMixin, forms.ModelForm):
    subject = forms.ModelChoiceField(queryset=Subject.objects.none())

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, user=user, **kwargs)
        if self.user:
            self.fields['subject'].queryset = Subject.objects.filter(owner=self.user).order_by('name')


class CourseForm(SubjectBoundForm):
    class Meta:
        model = Course
        fields = ['subject', 'title', 'description']


class NoteForm(SubjectBoundForm):
    clear_uploaded_file = forms.BooleanField(required=False)

    class Meta:
        model = Note
        fields = ['subject', 'title', 'content', 'uploaded_file']


class FlashcardForm(SubjectBoundForm):
    difficulty = forms.ChoiceField(choices=FlashcardDifficulty.choices)

    class Meta:
        model = Flashcard
        fields = ['subject', 'question', 'answer', 'difficulty']


class QuizForm(SubjectBoundForm):
    questions_json = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 8}),
        required=False,
        help_text='JSON list: [{"question":"...","multiple_choices":["A","B"],"correct_answer":"A","explanation":"..."}]',
    )

    class Meta:
        model = Quiz
        fields = ['subject', 'title']

    def clean_questions_json(self):
        raw = self.cleaned_data.get('questions_json') or '[]'
        try:
            value = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise forms.ValidationError('Invalid JSON format.') from exc
        if not isinstance(value, list):
            raise forms.ValidationError('Questions must be a JSON list.')
        for idx, question in enumerate(value, start=1):
            if not isinstance(question, dict):
                raise forms.ValidationError(f'Question {idx} must be an object.')
            if not question.get('question'):
                raise forms.ValidationError(f'Question {idx} is missing "question".')
            if 'multiple_choices' in question and not isinstance(question['multiple_choices'], list):
                raise forms.ValidationError(f'Question {idx} "multiple_choices" must be a list.')
            if not question.get('correct_answer'):
                raise forms.ValidationError(f'Question {idx} is missing "correct_answer".')
        return value


class PlannerTaskForm(UserBoundFormMixin, forms.ModelForm):
    priority = forms.ChoiceField(choices=PlannerTaskPriority.choices)
    status = forms.ChoiceField(choices=PlannerTaskStatus.choices)

    class Meta:
        model = PlannerTask
        fields = ['title', 'description', 'due_date', 'priority', 'status']
        widgets = {'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'})}


class ProgressForm(SubjectBoundForm):
    class Meta:
        model = Progress
        fields = ['subject', 'completed_percentage', 'xp', 'level']


class AITextForm(forms.Form):
    text = forms.CharField(widget=forms.Textarea(attrs={'rows': 5}))


class AIGoalsForm(forms.Form):
    goals = forms.CharField(widget=forms.Textarea(attrs={'rows': 5}))


class AIContextForm(forms.Form):
    context = forms.CharField(widget=forms.Textarea(attrs={'rows': 5}))
