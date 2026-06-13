from rest_framework import serializers

from .models import Issue, Reporter


class ReporterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reporter
        fields = ['id', 'name', 'email', 'team']


class IssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Issue
        fields = ['id', 'title', 'description', 'status', 'priority', 'reporter', 'created_at']
        extra_kwargs = {
            'title': {
                'error_messages': {
                    'required': 'Title cannot be empty'
                }
            },
            'description': {
                'error_messages': {
                    'required': 'Description cannot be empty'
                }
            }
        }
    
    def validate_title(self, value):
        """Validate that title is not empty."""
        if not value or not value.strip():
            raise serializers.ValidationError("Title cannot be empty")
        return value
    
    def validate_description(self, value):
        """Validate that description is not empty."""
        if not value or not value.strip():
            raise serializers.ValidationError("Description cannot be empty")
        return value