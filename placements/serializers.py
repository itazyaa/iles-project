from rest_framework import serializers
from .models import InternshipPlacement

class InternshipPlacementSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.username', read_only=True)
    
    class Meta:
        model = InternshipPlacement
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'status')