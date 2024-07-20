from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import MySet


User = get_user_model()

class MySetAdmin(admin.ModelAdmin):
    list_display = ('name', 'author', 'pub_datetime')
    search_fields = ('name', 'author')

admin.site.register(MySet, MySetAdmin)

