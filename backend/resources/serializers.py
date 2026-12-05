from rest_framework import serializers
from resources.models import Resource, ResourceAllocation


class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = '__all__'
        read_only_fields = [ 'id','created_at', 'updated_at','available_quantity' ]
    def create(self, validated_data):
        validated_data['available_quantity'] = validated_data.get('quantity', 1)
        return super().create(validated_data)


class ResourceAllocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResourceAllocation
        fields = '__all__'
        read_only_fields = [ 'id', 'allocated_at', 'returned_at', ]
    def validate(self, attrs):
        resource = attrs.get('resource')
        quantity = attrs.get('quantity')
        if resource and quantity:
            if quantity > resource.available_quantity:
                raise serializers.ValidationError({
                    'quantity': 'Not enough resources available.'
                })
        return attrs