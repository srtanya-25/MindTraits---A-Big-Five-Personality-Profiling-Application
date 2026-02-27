# Register your models here.
# as it creates admin user(superuser), which is accessible in admin panel that is a read-made backend dashboard provided by django

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Question, UserResponse, PersonalityResult

# to show these tables in the admin panel
@admin.register(Question)
class QuestionAdmin(ImportExportModelAdmin):
    list_display = ('id', 'text', 'trait')
    search_fields = ('text',)


@admin.register(UserResponse)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ('user', 'question', 'score')
    list_filter = ('user', 'question__trait')
    search_fields = ('user__username',)

#creating superuser bcz admin panel requires login: python manage.py createsuperuser
'''a session is temporary storage for a specific user, 
order remains same in session, if we dont save order in every session- 
then questions will resuffle every page reload'''


@admin.register(PersonalityResult)
class PersonalityResultAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'openness',
        'conscientiousness',
        'extraversion',
        'agreeableness',
        'neuroticism',
        'created'
    )

    list_filter = ('created',)
    search_fields = ('user__username',)