from flask import Flask, jsonify
from robo import *

servico = Flask("clinicbot")

configurado, robo = configurar()

@servico.get("/clinicbot/info")
def get_informacoes():
    return jsonify(
        descricao = "Robô de Atendimento da clínica, Vitória da Conquista",
        email = "apeemy@gmail.com",
        versao = "1.0",
        robo_online = configurado
    )

@servico.get("/clinicbot/resposta/<string:mensagem>")
def get_resposta(mensagem):
    resposta = robo.get_response(mensagem)

    return jsonify(
        resposta = resposta.text,
        confianca = resposta.confidence
    )

if __name__ == "__main__":
    servico.run(debug=True)