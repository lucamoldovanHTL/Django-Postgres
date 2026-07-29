from django.contrib import admin

from quizzes.models import Question, Quiz


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'subject')
    inlines = [QuestionInline]
