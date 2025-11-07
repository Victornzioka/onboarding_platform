from rest_framework import serializers
from .models import (
    LoanApplication, SavingsAccount, BusinessRegistration, Document
)
from django.contrib.contenttypes.models import ContentType

# --- Form Serializers ---
class LoanApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanApplication
        fields = "__all__"
        read_only_fields = ["id", "user", "created_at"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class SavingsAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavingsAccount
        fields = "__all__"
        read_only_fields = ["id", "user", "created_at"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class BusinessRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessRegistration
        fields = "__all__"
        read_only_fields = ["id", "user", "created_at"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


# --- Document Serializer ---
class DocumentSerializer(serializers.ModelSerializer):
    content_type = serializers.CharField()

    class Meta:
        model = Document
        fields = ['id', 'file', 'content_type', 'object_id', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']

    def create(self, validated_data):
        # Convert "forms.loanapplication" to actual ContentType
        content_type_str = validated_data.pop('content_type')
        try:
            app_label, model = content_type_str.split('.')
        except ValueError:
            raise serializers.ValidationError({"content_type": "Format should be 'app_label.model_name'"})
        
        content_type = ContentType.objects.get(app_label=app_label, model=model)
        validated_data['content_type'] = content_type

        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
