import unittest
from robo import *

class TesteSaudacoes(unittest.TestCase):
    
    def setUp(self):
        self.configurado, self.robo = configurar()
        
    def testar_robo_configurado(self):
        self.assertTrue(self.configurado)
            
    def testar_saudacoes_01(self):
        saudacoes = [ "oi", "olá" ]

        for saudacao in saudacoes:
            print(f"testando saudação: {saudacao}")

            resposta = self.robo.get_response(saudacao)
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn( "olá, sou o robô de atendimento da clínica veterinária", resposta.text)
            
    def testar_saudacoes_02(self):
        saudacoes = ["bom dia", "boa tarde", "boa noite"]
        
        for saudacao in saudacoes:
            print(f"testando a saudação: {saudacao}")
            
            resposta = self.robo.get_response(saudacao)
            
            print(f"Obtendo a confiança: {resposta.confidence}")
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn ( ", sou o robô de atendimento da clínica veterinária. Como posso te ajudar?", resposta.text)


    def testar_variacoes_saudacoes(self):
        saudacoes = [ "bom dia", "boa tarde", "boa noite" ]

        for saudacao in saudacoes:
            print(f"testando saudação: oi {saudacao}")

            resposta = self.robo.get_response("oi, " + saudacao.lower())
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn(
                saudacao + ", sou o robô de atendimento da clínica veterinária",
                resposta.text.lower()
            )
class TesteInformacaoBasico(unittest.TestCase):
    def setUp(self):
        self.configurado, self.robo = configurar()
        
    def testar_robo_configurado(self):
        self.assertTrue(self.configurado)
        
    def testar_pergunta_01(self):
        perguntas = ["onde a clínica veterinária está localizada?", "onde fica a clínica veterinária?", "Qual é o endereço da clínica?"]
        
        for pergunta in perguntas:
            print(f"testando: {pergunta}")
            resposta = self.robo.get_response(pergunta)
            print(f"obtendo a confiança: {resposta.confidence}")
            
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn("A clínica esta localizado na avenida São Geraldo, 1125, Alto Maron, Vitoria da Conquista", resposta.text)
       
    def testar_pergunta_02(self):
        perguntas = [ "qual é o horário de funcionamento da clínica?", "que horas fica aberto a clínica?" , "Que horas a clínica abre"]
        
        for pergunta in perguntas:
            print(f"testando: {pergunta}")
            resposta = self.robo.get_response(pergunta)
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn("Estamos abertos de segunda a sexta-feira, das 8h às 18h, e aos sábados, das 8h às 14h.", resposta.text)
        
    def testar_pergunta_03(self):
        perguntas = ["quais são os serviços oferecido pela clínica", "quais tipos de serviços a clinica oferece", "Quais atendimentos vocês disponibilizam na clínica veterinária?"]
        for pergunta in perguntas:
            print(f"testando: {pergunta}")
            resposta = self.robo.get_response(pergunta)
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn("Nossos serviços incluem consultas regulares, vacinação, exames laboratoriais, radiologia, ultrassonografia e cirurgias. Também temos um atendimento especializado para pets idosos e acompanhamento nutricional.", resposta.text)
            
class TesteInformacoes(unittest.TestCase):
    def setUp(self):
        self.configurado, self.robo = configurar()
        
    def testar_robo_configurado(self):
        self.assertTrue(self.configurado)
        
    def testar_pergunta_04(self):
        perguntas = ["como faço para agendar uma consulta?", "Quero marcar uma consulta, como faço?", "Onde posso agendar uma consulta"]
        for pergunta in perguntas:
            print(f"testando: {pergunta}")
            resposta = self.robo.get_response(pergunta)
            print(f"obtendo a confiança: {resposta.confidence}")
            
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn("Para agendar uma consulta, você pode ligar para o número (77) 3424-2045 ou acessar nosso site.", resposta.text)
            
    def testar_pergunta_05(self):
        perguntas = [ "qual o valor de uma consulta?", "Quanto custa uma consulta?", "Vocês poderiam informar o valor da consulta?" ]
        
        for pergunta in perguntas:
            print(f"testando: {pergunta}")
            resposta = self.robo.get_response(pergunta)
            self.assertGreaterEqual(resposta.confidence, CONFIANCA_MINIMA)
            self.assertIn("O preço da consulta depende do tipo de serviço e da especialidade do veterinário. Fale conosco para mais detalhes!", resposta.text)
            
# Executa os testes
if __name__ == "__main__":
    carregador = unittest.TestLoader()
    testes = unittest.TestSuite()
    
    # Adiciona os testes ao conjunto de testes
    testes.addTest(carregador.loadTestsFromTestCase(TesteSaudacoes))
    testes.addTest(carregador.loadTestsFromTestCase(TesteInformacaoBasico))
    testes.addTest(carregador.loadTestsFromTestCase(TesteInformacoes))


    # Executa os testes
    executor = unittest.TextTestRunner()
    executor.run(testes)
