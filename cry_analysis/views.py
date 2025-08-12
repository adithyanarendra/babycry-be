from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from .models import AudioRecording, CryAnalysisResult, BabyProfile
from .serializers import (
    AudioRecordingSerializer,
    CryAnalysisResultsSerializer,
    BabyProfileSerializer,
)
from .ml.analyze import analyze_cry
import os


class UploadRecordingView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, format=None):
        baby_id = request.data.get("baby_id")
        baby, _ = BabyProfile.objects.get_or_create(
            pk=baby_id or None,
            defaults={"nickname": request.data.get("nickname", "Unnamed")},
        )
        serializer = AudioRecordingSerializer(
            data={"baby": baby.id, "audio_file": request.data["audio_file"]}
        )
        if serializer.is_valid():
            recording = serializer.save()
            # Trigger analysis immediately
            audio_path = recording.audio_file.path
            label, confidence, explanation = analyze_cry(audio_path)
            result = CryAnalysisResult.objects.create(
                recording=recording,
                predicted_label=label,
                confidence=confidence,
                explanation=explanation,
            )
            result_serializer = CryAnalysisResultSerializer(result)
            return Response(result_serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AnalysisResultView(APIView):
    def get(self, request, recording_id):
        try:
            result = CryAnalysisResult.objects.get(recording_id=recording_id)
            serializer = CryAnalysisResultSerializer(result)
            return Response(serializer.data)
        except CryAnalysisResult.DoesNotExist:
            return Response({"error": "Result not found."}, status=404)
