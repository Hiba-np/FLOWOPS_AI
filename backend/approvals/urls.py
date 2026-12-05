from django.urls import path

from approvals.views import   ApprovalRequestListCreateView, ApprovalRequestDetailView, ApprovalReviewView


urlpatterns = [
    path( '', ApprovalRequestListCreateView.as_view(), name='approval_list_create'),
    path( '<int:pk>/', ApprovalRequestDetailView.as_view(), name='approval_detail' ),
    path( '<int:pk>/review/', ApprovalReviewView.as_view(), name='approval_review'),
]