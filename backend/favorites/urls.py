from django.urls import path

from .views import FavoriteIdsView, FavoriteListView, FavoriteView

urlpatterns = [
    path("favorites/", FavoriteListView.as_view(), name="favorite_list"),
    path("favorites/ids/", FavoriteIdsView.as_view(), name="favorite_ids"),
    path("favorites/<uuid:product_id>/", FavoriteView.as_view(), name="favorite"),
]
