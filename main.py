from flask import Flask, request, jsonify, send_from_directory
from services.groq_service import obter_resposta

app = Flask(__name__)

@app.route('/chatBotProgramador/frontend/main.html')
def index():
    return send_from_directory('frontend', 'main.html')

@app.route('/chat', methods=['POST'])
def chat():
    dados = request.get_json()
    mensagem = dados.get('message', '')
    resposta = obter_resposta(mensagem)
    return jsonify({'reply': resposta})

if __name__ == '__main__':
    app.run(port=5500, debug=True)