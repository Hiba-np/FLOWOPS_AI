from django.urls import path
from ai_assistant.views import AIAssistantView,TaskAnalysisView,WorkflowAnalysisView

urlpatterns = [
    path('chat/', AIAssistantView.as_view(), name='ai_chat'),
     path(  'task-analysis/', TaskAnalysisView.as_view(), name='task_analysis' ),
     path('workflow-analysis/', WorkflowAnalysisView.as_view(), name='workflow_analysis'),
    

    


    
]