from django.shortcuts import render
from rest_framework.generics import *
from rest_framework.permissions import IsAuthenticated
from approvals.models import ApprovalRequest
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
from approvals.serializers import ApprovalRequestSerializer
from audit_logs.utils import create_audit_log
# Create your views here.


class ApprovalRequestListCreateView(ListCreateAPIView):
    queryset = ApprovalRequest.objects.none()
    serializer_class = ApprovalRequestSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return ApprovalRequest.objects.all()
        if user.role == 'MANAGER':
            return ApprovalRequest.objects.filter(
                approver=user
            )
        return ApprovalRequest.objects.filter(
            requested_by=user
        )
    def perform_create(self, serializer):
        approval = serializer.save(requested_by=self.request.user)
        create_audit_log(
            user=self.request.user,
            action='CREATE',
            module='APPROVALS',
            description=f"Created approval request: {approval.title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
    )
    

class ApprovalRequestDetailView(RetrieveAPIView):
    serializer_class = ApprovalRequestSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return ApprovalRequest.objects.all()
        if user.role == 'MANAGER':
            return ApprovalRequest.objects.filter(
                approver=user  )
        return ApprovalRequest.objects.filter(
            requested_by=user )


class ApprovalReviewView(APIView):
    permission_classes = [IsAuthenticated]
    def patch(self, request, pk):
        approval = get_object_or_404(ApprovalRequest, pk=pk)
        if request.user.role != 'MANAGER':
            return Response(
                {"error": "Only managers can review requests."},
                status=status.HTTP_403_FORBIDDEN
            )
        if approval.approver_id != request.user.id:
            return Response(
                {"error": "You are not the assigned approver."},
                status=status.HTTP_403_FORBIDDEN
            )
        if approval.requested_by_id == request.user.id:
            return Response(
                {"error": "You cannot approve your own request."},
                status=status.HTTP_403_FORBIDDEN
            )
        if approval.status != 'PENDING':
            return Response(
                {"error": "This request has already been reviewed."},
                status=status.HTTP_400_BAD_REQUEST
            )
        new_status = request.data.get('status')
        if new_status not in ['APPROVED', 'REJECTED']:
            return Response(
                {"error": "Status must be APPROVED or REJECTED."},
                status=status.HTTP_400_BAD_REQUEST
            )
        approval.status = new_status
        approval.review_comment = request.data.get('review_comment', '')
        approval.reviewed_at = timezone.now()
        approval.save()
        audit_action = 'APPROVE' if new_status == 'APPROVED' else 'REJECT'
        create_audit_log(
            user=request.user,
            action=audit_action,
            module='APPROVALS',
            description=f"{new_status.title()} approval request: {approval.title}",
            ip_address=request.META.get('REMOTE_ADDR')
        )
        serializer = ApprovalRequestSerializer(approval)
        return Response(serializer.data, status=status.HTTP_200_OK)