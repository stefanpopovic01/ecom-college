from rest_framework.routers import SimpleRouter

from .staff_views import StaffReviewViewSet

router = SimpleRouter()
router.register("reviews", StaffReviewViewSet, basename="staff-review")

urlpatterns = router.urls
