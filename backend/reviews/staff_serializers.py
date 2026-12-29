from rest_framework import serializers

from .models import Review


class StaffReviewSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    customer_name = serializers.SerializerMethodField()
    customer_email = serializers.EmailField(source="user.email", read_only=True)
    moderated_by = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = ["id", "product", "product_name", "customer_name", "customer_email", "rating", "text", "status",
                  "submitted_at", "moderated_by", "moderated_at"]
        read_only_fields = fields

    def get_customer_name(self, review) -> str:
        return review.user.get_full_name()

    def get_moderated_by(self, review) -> str | None:
        return review.moderated_by.get_full_name() if review.moderated_by else None


class ModerateSerializer(serializers.Serializer):
    submitted_at = serializers.DateTimeField(
        help_text="As it came with the review: proves staff read the current text, not one changed since.")


class ReviewSummarySerializer(serializers.Serializer):
    pending = serializers.IntegerField()
    approved = serializers.IntegerField()
    rejected = serializers.IntegerField()
