from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from services.scanner import run_scan
@api_view(['POST'])
def scan_view(request):
    run_scan()
    return Response({"message":"Successfylly scanned the content"})
