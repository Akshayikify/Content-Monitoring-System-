from django.shortcuts import render
from rest_framework import generics
from .serializers import FlagSerializer
from .models import Flag
class FlagListView(generics.ListAPIView):
    serializer_class=FlagSerializer
    
    def get_queryset(self):
        queryset=Flag.objects.order_by('id')
        status=self.request.query_params.get('status')
        keyword=self.request.query_params.get('keyword')
        if status:
            queryset=queryset.filter(status=status)
        if keyword:
            queryset=queryset.filter(keyword__name__icontains=keyword)
        return queryset

class FlagUpdateView(generics.UpdateAPIView):
    queryset=Flag.objects.all()
    serializer_class=FlagSerializer