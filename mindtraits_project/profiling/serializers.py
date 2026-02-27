from rest_framework import serializers
from .models import Question, UserResponse, PersonalityResult


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = "__all__"


class ResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserResponse
        fields = "__all__"


class ResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonalityResult
        fields = "__all__"