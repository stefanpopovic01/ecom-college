from django.urls import path

from .views import MyReviewView, ProductReviewListView

urlpatterns = [
    path("products/<slug:slug>/reviews/", ProductReviewListView.as_view(), name="product_reviews"),
    path("reviews/mine/<uuid:product_id>/", MyReviewView.as_view(), name="my_review"),
]
