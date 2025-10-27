from .models import Film


def recently_added_films():
    recently_added = Film.objects.all().order_by('-created_at')[0:10]

    return {"recently_added_films": recently_added}

def trending_films():
    trending = Film.objects.all().order_by('-views')[0:10]

    return {"trending_films": trending}