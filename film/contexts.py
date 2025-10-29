from .models import Film


def recently_added_films(request):
    recently_added = Film.objects.only('title', 'thumb', 'created_at').order_by('-created_at')[0:8]

    return {"recently_added_films": recently_added}

def trending_films(request):
    trending = Film.objects.only('title', 'thumb', 'views').order_by('-views')[0:8]

    return {"trending_films": trending}

def featured_film(request):
    featured = Film.objects.only('title', 'thumb', 'created_at').order_by("-created_at").first()

    return {"featured_film": featured}