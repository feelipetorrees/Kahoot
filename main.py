
from server import executar_servidor
from client import executar_cliente

if __name__ == "__main__":
    print("=" * 50)
    print("KAHOOT - SERVIDOR E CLIENTE")
    print("=" * 50)
    print("1. Executar Servidor (Professor)")
    print("2. Executar Cliente (Aluno)")
    print("3. Executar Ambos (teste)")
    print("=" * 50)
    
    escolha = input("Escolha uma opção (1-3): ").strip()
    
    if escolha == "1":
        executar_servidor()
    elif escolha == "2":
        executar_cliente()
    elif escolha == "3":
       
        import subprocess
        import os
        
        if os.name == 'nt':
            subprocess.Popen(["python", __file__, "--server"])
            subprocess.Popen(["python", __file__, "--client"])
      
        else:
            subprocess.Popen(["python3", __file__, "--server"])
            subprocess.Popen(["python3", __file__, "--client"])
    else:
        print("Opção inválida")