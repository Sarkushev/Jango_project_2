from django.contrib import admin
from .models import Word

@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ('chinese', 'pinyin', 'translation', 'known')
    list_filter = ('known',)
    search_fields = ('chinese', 'pinyin', 'translation')