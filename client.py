# client.py
import socket
import threading
import json
import tkinter as tk
from PIL import Image, ImageTk
import os

# Variáveis globais que serão definidas após a tela inicial
HOST = None
PORT = 5000
TEMPO_LIMITE = 10

class TelaInicial:
    def __init__(self, root):
        self.root = root
        self.root.title("KaSena - Cliente")
        self.root.attributes('-fullscreen', True)
        
        self.larg = self.root.winfo_screenwidth()
        self.alt = self.root.winfo_screenheight()

        try:
            imagem = Image.open("images/imagem-tela.png")  
            imagem = imagem.resize((self.larg, self.alt))
            self.foto_fundo = ImageTk.PhotoImage(imagem)
            label_fundo = tk.Label(self.root, image=self.foto_fundo)
            label_fundo.place(x=0, y=0, relwidth=1, relheight=1)
        except:
           
            self.root.config(bg="black")
        
       
        tk.Label(self.root, text="KaSena", 
                 font=("Arial", 48, "bold"), 
                 bg="black", fg="white").place(relx=0.5, y=150, anchor="center")
        
      
        label_host = tk.Label(self.root, text="Servidor (IP/Host):", 
                              bg="black", fg="white", 
                              font=("Arial", 18, "bold"))
        label_host.place(x=60, y=350)
        
        self.input_host = tk.Entry(self.root, width=60, font=("Arial", 14))
        self.input_host.place(x=300, y=355)
      
        self.input_host.insert(0, "localhost")
        
      
        label_nome = tk.Label(self.root, text="Seu Nome:", 
                              bg="black", fg="white", 
                              font=("Arial", 18, "bold"))
        label_nome.place(x=60, y=420)
        
        self.input_nome = tk.Entry(self.root, width=60, font=("Arial", 14))
        self.input_nome.place(x=300, y=425)
     
        self.input_nome.insert(0, "Jogador")
        
     
        btn_sair = tk.Button(self.root, text="Sair", 
                             command=self.root.destroy,
                             font=("Arial", 12, "bold"),
                             bg="red", fg="white",
                             width=10, height=2)
        btn_sair.place(x=20, y=20)
        
        
        btn_entrar = tk.Button(self.root, text="Entrar no Jogo", 
                               command=self.conectar_servidor,
                               font=("Arial", 16, "bold"),
                               bg="#4CAF50", fg="white",
                               width=20, height=2)
        btn_entrar.place(relx=0.5, y=550, anchor="center")
        
      
        self.status_label = tk.Label(self.root, text="", 
                                     bg="black", fg="yellow",
                                     font=("Arial", 12))
        self.status_label.place(relx=0.5, y=620, anchor="center")
    
    def conectar_servidor(self):
        global HOST
        
        host = self.input_host.get().strip()
        nome = self.input_nome.get().strip()
        
        if not host:
            self.status_label.config(text="Por favor, insira o host do servidor!", fg="red")
            return
        
        if not nome:
            self.status_label.config(text="Por favor, insira seu nome!", fg="red")
            return
        
        self.status_label.config(text="Conectando ao servidor...", fg="yellow")
        self.root.update()
        
    
        try:
            teste_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            teste_socket.settimeout(3)
            teste_socket.connect((host, PORT))
            teste_socket.close()
            
           
            global HOST
            HOST = host
            
            
            self.root.destroy()
            
            
            root_jogo = tk.Tk()
            app = KahootClient(root_jogo, nome_jogador=nome)
            root_jogo.mainloop()
            
        except socket.timeout:
            self.status_label.config(text="Timeout: Servidor não respondeu!", fg="red")
        except ConnectionRefusedError:
            self.status_label.config(text="Erro: Servidor não está ativo!", fg="red")
        except Exception as e:
            self.status_label.config(text=f"Erro: {str(e)}", fg="red")

