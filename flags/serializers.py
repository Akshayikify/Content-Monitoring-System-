from rest_framework import serializers
from .models import Flag
from django.utils import timezone

class FlagSerializer(serializers.ModelSerializer):
    keyword=serializers.CharField(source='keyword.name',read_only=True)
    title=serializers.CharField(source='content_item.title',read_only=True)
    source=serializers.CharField(source='content_item.source',read_only=True)
    
    class Meta:
        model=Flag
        fields=['id','keyword','title','source','score','status']
        read_only_fields = ['keyword', 'title', 'source', 'score']
    def update(self,instance,validated_data):
        instance.status=validated_data.get('status',instance.status)
        instance.last_reviewed_at=timezone.now()
        instance.save()
        return instance