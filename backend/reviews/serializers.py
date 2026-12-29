from rest_framework import serializers

from .models import Review


class PublicReviewSerializer(serializers.ModelSerializer):
    """A review as everyone sees it: "Jovana P.", never the full name or the email."""
    author = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = ["id", "author", "rating", "text", "submitted_at"]
        read_only_fields = fields

    def get_author(self, review) -> str:
        first, last = review.user.first_name.strip(), review.user.last_name.strip()
        return f"{first} {last[0]}.".strip() if last else first or "Kupac"


class ReviewInputSerializer(serializers.Serializer):
    rating = serializers.IntegerField(min_value=1, max_value=5)
    text = serializers.CharField(min_length=10, max_length=2000)


class OwnReviewSerializer(serializers.ModelSerializer):
    """The customer's own review, with whether it's published yet."""
    class Meta:
        model = Review
        fields = ["rating", "text", "status", "submitted_at"]
        read_only_fields = fields


class MyReviewSerializer(serializers.Serializer):
    can_review = serializers.BooleanField(help_text="They received this product, or already reviewed it.")
    review = OwnReviewSerializer(allow_null=True)