class KahootClient:
    def __init__(self, root, nome_jogador):
        self.root = root
        self.nome_jogador = nome_jogador
        self.root.title(f"KaSena - {nome_jogador}")
        self.root.geometry("800x600")
        
        self.points = 0
        self.respondeu = False
        self.tempo_restante = TEMPO_LIMITE
        self.timer_job = None

        # Container principal
        main_frame = tk.Frame(root)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
        
        # Header com nome do jogador e pontuação
        header_frame = tk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(header_frame, text=f"Jogador: {self.nome_jogador}", 
                font=("Arial", 14, "bold"), fg="#4CAF50").pack(side=tk.LEFT)
        
        self.pontuacao_label = tk.Label(header_frame, text="Pontuação: 0", 
                                       font=("Arial", 14, "bold"), fg="#FFD700")
        self.pontuacao_label.pack(side=tk.RIGHT)
        
      
        question_frame = tk.Frame(main_frame)
        question_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.label = tk.Label(question_frame, text="Conectando ao servidor...", 
                              font=("Arial", 18, "bold"), wraplength=700, 
                              justify=tk.CENTER, height=3)
        self.label.pack(fill=tk.X)
        
     
        self.timer_label = tk.Label(question_frame, text="", 
                                   font=("Arial", 16), fg="#FF5722")
        self.timer_label.pack(pady=(5, 0))
        
       
        options_frame = tk.Frame(main_frame)
        options_frame.pack(expand=True, fill=tk.BOTH, pady=10)
        
      
        self.buttons = {}
        options_keys = ["A", "B", "C", "D"]
        colors = ["#FF5733", "#33FF57", "#3357FF", "#FF33A1"]
        
       
        for i, key in enumerate(options_keys):
            row = i // 2
            col = i % 2
            
           
            btn_frame = tk.Frame(options_frame)
            btn_frame.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
            
            options_frame.grid_columnconfigure(col, weight=1)
            options_frame.grid_rowconfigure(row, weight=1)
            
          
            btn = tk.Button(btn_frame, text=f"{key}: Aguardando...", 
                            command=lambda k=key: self.enviar_resposta(k), 
                            state="disabled", 
                            font=("Arial", 16, "bold"), 
                            bg=colors[i], 
                            fg="white", 
                            width=25, 
                            height=3,
                            relief=tk.RAISED,
                            borderwidth=3)
            btn.pack(expand=True, fill=tk.BOTH)
            self.buttons[key] = btn     
        
       
        feedback_frame = tk.Frame(main_frame)
        feedback_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.feedback_label = tk.Label(feedback_frame, text="", 
                                       font=("Arial", 14), height=2)
        self.feedback_label.pack(fill=tk.X)
        
       
        tk.Button(main_frame, text="Sair", 
                  command=self.root.destroy,
                  font=("Arial", 12), 
                  bg="#F44336", fg="white",
                  width=10).pack(side=tk.BOTTOM, pady=10)
        
       
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
        try:
            self.client.connect((HOST, PORT))
            self.label.config(text=f"Conectado ao servidor {HOST}!\nAguardando pergunta...")
            
        
            self.enviar_nome()
            
          
            threading.Thread(target=self.receber, daemon=True).start()
            
        except Exception as e:
            self.label.config(text=f"Erro ao conectar: {str(e)}\nVerifique se o servidor está rodando.")
            for btn in self.buttons.values():
                btn.config(state="disabled")
    
    def enviar_nome(self):
        """Envia o nome do jogador para o servidor"""
        try:
            pacote = {"tipo": "registro", "nome": self.nome_jogador}
            self.client.sendall((json.dumps(pacote) + "\n").encode("utf-8"))
        except:
            pass
        
        
    def receber(self):
        buffer = ""
        while True:
            try:
                data = self.client.recv(2048)
                if not data:
                    break
                
                buffer += data.decode("utf-8")
                
              
                while "\n" in buffer:
                    mensagem_json, buffer = buffer.split("\n", 1)
                    
                    if mensagem_json.strip():
                        try:
                            mensagem_obj = json.loads(mensagem_json)
                            
                            
                            if mensagem_obj.get("tipo") == "registro_confirmado":
                                mensagem = mensagem_obj.get("mensagem", "Registrado!")
                                print(f"DEBUG: {mensagem}")
                                continue
                            
                            elif mensagem_obj.get("tipo") == "pergunta":
                                pergunta_texto = mensagem_obj["pergunta"]
                                opcoes_dict = mensagem_obj["opcoes"]
                                self.iniciar_nova_pergunta(pergunta_texto, opcoes_dict)
                            
                            elif mensagem_obj.get("tipo") == "feedback":
                                feedback = mensagem_obj["feedback"]
                                pontuacao = mensagem_obj.get("pontuacao", self.points)
                                self.points = pontuacao
                                self.pontuacao_label.config(text=f"Pontuação: {self.points}")
                                self.feedback_label.config(text=feedback, fg="blue")
                                
                            elif mensagem_obj.get("tipo") == "fim_jogo":
                                ranking = mensagem_obj.get("ranking", [])
                                print(f"DEBUG: Recebido fim do jogo. Ranking tem {len(ranking)} jogadores")
                                self.mostrar_tela_final(ranking)
                                
                        except json.JSONDecodeError:
                            pass
                
            except OSError:
                self.label.config(text="Desconectado do servidor.")
                for btn in self.buttons.values():
                    btn.config(state="disabled")
                break
            
    def iniciar_nova_pergunta(self, pergunta_texto, opcoes_dict):
        self.label.config(text=pergunta_texto)
        self.feedback_label.config(text="")
        self.respondeu = False
        
     
        for key in ["A", "B", "C", "D"]:
            if key in opcoes_dict:
                texto_opcao = opcoes_dict[key]
             
                if len(texto_opcao) > 30:
                    texto_opcao = texto_opcao[:27] + "..."
                self.buttons[key].config(text=f"{key}: {texto_opcao}", state="normal")
            else:
                self.buttons[key].config(state="disabled", text=f"{key}: ---")
        self.tempo_restante = TEMPO_LIMITE
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
        self.atualizar_timer()
    
    def atualizar_timer(self):
        if self.tempo_restante >= 0 and not self.respondeu:
        
            if self.tempo_restante > 6:
                cor = "#4CAF50"  # Verde
            elif self.tempo_restante > 3:
                cor = "#FF9800"  # Laranja
            else:
                cor = "#F44336"  # Vermelho
                
            self.timer_label.config(
                text=f"⏰ Tempo restante: {self.tempo_restante}s",
                fg=cor
            )
            self.tempo_restante -= 1
            self.timer_job = self.root.after(1000, self.atualizar_timer)
        elif not self.respondeu:
            # Tempo esgotado
            self.timer_label.config(text="⏰ TEMPO ESGOTADO!", fg="#F44336")
            # Desabilita todos os botões
            for btn in self.buttons.values():
                btn.config(state="disabled")

    def enviar_resposta(self, resposta_letra):
        if self.respondeu:
            return
        
      
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
        
     
        for key, btn in self.buttons.items():
            if key == resposta_letra:
                btn.config(bg="#9C27B0", fg="white", state="disabled")  # Roxo para resposta selecionada
            else:
                btn.config(state="disabled", bg="#CCCCCC")  # Cinza para outras
        
        self.respondeu = True
        self.feedback_label.config(
            text=f"Você escolheu: {resposta_letra}\nAguardando resultado...", 
            fg="#008CBA"
        )
        
     
        pacote = {"resposta": resposta_letra}
        try:
            self.client.sendall((json.dumps(pacote) + "\n").encode("utf-8"))
        except:
            self.feedback_label.config(text="Erro ao enviar resposta!", fg="red")
    
    def mostrar_tela_final(self, ranking=None):
        """Mostra tela final com pontuação e ranking"""

        print(f"=== DEBUG TELA FINAL ===")
        print(f"Meu nome: {self.nome_jogador}")
        print(f"Meus pontos: {self.points}")
        print(f"Ranking recebido : {ranking}")

        if ranking is None or len(ranking) == 0:
            print("DEBUG: Ranking Vazio ou None")
            return
        
        for widget in self.root.winfo_children():
            widget.destroy()
       
        if ranking and len(ranking) > 0:
            minha_posicao = 0
            meu_nome_ranking = ""

            for i, jogador in enumerate(ranking, 1):
                nome_jogador = jogador.get("nome", "").lower()
                meu_nome = self.nome_jogador.lower()

                if nome_jogador == meu_nome:
                    minha_posicao = i
                    meu_nome_ranking = jogador.get("nome", self.nome_jogador)
                    break
                
                if minha_posicao == 0: 
                    for i, jogador in enumerate(ranking, 1):
                        if jogador.get("pontuacao") == self.points:
                            minha_posicao = i
                            meu_nome_ranking = jogador.get("nome", self.nome_jogador)
                            break

        try:
            imagem_final = Image.open("imagem_tela.png")  
            imagem_final = imagem_final.resize((800, 600))
            foto_fundo_final = ImageTk.PhotoImage(imagem_final)
            label_fundo_final = tk.Label(self.root, image=foto_fundo_final)
            label_fundo_final.image = foto_fundo_final
            label_fundo_final.place(x=0, y=0, relwidth=1, relheight=1)
            bg_color = "black"
        
        except:
            bg_color = "black"
            self.root.config(bg=bg_color)
        
      
        container = tk.Frame(self.root, bg=bg_color)
        container.place(relx=0.5, rely=0.5, anchor="center")
        
      
        tk.Label(container, text="🎉 JOGO ENCERRADO! 🎉", 
                 font=("Arial", 28, "bold"), bg=bg_color, fg="#4A00E0").pack(pady=20)
        
        tk.Label(container, text=f"Voce: {self.nome_jogador}", font=("Arial", 18), bg="black", fg="#4CAF50").pack()

        tk.Label(container, text="SUA PONTUAÇÃO FINAL:", 
                 font=("Arial", 20, "bold"), bg=bg_color, fg="white").pack()
        
        tk.Label(container, text=f"{self.points}", 
                 font=("Arial", 48, "bold"), bg=bg_color, fg="#FFD700").pack()
        
        tk.Label(container, text="PONTOS", 
                 font=("Arial", 16), bg=bg_color, fg="white").pack(pady=10)
        
        
        if ranking and len(ranking) > 0:
            tk.Label(container, text="🏆 CLASSIFICAÇÃO 🏆", 
                     font=("Arial", 22, "bold"), bg=bg_color, fg="white").pack(pady=20)
            
           
            ranking_frame = tk.Frame(container, bg="white")
            ranking_frame.pack(pady=10)
            
          
            minha_posicao = 0
            for i, jogador in enumerate(ranking, 1):
                if jogador.get("nome") == self.nome_jogador or jogador.get("pontuacao") == self.points:
                    minha_posicao = i
                    break
            
           
            for i, jogador in enumerate(ranking[:5], 1):
                nome = jogador.get("nome", f"Jogador {i}")
                pontuacao = jogador.get("pontuacao", 0)
                
              
                if i == minha_posicao:
                    cor_bg = "#90EE90"  
                    nome_display = f"{nome} (Você)"
                elif i == 1:
                    cor_bg = "#FFD700" 
                    nome_display = nome
                elif i == 2:
                    cor_bg = "#C0C0C0"  
                    nome_display = nome
                elif i == 3:
                    cor_bg = "#CD7F32" 
                    nome_display = nome
                else:
                    cor_bg = "#f0f0f0"
                    nome_display = nome
                
                frame_jogador = tk.Frame(ranking_frame, bg=cor_bg)
                frame_jogador.pack(fill=tk.X, pady=2)
                
                tk.Label(frame_jogador, text=f"{i}º", 
                         font=("Arial", 12, "bold"), 
                         bg=cor_bg, width=5).pack(side=tk.LEFT, padx=5)
                
                tk.Label(frame_jogador, text=nome_display, 
                         font=("Arial", 12), 
                         bg=cor_bg, width=25, anchor="w").pack(side=tk.LEFT, padx=5)
                
                tk.Label(frame_jogador, text=f"{pontuacao} pts", 
                         font=("Arial", 12, "bold"), 
                         bg=cor_bg).pack(side=tk.RIGHT, padx=5)
            
           
            if minha_posicao > 0:
                if minha_posicao <= 3:
                    mensagem = f"🎉 PARABÉNS! {minha_posicao}º LUGAR! 🎉"
                    cor = "#FFD700"
                else:
                    mensagem = f"Você ficou em {minha_posicao}º lugar"
                    cor = "white"
                
                tk.Label(container, text=mensagem, 
                         font=("Arial", 16, "bold"), 
                         bg=bg_color, fg=cor).pack(pady=20)
        
      
        botoes_frame = tk.Frame(container, bg=bg_color)
        botoes_frame.pack(pady=20)
        
        tk.Button(botoes_frame, text="Jogar Novamente", 
                  command=self.reiniciar,
                  font=("Arial", 14, "bold"), 
                  bg="#4CAF50", fg="white",
                  width=15, height=2).pack(side=tk.LEFT, padx=10)
        
        tk.Button(botoes_frame, text="Sair", 
                  command=self.root.destroy,
                  font=("Arial", 14, "bold"), 
                  bg="#F44336", fg="white",
                  width=15, height=2).pack(side=tk.RIGHT, padx=10)
    
    def reiniciar(self):
        """Fecha a janela atual e abre a tela inicial novamente"""
        self.root.destroy()


def executar_cliente():
    root = tk.Tk()
    app = TelaInicial(root)
    root.mainloop()