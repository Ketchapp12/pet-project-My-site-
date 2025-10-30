# main/serializers.py
from rest_framework import serializers
from .models import Track, News, Post

class TrackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Track
        fields = '__all__'


class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = '__all__'

    def validated_title(self, value):
        if len(value)<5:
            return serializers.ValidationError("Заголовок должен быть длиннее 5 символов")
        return value
    def validata(self, data):
        if 'Django' not in data['title'] and 'DRF' not in  data['title']:
            return serializers.ValidationError("Заголовок должен содержать слово 'Django' или 'DRF'")
        return data

class PostSerializator(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author']
        read_only_fields = ['author']
