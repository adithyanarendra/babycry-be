from django.db import models

class BabyProfile(models.Model):
    nickname = models.CharField(max_length=100)
    birthdate = models.DateField(null=True, blank=True)

class AudioRecording(models.Model):
    baby = models.ForeignKey(BabyProfile, on_delete=models.CASCADE, related_name='recordings')
    audio_file = models.FileField(upload_to='uploads/')
    uploaded_at = models.DateTimeField(auto_now=True)

class CryAnalysisResult(models.Model):
    recording = models.OneToOneField(AudioRecording, on_delete=models.CASCADE)
    predicted_label = models.CharField(max_length=50)
    confidence = models.FloatField()
    analysis_time = models.DateTimeField(auto_now=True)
    explanation = models.TextField()
