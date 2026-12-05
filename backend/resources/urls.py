from django.urls import path

from resources.views import  ResourceListCreateView,ResourceDetailView, ResourceAllocationListCreateView,  ResourceReturnView


urlpatterns = [

    path(  '',  ResourceListCreateView.as_view(), name='resource_list_create' ),

    path( '<int:pk>/', ResourceDetailView.as_view(), name='resource_detail' ),

    path( 'allocations/', ResourceAllocationListCreateView.as_view(), name='resource_allocation_list_create'),

    path( 'allocations/<int:pk>/return/', ResourceReturnView.as_view(),name='resource_return' ),

]