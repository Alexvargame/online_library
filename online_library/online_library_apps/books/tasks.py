from celery import shared_task
from django.utils import timezone
import random
import time
import datetime

from online_library.online_library_apps.users.models import BaseUser

@shared_task
def send_notification(user_id, message):

    user = BaseUser.objects.get(id=user_id)
    print("SEND", user, message)

    return {"status": "success"}

