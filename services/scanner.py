from content.models import ContentItem
from flags.models import Flag
from keywords.models import Keywords
from services.matcher import calc_score
from services.supression import create_flag
import json
from django.utils import timezone
from datetime import datetime
def load_mock_data():
    with open('data/mock_data.json') as f:
        data=json.load(f)
    
    return data
def run_scan():
    contents=load_mock_data()
    keywords=Keywords.objects.all()
    
    for data in contents:
        last_updated = datetime.strptime(data["last_updated"], "%Y-%m-%dT%H:%M:%SZ")
        last_updated = timezone.make_aware(last_updated)
        content,_=ContentItem.objects.update_or_create(
            title=data["title"],
            defaults={
                "body":data["body"],
                "source":data["source"],
                "last_updated":last_updated
            }
        )
        for keyword in keywords:
            score = calc_score(keyword.name, content)

            if score == 0:
                continue

            existing_flag = Flag.objects.filter(
                keyword=keyword,
                content_item=content
            ).first()

            if create_flag(existing_flag, content):
                Flag.objects.update_or_create(
                    keyword=keyword,
                    content_item=content,
                    defaults={
                        "score": score,
                        "status": "pending"
                    }
            )