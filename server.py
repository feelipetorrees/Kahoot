# server.py
import tkinter as tk
from tkinter import scrolledtext
import socket
import threading
import time
import json

SERVER_HOST = "172.20.176.1"
SERVER_PORT = 5000
class KahootServer:
    def __init__(self, root):
        self.root = root
        self.root.title("Servidor Kahoot - Controle")
        
      
        self.perguntas = [
    ("Qual seleção venceu a Copa do Mundo de 2014?", {
        "A": "Brasil",
        "B": "Alemanha",
        "C": "Argentina",
        "D": "Espanha"
    }, "B"),

    ("Qual é o maior país do mundo em área territorial?", {
        "A": "China",
        "B": "Estados Unidos",
        "C": "Canadá",
        "D": "Rússia"
    }, "D"),

    ("Quem interpreta o personagem Homem de Ferro no MCU?", {
        "A": "Chris Evans",
        "B": "Robert Downey Jr.",
        "C": "Mark Ruffalo",
        "D": "Tom Holland"
    }, "B"),

    ("Qual gás é o mais abundante na atmosfera terrestre?", {
        "A": "Oxigênio",
        "B": "Hidrogênio",
        "C": "Nitrogênio",
        "D": "Gás Carbônico"
    }, "C"),

    ("Qual empresa criou o iPhone?", {
        "A": "Google",
        "B": "Apple",
        "C": "Samsung",
        "D": "Microsoft"
    }, "B"),

    ("Qual jogador ganhou a Bola de Ouro de 2021?", {
        "A": "Cristiano Ronaldo",
        "B": "Lewandowski",
        "C": "Lionel Messi",
        "D": "Mbappé"
    }, "C"),

    ("Qual destes países não fica na Europa?", {
        "A": "Áustria",
        "B": "Noruega",
        "C": "Egito",
        "D": "Portugal"
    }, "C"),

    ("Qual filme popularizou a frase 'Que a Força esteja com você'?", {
        "A": "Interestelar",
        "B": "Star Trek",
        "C": "Star Wars",
        "D": "Matrix"
    }, "C"),

    ("Qual é o menor planeta do Sistema Solar?", {
        "A": "Mercúrio",
        "B": "Marte",
        "C": "Plutão",
        "D": "Vênus"
    }, "A"),

    ("O que significa a sigla 'CPU'?", {
        "A": "Central Permission Unit",
        "B": "Central Processing Unit",
        "C": "Control Program Utility",
        "D": "Computer Power Unit"
    }, "B"),

    ("Qual clube é conhecido como 'Reds' na Inglaterra?", {
        "A": "Chelsea",
        "B": "Liverpool",
        "C": "Arsenal",
        "D": "Manchester City"
    }, "B"),

    ("Qual desses países é uma ilha?", {
        "A": "Bolívia",
        "B": "Japão",
        "C": "Áustria",
        "D": "Paraguai"
    }, "B"),

    ("Quem dirigiu 'Titanic' e 'Avatar'?", {
        "A": "Steven Spielberg",
        "B": "Christopher Nolan",
        "C": "James Cameron",
        "D": "Ridley Scott"
    }, "C"),

    ("Qual é a unidade de medida da força?", {
        "A": "Watt",
        "B": "Newton",
        "C": "Joule",
        "D": "Pascal"
    }, "B"),

    ("Qual desses navegadores pertence à Microsoft?", {
        "A": "Chrome",
        "B": "Firefox",
        "C": "Edge",
        "D": "Opera"
    }, "C"),

    ("Quantos jogadores um time tem em campo no futebol tradicional?", {
        "A": "9",
        "B": "10",
        "C": "11",
        "D": "12"
    }, "C"),

    ("Qual é a capital da Austrália?", {
        "A": "Sydney",
        "B": "Melbourne",
        "C": "Perth",
        "D": "Canberra"
    }, "D"),

    ("Qual personagem é conhecido como 'O Cavaleiro das Trevas'?", {
        "A": "Superman",
        "B": "Thor",
        "C": "Batman",
        "D": "Homem-Aranha"
    }, "C"),

    ("O que é medido pela escala Richter?", {
        "A": "Velocidade do vento",
        "B": "Temperatura",
        "C": "Umidade",
        "D": "Magnitude de terremotos"
    }, "D"),

    ("A linguagem Python foi criada por qual programador?", {
        "A": "James Gosling",
        "B": "Guido van Rossum",
        "C": "Dennis Ritchie",
        "D": "Linus Torvalds"
    }, "B"),

    ("Qual filme ganhou o Oscar de Melhor Filme em 2020?", {
        "A": "Coringa",
        "B": "1917",
        "C": "Parasita",
        "D": "Ford vs Ferrari"
    }, "C"),

    ("Qual planeta é o mais próximo do Sol?", {
        "A": "Vênus",
        "B": "Terra",
        "C": "Marte",
        "D": "Mercúrio"
    }, "D"),

    ("Qual empresa criou o sistema operacional Android?", {
        "A": "Google",
        "B": "Apple",
        "C": "Microsoft",
        "D": "Samsung"
    }, "A"),

    ("Em qual país nasceu Albert Einstein?", {
        "A": "Alemanha",
        "B": "Suíça",
        "C": "Áustria",
        "D": "Holanda"
    }, "A")
]
        
        self.pergunta_atual_index = -1
        self.clientes = {}
        self.respostas_atuais = {}
        self.buffer_clientes = {}
        self.pontuacao_clientes = {}
        self.nome_clientes = {}
        
     
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.server.bind((SERVER_HOST, SERVER_PORT))
            self.server.listen()
        except Exception as e:
            tk.Label(root, text=f"Erro ao iniciar o socket: {e}", fg="red").pack(pady=10)
            return

        threading.Thread(target=self.aceitar_clientes, daemon=True).start()
        
      
        tk.Label(root, text="Controle do Jogo", font=("Arial", 16, "bold")).pack(pady=10)
        
        self.status_label = tk.Label(root, text=f"Servidor Rodando em {SERVER_HOST}:{SERVER_PORT}...", fg="green")
        self.status_label.pack(pady=5)

       
        self.next_button = tk.Button(root, text="Enviar Próxima Pergunta", 
                                     command=self.proxima_pergunta, 
                                     font=("Arial", 14, "bold"), 
                                     bg="#FF9800", fg="white", 
                                     height=2, width=30)
        self.next_button.pack(pady=20)
        
       
        self.results_button = tk.Button(root, text="Mostrar Respostas da Rodada", 
                                        command=self.mostrar_resultados_rodada, 
                                        state="disabled",
                                        font=("Arial", 10), 
                                        bg="#4CAF50", fg="white")
        self.results_button.pack(pady=5)

     
        tk.Label(root, text="Log de Conexões e Respostas:").pack()
        self.log_area = scrolledtext.ScrolledText(root, height=15, width=60)
        self.log_area.pack(pady=10, padx=10)
        self.log_message("Aguardando clientes...")

    def log_message(self, msg):
        self.root.after(0, lambda: [
            self.log_area.insert(tk.END, f"[{time.strftime('%H:%M:%S')}] {msg}\n"),
            self.log_area.see(tk.END)
        ])

    def aceitar_clientes(self):
        while True:
            try:
                client_socket, address = self.server.accept()
                address_str = f"{address[0]}:{address[1]}"
                    
                self.clientes[address_str] = client_socket
                self.buffer_clientes[address_str] = ""
                self.pontuacao_clientes[address_str] = 0
                self.nome_clientes[address_str] = f"Jogador_{len(self.clientes)}"
                
                self.log_message(f"Nova conexão: {address_str}")
                
                threading.Thread(target=self.handle_client, args=(client_socket, address_str), daemon=True).start()
                
            except socket.error as e:
                self.log_message(f"Erro ao aceitar clientes: {e}")
                break

    def handle_client(self, client_socket, address_str):
        while True:
            try:
                data = client_socket.recv(4096)
                if not data:
                    break
                
                self.buffer_clientes[address_str] += data.decode("utf-8")
                
                while "\n" in self.buffer_clientes[address_str]:
                    mensagem_json, self.buffer_clientes[address_str] = self.buffer_clientes[address_str].split("\n", 1) 
                    
                    if mensagem_json.strip():
                        try:
                            mensagem_obj = json.loads(mensagem_json)
                            if mensagem_obj.get("tipo") == "registro":
                                nome = mensagem_obj.get("nome", f"Jogador_{address_str}")
                                self.nome_clientes[address_str] = nome
                                self.log_message(f"Cliente {address_str} registrado como: {nome}")
                                
                                confirmacao = {
                                    "tipo": "registro_confirmado",
                                    "mensagem": f"Registrado como {nome}"
                                }
                                
                                self.enviar_para_cliente(client_socket, json.dumps(confirmacao))

                            elif "resposta" in mensagem_obj:     
                                resposta_key = mensagem_obj.get("resposta")
                                self.root.after(0, self.processar_resposta, client_socket, address_str, resposta_key)
                           
                        except json.JSONDecodeError as e:
                            self.log_message(f"Erro JSON de {address_str}: {e}")
                            continue 
                        
            except Exception as e:
                self.log_message(f"Erro ao lidar com o cliente {address_str}: {e}")
                break
        
   
        if address_str in self.clientes:
            del self.clientes[address_str]
        if address_str in self.buffer_clientes:
            del self.buffer_clientes[address_str]
        if address_str in self.pontuacao_clientes:
            del self.pontuacao_clientes[address_str]
        if address_str in self.nome_clientes:
            del self.nome_clientes[address_str]
            
        client_socket.close()
        self.log_message(f"Cliente {address_str} desconectado.")

    def processar_resposta(self, client_socket, address_str, resposta_key):
        
        if self.pergunta_atual_index < 0:
            self.log_message(f"Resposta ignorada de {address_str}: Jogo não iniciado.")
            return

        if address_str in self.respostas_atuais:
            self.log_message(f"Cliente {address_str} tentou responder duas vezes.")
            return

        pergunta_info = self.perguntas[self.pergunta_atual_index]
        resposta_correta = pergunta_info[2]
        
        self.respostas_atuais[address_str] = resposta_key
        
        feedback_texto = ""
        
        if resposta_key == resposta_correta:
            self.pontuacao_clientes[address_str] += 10
            feedback_texto = "Correto! +10 pontos"
            self.log_message(f"Cliente {address_str} acertou! Total: {self.pontuacao_clientes[address_str]}")
           
            
        else:
            feedback_texto = "Resposta incorreta"
            self.log_message(f"Cliente {address_str} errou")

        
        feedback_obj = {
            "tipo": "feedback",
            "feedback": feedback_texto,
            "pontuacao": self.pontuacao_clientes[address_str]
        }
        
        self.enviar_para_cliente(client_socket, json.dumps(feedback_obj))
                
        self.results_button.config(state="normal")

    def mostrar_resultados_rodada(self):
        if self.pergunta_atual_index < 0:
            return

        total_clientes = len(self.clientes)
        respostas_recebidas = len(self.respostas_atuais)
        
       
        log = f"\n--- RESUMO DA RODADA {self.pergunta_atual_index + 1} ---"
        log += f"\nClientes Conectados: {total_clientes}"
        log += f"\nRespostas Recebidas: {respostas_recebidas}"
        log += f"\nFaltantes: {total_clientes - respostas_recebidas}"
        log += "\nRespostas (Endereço: Chave):"
        
        for address, resposta in self.respostas_atuais.items():
            pergunta_info = self.perguntas[self.pergunta_atual_index]
            chave_correta = pergunta_info[2]
            status = "CORRETO" if resposta == chave_correta else "INCORRETO"
            
            if resposta is None:
                log += f"\n- {address}: TIMEOUT (Não respondeu)"
            else:
                log += f"\n- {address}: {resposta} ({status})"
        
        self.log_message(log)

    def enviar_para_cliente(self, client_socket, message_json):
        try:
            client_socket.sendall((message_json + "\n").encode("utf-8"))
        except socket.error:
            pass

    def broadcast(self, message_json):
        for address, client in list(self.clientes.items()):
            self.enviar_para_cliente(client, message_json)

    def criar_ranking(self):

        ranking = []
        
       
        for address_str in self.clientes.keys():
            nome = self.nome_clientes.get(address_str)
            if nome is None:
                index = list(self.clientes.keys()).index(address_str) + 1    
                nome = f"Jogador_{index}"
                self.nome_clientes[address_str] = nome
            pontuacao = self.pontuacao_clientes.get(address_str, 0)
            
            ranking.append({
                "nome": nome,
                "pontuacao": pontuacao,
                "address": address_str
            })
        
        
        ranking.sort(key=lambda x: x["pontuacao"], reverse=True)
        
     
        for i, jogador in enumerate(ranking, 1):
            jogador["posicao"] = i
        
        return ranking

    def mostrar_ranking_servidor(self, ranking):

        if not ranking:
            self.log_message("Nenhum jogador para mostrar ranking.")
            return
        
        log = f"\n{'='*50}"
        log += f"\n{'RANKING FINAL':^50}"
        log += f"\n{'='*50}"
        
        for jogador in ranking:
            medalha = ""
            if jogador["posicao"] == 1:
                medalha = "🥇"
            elif jogador["posicao"] == 2:
                medalha = "🥈"
            elif jogador["posicao"] == 3:
                medalha = "🥉"
                
            log += f"\n{jogador['posicao']:2}º {medalha}{jogador['nome']:20} - {jogador['pontuacao']:4} pontos"
        
        log += f"\n{'='*50}"
        
        if ranking:
            vencedor = ranking[0]
            log += f"\n🎉 VENCEDOR: {vencedor['nome']} com {vencedor['pontuacao']} pontos!"
        
        self.log_message(log)
        
    def proxima_pergunta(self):
        self.pergunta_atual_index += 1
        
        if self.pergunta_atual_index < len(self.perguntas):
            self.respostas_atuais = {}
            self.results_button.config(state="disabled")
            
            pergunta_info = self.perguntas[self.pergunta_atual_index]
            pergunta_texto = pergunta_info[0]
            opcoes_dict = pergunta_info[1]
            
            msg_obj = {
                "tipo": "pergunta",
                "pergunta": pergunta_texto,
                "opcoes": opcoes_dict
            }
            msg_para_enviar = json.dumps(msg_obj)
            
            self.log_message(f"--- NOVA PERGUNTA ({self.pergunta_atual_index + 1}/{len(self.perguntas)}) ---")
            self.log_message(f"Pergunta: {pergunta_texto}")
            
            self.broadcast(msg_para_enviar)
            
        else:
            self.log_message("Fim do Jogo! Todas as perguntas foram enviadas.")
            self.next_button.config(state="disabled", text="FIM DO JOGO")
            self.results_button.config(state="disabled")
            
     
            ranking = self.criar_ranking()
            
         
            self.mostrar_ranking_servidor(ranking)
            
          
            mensagem_final = {
                "tipo": "fim_jogo",
                "mensagem": "FIM DO JOGO",
                "ranking": ranking
            }
            self.broadcast(json.dumps(mensagem_final))
    
def executar_servidor():
    root = tk.Tk()
    app = KahootServer(root)
    root.mainloop()
