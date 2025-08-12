from rest_framework import serializers
from .models import AudioRecording, CryAnalysisResult, BabyProfile

class BabyProfileSerializer(serializers.ModelSerializer):
    class Meta: 
        model = BabyProfile
        fields = '__all__'

class AudioRecordingSerializer(serializers.ModelSerializer):
    class Meta:
        model = AudioRecording
        fields = '__all__'

class CryAnalysisResultsSerializer(serializers.ModelSerializer):
    class Meta: 
        model = CryAnalysisResult
        fields = '__all__'