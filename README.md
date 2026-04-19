Servidor: dispara uma nova thread para cada conexão recebida, permitindo atender múltiplos clientes simultaneamente sem bloquear o loop principal.
Cliente: cada requisição é enviada por uma thread independente, permitindo múltiplas requisições em paralelo. Há uma limitação de número de conexões simultâneas ao servidor para evitar saturação.

Há opção de geração automática (paralelo) ou modo manual. No modo manual o formato de entrada é <operacao> <n1> <n2>. As operações disponíveis são soma, subtração e multiplicação (sum, sub e mul).

Em client.py, os parâmetros NUM_REQUISICOES (quantidade de requisições no modo automático) e MAX_CONEXOES_SIMULTANEAS (limite de conexões abertas simultaneamente) são configuráveis.

Para encerrar o servidor, pressione Ctrl+C.
