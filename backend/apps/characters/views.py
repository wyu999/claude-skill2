from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Character
from .serializers import CharacterListSerializer, CharacterDetailSerializer


class CharacterViewSet(viewsets.ModelViewSet):
    """
    CRUD ViewSet for Character model.
    - List/Create: /api/v1/characters/
    - Retrieve/Update/Destroy: /api/v1/characters/<id>/
    - Public gallery: /api/v1/characters/gallery/
    """
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Character.objects.filter(
            owner=self.request.user,
            is_deleted=False,
        )

    def get_serializer_class(self):
        if self.action == 'list':
            return CharacterListSerializer
        return CharacterDetailSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_destroy(self, instance):
        # Soft delete
        instance.is_deleted = True
        instance.save()

    @action(detail=False, methods=['get'], permission_classes=[AllowAny])
    def gallery(self, request):
        """GET /api/v1/characters/gallery/ - Public characters"""
        queryset = Character.objects.filter(visibility='public', is_deleted=False)
        serializer = CharacterListSerializer(queryset, many=True)
        return Response({
            'code': 200,
            'message': 'success',
            'data': serializer.data,
        })
