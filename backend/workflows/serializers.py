from rest_framework import serializers
from workflows.models import Workflow


class WorkflowSerializer(serializers.ModelSerializer):

    class Meta:
        model = Workflow
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']
    def validate(self, attrs):
        start_date = attrs.get('start_date')
        due_date = attrs.get('due_date')
        if start_date and due_date and due_date < start_date:
            raise serializers.ValidationError({
                'due_date': 'Due date cannot be earlier than start date.'
            })

        return attrs