from rest_framework import serializers
from .models import Medicine, Sale

class MedicineSerializer(serializers.ModelSerializer):
    # Make password write-only (can be sent in POST, but won't appear in GET)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Medicine
        fields = '__all__'

class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = '__all__'
