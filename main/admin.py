from django.contrib import admin
from .models import Game, Play_list, Track


class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'platform')  # Что отображать в списке
    list_filter = ('platform',)  # Фильтр справа
    search_fields = ('title',)   # Поиск сверху
    ordering = ('title',)        # Сортировка по названию


class Play_listAdmin(admin.ModelAdmin):
    list_display = ('name', 'platform', 'duration', 'artist', 'added_at')
    search_fields = ('name', 'artist')
    list_filter = ('platform',)

class TrackAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "owner")  # показывай владельца
    list_filter = ("owner",)                     # фильтрация по владельцу

admin.site.register(Track, TrackAdmin)
admin.site.register(Game, GameAdmin)
admin.site.register(Play_list, Play_listAdmin)

