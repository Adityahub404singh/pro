from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# API Keys - environment variables में store करो
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# DeepSeek API
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"
# Gemini API  
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

@app.route('/')
def home():
    return jsonify({"message": "DeepSeek & Gemini API Integration Running!"})

@app.route('/chat/deepseek', methods=['POST'])
def chat_deepseek():
    try:
        data = request.json
        user_message = data.get('message', 'Hello')
        
        headers = {
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "user", "content": user_message}
            ]
        }
        
        response = requests.post(DEEPSEEK_API_URL 	sk-5b704***********************7f69 , json=payload, headers=headers)
        response.raise_for_status()
        
        result = response.json()
        return jsonify({
            "success": True,
            "response": result['choices'][0]['message']['content']
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/chat/gemini', methods=['POST'])
def chat_gemini():
    try:
        data = request.json
        user_message = data.get('message', 'Hello')
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": user_message}
                    ]
                }
            ]
        }
        
        response = requests.post(GEMINI_URL, json=payload)
        response.raise_for_status()
        
        result = response.json()
        return jsonify({
            "success": True,
            "response": result['candidates'][0]['content']['parts'][0]['text']
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)