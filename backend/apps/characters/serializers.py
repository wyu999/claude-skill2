from rest_framework import serializers
from .models import Character


class CharacterListSerializer(serializers.ModelSerializer):
    """Minimal serializer for character list views."""
    owner_name = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Character
        fields = ['id', 'name', 'avatar', 'personality', 'description', 'visibility', 'owner_name', 'created_at']


class CharacterDetailSerializer(serializers.ModelSerializer):
    """Full serializer for character detail/create/update."""
    owner_name = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Character
        fields = [
            'id', 'name', 'avatar', 'description', 'personality',
            'system_prompt', 'visibility', 'voice_id',
            'owner_name', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'owner_name', 'created_at', 'updated_at']

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError('角色名称至少2个字符')
        return value.strip()

    def validate_system_prompt(self, value):
        if len(value) > 5000:
            raise serializers.ValidationError('系统提示词不能超过5000字符')
        return value
