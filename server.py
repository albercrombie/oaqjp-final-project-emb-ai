"""Serve the Watson emotion detector web application."""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.get('/')
def index():
    """Render the text entry form."""
    return render_template('index.html')


@app.get('/emotionDetector')
def detect_emotion():
    """Return the scores and dominant emotion for the submitted text."""
    result = emotion_detector(request.args.get('textToAnalyze', ''))
    if result['dominant_emotion'] is None:
        return 'Invalid text! Please try again!'
    return (f"For the given statement, the system response is 'anger': {result['anger']}, "
            f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
            f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
            f"The dominant emotion is {result['dominant_emotion']}.")


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
