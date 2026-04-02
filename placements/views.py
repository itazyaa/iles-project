from rest_framework import viewsets, permissions
from .models import InternshipPlacement
from .serializers import InternshipPlacementSerializer

class InternshipPlacementViewSet(viewsets.ModelViewSet):
    queryset = InternshipPlacement.objects.all()
    serializer_class = InternshipPlacementSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'student':
            return InternshipPlacement.objects.filter(student=user)
        elif user.role == 'workplace_supervisor':
            return InternshipPlacement.objects.filter(workplace_supervisor=user)
        elif user.role == 'academic_supervisor':
            return InternshipPlacement.objects.filter(academic_supervisor=user)
        return InternshipPlacement.objects.all()
