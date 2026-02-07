from rest_framework import serializers

class SandboxSerializer(serializers.Serializer):
    code = serializers.CharField()
