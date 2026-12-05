from rest_framework import serializers


class AIPromptSerializer(serializers.Serializer):
    prompt = serializers.CharField(  required=True,  allow_blank=False, max_length=5000)