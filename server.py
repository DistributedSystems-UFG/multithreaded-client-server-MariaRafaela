from socket import *
from constCS import *
import threading

def handle_client(conn, addr):
    #Thread para cada requisição recebida
    thread_name = threading.current_thread().name
    try:
        data = conn.recv(1024)
        if not data:
            return

        msg = bytes.decode(data).strip()
        strings = msg.split()

        if len(strings) < 3:
            resultado = "Não identificado. Forneça uma operação (sum, sub ou mul) no formato: <operação> <n1> <n2>"
        else:
            operacao = strings[0]
            try:
                x = float(strings[1])
                y = float(strings[2])
                if operacao == "sum": resultado = x + y
                elif operacao == "sub": resultado = x - y
                elif operacao == "mul": resultado = x * y
                #para o caso de operação diferente de sum, sub e mul
                else: resultado = "Não identificado. Forneça uma operação (sum, sub ou mul) no formato: <operação> <n1> <n2>"
            except ValueError:
                #para o caso de <n1> e/ou <n2> não serem números
                resultado = "Erro: n1 e n2 devem ser números."

        #print(f"[{thread_name}] {addr} | {msg} => {resultado}")
        conn.send(str(resultado).encode())
    finally:
        conn.close()
        print(f"[{thread_name}] Conexão encerrada: {addr}")

def main():
    s = socket(AF_INET, SOCK_STREAM)
    s.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    s.bind(('0.0.0.0', PORT))
    s.listen(100)
    s.settimeout(2.0)  # libera o accept() a cada 1s para checar Ctrl+C

    print(f"Servidor aguardando conexões na porta {PORT}...")

    thread_count = 0
    try:
        while True:
            try:
                conn, addr = s.accept()
            except timeout:
                continue  # nenhuma conexão no intervalo, volta a aguardar
            thread_count += 1
            t = threading.Thread(
                target=handle_client,
                args=(conn, addr),
                name=f"ClientThread-{thread_count}",
                daemon=True,
            )
            t.start()
            print(f"Nova thread iniciada: {t.name} para {addr}  |  Threads ativas: {threading.active_count() - 1}")
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        s.close()

if __name__ == "__main__":
    main()
