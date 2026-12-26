from django.conf import settings
from django.contrib.auth.models import Group

from rest_framework import serializers
from phonenumber_field.serializerfields import PhoneNumberField

from .models import User



class StaffMeSerializer(serializers.ModelSerializer):
    groups = serializers.SlugRelatedField(many=True, read_only=True, slug_field="name")
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "is_superuser", "groups", "permissions"]
        read_only_fields = fields

    def get_permissions(self, obj) -> list[str]:
        return sorted(obj.get_all_permissions())



class StaffUserListSerializer(serializers.ModelSerializer):
    groups = serializers.SlugRelatedField(many=True, read_only=True, slug_field="name")
    has_password = serializers.SerializerMethodField()
    # From the view's Exists() annotation: one subquery for the whole page, not a query per row.
    has_google = serializers.BooleanField(read_only=True)

    class Meta:
        model = User
        # is_superuser: a superuser has every permission without any group, so the panel says
        # "Sve dozvole" instead of "no role". Only superusers see superusers (get_queryset).
        fields = ["id", "email", "first_name", "last_name", "phone",
                  "is_staff", "is_superuser", "is_active", "groups", "email_verified_at",
                  "has_password", "has_google", "last_login", "created_at"]
        read_only_fields = fields

    def get_has_password(self, obj) -> bool:
        return obj.has_usable_password()  # reads the password field; no query



class StaffUserDetailSerializer(serializers.ModelSerializer):
    phone = PhoneNumberField(required=False, allow_blank=True)
    groups = serializers.SlugRelatedField(many=True, read_only=True, slug_field="name")
    has_password = serializers.SerializerMethodField()
    has_google = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "phone",
                  "is_staff", "is_superuser", "is_active", "groups", "email_verified_at",
                  "has_password", "has_google", "last_login", "created_at", "updated_at"]
        read_only_fields = ["id", "email", "is_staff", "is_superuser", "is_active", "groups",
                            "email_verified_at", "last_login", "created_at", "updated_at"]

    def get_has_password(self, obj) -> bool:
        return obj.has_usable_password()

    def get_has_google(self, obj) -> bool:
        return obj.oauth_accounts.exists()



def validate_assignable_groups(names):
    allowed = set(settings.ASSIGNABLE_STAFF_GROUPS)
    invalid = set(names) - allowed
    if invalid:
        raise serializers.ValidationError(f"Groups not assignable: {', '.join(sorted(invalid))}")
    groups = list(Group.objects.filter(name__in=names))
    if len(groups) != len(set(names)):
        raise serializers.ValidationError("One or more groups do not exist.")
    return groups



class InviteStaffSerializer(serializers.Serializer):
    email = serializers.EmailField()
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    groups = serializers.ListField(child=serializers.CharField(), allow_empty=False)

    def validate_email(self, value):
        value = value.lower()
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_groups(self, value):
        return validate_assignable_groups(value)



class SetGroupsSerializer(serializers.Serializer):
    groups = serializers.ListField(child=serializers.CharField(), allow_empty=False)

    def validate_groups(self, value):
        return validate_assignable_groups(value)