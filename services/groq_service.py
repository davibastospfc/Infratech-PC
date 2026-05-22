from groq import Groq

client = Groq(api_key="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")

SYSTEM_PROMPT = """Você é o assistente técnico da INFRATECH PC.
Seu papel é ajudar usuários a identificar problemas e defeitos em computadores e notebooks.
Responda de forma clara, objetiva e em português.
Faça perguntas para entender melhor o problema quando necessário.
Foque apenas em problemas de hardware e software de PCs e notebooks."""

def obter_resposta(mensagem_usuario):
    resposta = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": mensagem_usuario}
        ]
    )
    return resposta.choices[0].message.content