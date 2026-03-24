from django.db import models
from keywords.models import Keywords
from content.models import ContentItem
class Flag(models.Model):
    STATUS_CHOICES=[('pending','Pending'),('relevant','Relevant'),('irrelevant','Irrelevant')]
    
    keyword=models.ForeignKey(Keywords,on_delete=models.CASCADE)
    content_item=models.ForeignKey(ContentItem,on_delete=models.CASCADE)
    score=models.IntegerField()
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default='pending')
    
    last_reviewed_at=models.DateTimeField(null=True,blank=True)
    
    
    