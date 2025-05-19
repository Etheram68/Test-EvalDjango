from django.shortcuts import render
import requests


def user_profile(request):
    response = requests.get("https://randomuser.me/api/")

    try:
        if response.status_code == 200:
            data = response.json()
            user = data["results"][0]
        else:
            user = {}

        return user
    except Exception:
        return None


def index(request):

    user = user_profile(request)
    return render(request, "index.html", {"user": user})
