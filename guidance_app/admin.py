from django.contrib import admin
from .models import UserProfile, College, Course, TimelineEvent

admin.site.register(UserProfile)
admin.site.register(College)
admin.site.register(Course)
admin.site.register(TimelineEvent)