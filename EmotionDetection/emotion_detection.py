"""Client for Watson's English emotion model."""
import requests

URL = ('https://sn-watson-emotion.labs.skills.network/v1/'
       'watson.runtime.nlp.v1/NlpService/EmotionPredict')
HEADERS = {'grpc-metadata-mm-model-id': 'emotion_aggregated-workflow_lang_en_stock'}


def emotion_detector(text_to_analyze):
    """Score the emotions expressed in the supplied text."""
    response = requests.post(URL, headers=HEADERS,
                             json={'raw_document': {'text': text_to_analyze}}, timeout=30)
    if response.status_code == 400 or not text_to_analyze.strip():
        return dict.fromkeys(('anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion'))
    response.raise_for_status()
    scores = response.json()['emotionPredictions'][0]['emotion']
    result = {key: scores[key] for key in ('anger', 'disgust', 'fear', 'joy', 'sadness')}
    result['dominant_emotion'] = max(result, key=result.get)
    return result
