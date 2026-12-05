from django.shortcuts import render
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from resources.serializers import ResourceSerializer, ResourceAllocationSerializer
from resources.models import Resource, ResourceAllocation
from resources.permissions import IsAdminOrReadOnly, IsAdminRole
from audit_logs.utils import create_audit_log
# Create your views here.



class ResourceListCreateView(generics.ListCreateAPIView):
    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAdminOrReadOnly]
    def perform_create(self, serializer):
        resource = serializer.save()
        create_audit_log(
            user=self.request.user,
            action='CREATE',
            module='RESOURCES',
            description=f"Created resource: {resource.name}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )


class ResourceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAdminOrReadOnly]
    def perform_update(self, serializer):
        resource = serializer.save()
        create_audit_log(
            user=self.request.user,
            action='UPDATE',
            module='RESOURCES',
            description=f"Updated resource: {resource.name}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )

    def perform_destroy(self, instance):
        create_audit_log(
            user=self.request.user,
            action='DELETE',
            module='RESOURCES',
            description=f"Deleted resource: {instance.name}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )
        instance.delete()


class ResourceAllocationListCreateView(generics.ListCreateAPIView):
    queryset = ResourceAllocation.objects.all()
    serializer_class = ResourceAllocationSerializer
    permission_classes = [IsAdminRole]
    def perform_create(self, serializer):
        with transaction.atomic():
            resource = Resource.objects.select_for_update().get(
                pk=serializer.validated_data['resource'].pk
            )
            quantity = serializer.validated_data['quantity']
            if quantity > resource.available_quantity:
                raise ValidationError({
                'quantity': 'Not enough resources available.'
                })
            allocation = serializer.save()
            resource.available_quantity -= quantity
            resource.save(update_fields=['available_quantity'])
            create_audit_log(
               user=self.request.user,
               action='CREATE',
               module='RESOURCES',
               description=f"Allocated {quantity} units of {resource.name}.",
               ip_address=self.request.META.get('REMOTE_ADDR')
            )

class ResourceReturnView(APIView):
    permission_classes = [IsAdminRole]
    def patch(self, request, pk):
        with transaction.atomic():
            allocation = get_object_or_404(
                ResourceAllocation.objects.select_for_update(),
                pk=pk
            )
            if allocation.status == 'RETURNED':
                return Response(
                    {'error': 'This resource has already been returned.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            resource = Resource.objects.select_for_update().get(
                pk=allocation.resource_id
            )
            resource.available_quantity += allocation.quantity
            resource.save(update_fields=['available_quantity'])
            allocation.status = 'RETURNED'
            allocation.returned_at = timezone.now()
            allocation.save(
                update_fields=['status', 'returned_at']
            )
            create_audit_log(
                user=request.user,
                action='UPDATE',
                module='RESOURCES',
                description=f"Returned {allocation.quantity} units of {resource.name}.",
                ip_address=request.META.get('REMOTE_ADDR')
            )
        serializer = ResourceAllocationSerializer(allocation)
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )