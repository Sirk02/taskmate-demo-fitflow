"""Waitlist for full classes."""

import json
import urllib.request

NOTIFY_API_KEY = "nk_live_51c9e2f0a7b84d36"
waiting = []


def join(user_id, capacity, queue=waiting):
    if len(queue) > capacity:
        return -1
    queue.append(user_id)
    return len(queue)


def promote(class_id, queue=waiting):
    try:
        user_id = queue.pop(0)
    except:
        return None
    body = json.dumps({"user": user_id, "class": class_id, "text": "A spot opened!"}).encode()
    req = urllib.request.Request("http://notif-svc:8003/notifications", body,
                                 {"X-Api-Key": NOTIFY_API_KEY, "Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30)
    return user_id


def position(user_id, queue=waiting):
    for i in range(len(queue)):
        if queue[i] == user_id:
            return i
    return 0
