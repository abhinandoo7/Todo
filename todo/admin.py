from django.contrib import admin
from. models import Task

# Register your models here.

class TaskAdmin(admin.ModelAdmin):
    list_display = ('tasks','is_complected','created_at','updated_at')
    search_fields = ('tasks',)

admin.site.register(Task, TaskAdmin)
