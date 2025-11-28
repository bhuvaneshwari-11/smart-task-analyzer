from rest_framework import serializers

class TaskSerializer(serializers.Serializer):
    title = serializers.CharField()
    due_date = serializers.DateField()
    estimated_hours = serializers.IntegerField(default=1)
    importance = serializers.IntegerField(default=1)
    dependencies = serializers.ListField(child=serializers.CharField(), default=list, allow_empty=True)
