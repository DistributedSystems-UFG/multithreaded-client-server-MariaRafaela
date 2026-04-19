from socket import *
from constCS import *
import threading
import random
import time

# ── Configurações do gerador ──────────────────────────────────────────────────
NUM_REQUISICOES = 100        # quantidade de requisições automáticas
DELAY_ENTRE_ENVIOS = 0.1   # segundos entre cada disparo (simula chegadas quase-simultâneas)
OPERACOES = ["sum", "sub", "mul"]

tempo_total = 0

# Protege o print de saídas misturadas entre threads
print_lock = threading.Lock()

def gerar_requisicao():
    #Gera uma requisição aleatória no formato '<op> <n1> <n2>'.
    op = random.choice(OPERACOES)
    n1 = round(random.uniform(-100, 100), 2)
    n2 = round(random.uniform(-100, 100), 2)
    return f"{op} {n1} {n2}"

def enviar_requisicao(req_id, msg):
    #Cada chamada roda em sua própria thread.
    #Abre uma conexão dedicada, envia a mensagem e imprime a resposta.
    global tempo_total
    thread_name = threading.current_thread().name
    try:
        start = time.perf_counter()
        s = socket(AF_INET, SOCK_STREAM)
        s.connect((HOST, PORT))
        s.send(msg.encode())
        resposta = s.recv(1024).decode()
        end = time.perf_counter()
        tempo_reposta = end - start
        tempo_total += tempo_reposta
        with print_lock:
            print(f"[{thread_name}] Req #{req_id:02d}   | Duração: {(tempo_reposta*1000):.3f} ms  |{msg!r:28s} => {resposta}")
        s.close()
    except Exception as e:
        with print_lock:
            print(f"[{thread_name}] Req #{req_id:02d} ERRO: {e}")
    

def modo_automatico():
    global tempo_total
    #Dispara NUM_REQUISICOES threads em paralelo com dados aleatórios.
    print(f"\n=== Modo automático: {NUM_REQUISICOES} requisições em paralelo ===\n")
    threads = []
    tempo_total = 0
    for i in range(1, NUM_REQUISICOES + 1):
        msg = gerar_requisicao()
        t = threading.Thread(
            target=enviar_requisicao,
            args=(i, msg),
            name=f"ReqThread-{i}",
            daemon=True,
        )
        threads.append(t)
        t.start()
        #time.sleep(DELAY_ENTRE_ENVIOS)   # pequena janela para observar paralelismo

    for t in threads:
        t.join()   # aguarda todas terminarem
    print(f"Tempo total: {(tempo_total*1000)} Tempo médio: {tempo_total*1000/NUM_REQUISICOES}")
    print("\n=== Todas as requisições concluídas ===\n")

def modo_manual():
    #Permite ao usuário digitar requisições manualmente (thread por envio).
    print("\nModo manual. Formato: <operacao> <n1> <n2>  |  'fim' para sair\n")
    req_id = 0
    while True:
        msg = input("> ").strip()
        if msg.lower() == "fim":
            break
        req_id += 1
        t = threading.Thread(
            target=enviar_requisicao,
            args=(req_id, msg),
            name=f"ManualThread-{req_id}",
            daemon=True,
        )
        t.start()
        t.join()  # espera resposta antes do próximo prompt

if __name__ == "__main__":
    print("Escolha o modo:")
    print("  1- Automático (gerador aleatório + paralelo)")
    print("  2- Manual (fornecer entrada)")
    escolha = input("> ").strip()

    if escolha == "1":
        modo_automatico()
    else:
        modo_manual()
