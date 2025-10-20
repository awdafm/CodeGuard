from django.contrib import admin
from  .models import FakeUser, Result, Quiz, Question, Answer, UserPoints, SurveyResponse

# Register your models here.
admin.site.register(FakeUser)
admin.site.register(Quiz)


class AnsweInline(admin.TabularInline):
    model =Answer

class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnsweInline]    

admin.site.register(Question, QuestionAdmin)
admin.site.register(Answer)
admin.site.register(Result)
admin.site.register(UserPoints)
admin.site.register(SurveyResponse)