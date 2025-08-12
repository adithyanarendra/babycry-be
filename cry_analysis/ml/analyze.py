import librosa
import numpy as np

cry_classes = ["hunger", "pain", "sleepiness", "discomfort", "other"]
cry_explanations = {
    "hunger": "Baby's cry suggests hunger—try feeding.",
    "pain": "Cry indicares possible pain/discomfort. Inspect carefully",
    "sleepiness": "Sounds like they're tired. Try soothing to sleep",
    "discomfort": "Baby may need a diaper change or changing position",
    "other": "Cry doesn't match major categories. Monitor closely.",
}


def extract_features(audi_path):
    audio, sr = librosa.load(audi_path, sr=None, mono=True)
    mfccs = np.mean(librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13).T, axis=0)
    zcr = np.mean(librosa.feature.zero_crossing_rate(audio))
    rms = np.mean(librosa.feature.rms(y=audio))
    features = np.concatenate([mfccs, [zcr, rms]])
    return features


def dummy_predict(features):
    pred_idx = int(np.argmax(features) % len(cry_classes))
    return cry_classes[pred_idx], float(np.abs(features).mean() % 1)


def analyze_cry(audio_path):
    features = extract_features(audio_path)
    label, confidence = dummy_predict(features)
    explanation = cry_explanations[label]
    return label, confidence, explanation
