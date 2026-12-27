from django import forms
from django.contrib import admin
from unfold.admin import ModelAdmin

from .couriers import courier_choices
from .models import ShippingMethod


class ShippingMethodForm(forms.ModelForm):
    courier = forms.ChoiceField(choices=courier_choices)

    class Meta:
        model = ShippingMethod
        fields = "__all__"


@admin.register(ShippingMethod)
class ShippingMethodAdmin(ModelAdmin):
    form = ShippingMethodForm
    list_display = ("name", "price", "free_over", "requires_address", "courier", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    list_filter = ("is_active", "courier")

    def get_readonly_fields(self, request, obj=None):
        # Same rule as the API (StaffShippingMethodSerializer.validate): shown, not editable.
        fields = super().get_readonly_fields(request, obj)
        if obj is not None and obj.has_orders():
            return (*fields, "requires_address")
        return fields

    def has_delete_permission(self, request, obj=None):
        return False  # deactivate instead; orders point here