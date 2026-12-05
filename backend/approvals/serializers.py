from rest_framework import serializers
from approvals.models import ApprovalRequest


class ApprovalRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApprovalRequest
        fields = '__all__'
        read_only_fields = [  'id', 'requested_by',  'reviewed_at', 'created_at', 'updated_at', 'status','review_comment' ]
    def validate(self, attrs):
        start_date = attrs.get('start_date')
        end_date = attrs.get('end_date')
        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError({
                'end_date': 'End date cannot be earlier than start date.'
            })
        return attrs
    def validate_approver(self, value):
        if value and value.role != 'MANAGER':
            raise serializers.ValidationError(
                "The assigned approver must have the MANAGER role." )
        return value