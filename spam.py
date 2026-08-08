from flask import Flask, request, render_template
import joblib

app = Flask(__name__)

@app.route('/mail', methods=['GET', 'POST'])
def display():
    m = joblib.load(r"C:\Users\Pardeep Singh\Desktop\Spam or Not Prediction\model\spam_detector.pkl")
    vectorizer = joblib.load(r"C:\Users\Pardeep Singh\Desktop\Spam or Not Prediction\model\email_vectorizer.pkl")
    
    if request.method == "POST":
        cnt = request.form['cnt']
        transformed = vectorizer.transform([cnt])
        pred = m.predict(transformed)[0]
        
        # Create proper label object with all required properties
        label = {
            'text': cnt,
            'class': "SPAM" if pred == 1 else "HAM",
            'icon': "🚨" if pred == 1 else "✅",
            'color': "red" if pred == 1 else "green"
        }
        
        return render_template('Email Spam Detection.html', label=label)
    
    return render_template('Email Spam Detection.html')


if __name__ == '__main__':
    app.run(debug=True)