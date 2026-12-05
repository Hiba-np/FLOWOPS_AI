from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from ai_assistant.serializers import AIPromptSerializer
from ai_assistant.gemini_service import generate_ai_response
from ai_assistant.operations_context import get_operations_context
from ai_assistant.task_analysis import get_task_analysis_context
from ai_assistant.workflow_analysis import get_workflow_analysis_context


class AIAssistantView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = AIPromptSerializer(data=request.data)
        if serializer.is_valid():
            prompt = serializer.validated_data['prompt']
            try:
                # Get information from FLOWOPS database
                database_context = get_operations_context()
                # Combine database information with user question
                combined_prompt = f"""
                You are FLOWOPS AI, an intelligent operations assistant.
                Answer the user's question using the following
                operational information from the FLOWOPS database.
                If the information is not available, say so.
                Do not invent statistics.
                DATABASE INFORMATION:
                {database_context}
                USER QUESTION:
                {prompt}
                """
                # Send combined information to Gemini
                ai_response = generate_ai_response(combined_prompt)
                return Response(
                    {
                        'response': ai_response
                    },
                    status=status.HTTP_200_OK
                )
            except Exception:
                return Response(
                    {
                        'error': 'Unable to generate AI response. Please try again later.'
                    },
                    status=status.HTTP_503_SERVICE_UNAVAILABLE
                )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST )


class TaskAnalysisView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            # Collect tasks based on user role
            task_context = get_task_analysis_context(request.user)
            prompt = f"""
            You are FLOWOPS AI, an intelligent task management assistant.
            Analyse the following task information.
            Identify:
            1. Urgent tasks.
            2. Overdue tasks.
            3. Pending tasks.
            4. Potential risks.
            5. Recommendations to improve task completion.
            Provide clear and practical recommendations.
            TASK INFORMATION:
            {task_context}
            """
            ai_response = generate_ai_response(prompt)
            return Response(
                {'analysis': ai_response},
                status=status.HTTP_200_OK
            )
        except Exception:
            return Response(
                {'error': 'Unable to analyse tasks. Please try again later.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )


class WorkflowAnalysisView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            workflow_context = get_workflow_analysis_context(request.user)

            prompt = f"""
            You are FLOWOPS AI, an intelligent workflow risk analysis assistant.

            Analyse the following workflow information.

            Identify:
            1. High-risk workflows.
            2. Urgent tasks.
            3. Overdue tasks.
            4. Missed workflow deadlines.
            5. Potential operational risks.
            6. Recommendations to reduce workflow risks.

            Give each workflow a risk level:
            LOW, MEDIUM, or HIGH.

            Explain the reasons for each risk level.
            Provide clear and practical recommendations.

            WORKFLOW INFORMATION:
            {workflow_context}
            """

            ai_response = generate_ai_response(prompt)

            return Response(
                {'analysis': ai_response},
                status=status.HTTP_200_OK
            )

        except Exception:
            return Response(
                {'error': 'Unable to analyse workflows. Please try again later.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        