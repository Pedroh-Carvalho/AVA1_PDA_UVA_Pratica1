import threading  # Módulo padrão para criar e gerenciar threads em Python.
import time       # Usado para medir tempo de execução e simular esperas com sleep().


TAREFAS = [
    ("Consulta ao sensor", 2.0),
    ("Leitura do banco de dados", 1.0),
    ("Envio do relatório", 3.5),
]


def executar_tarefa(indice, nome, duracao, resultados):
    """Simula uma E/S e grava sua resposta em uma posição exclusiva da lista."""
    # Descobre o nome da thread atual (ex.: "Thread-1" ou "MainThread" no modo sequencial).
    thread = threading.current_thread().name
    # flush=True força a saída aparecer imediatamente no terminal, sem esperar o buffer encher.
    print(f"[{thread}] Iniciou: {nome} ({duracao:.1f} s)", flush=True)

    # Simula uma operação de Entrada/Saída (E/S), como chamada de rede ou consulta a banco,
    # em que a thread fica aguardando em vez de fazer conta pesada na CPU.
    time.sleep(duracao)

    # Cada thread escreve apenas no seu próprio 'indice', evitando disputa pelo mesmo slot.
    resultados[indice] = f"{nome}: concluída"
    print(f"[{thread}] Finalizou: {nome}", flush=True)


def executar_sequencial():
    # Pré-aloca uma lista do tamanho de TAREFAS para manter a ordem original dos resultados.
    resultados = [None] * len(TAREFAS)
    # perf_counter() mede intervalos de tempo com alta precisão para benchmarks/comparações.
    inicio = time.perf_counter()

    # Roda uma tarefa por vez: a próxima só começa depois que a anterior termina.
    for indice, (nome, duracao) in enumerate(TAREFAS):
        executar_tarefa(indice, nome, duracao, resultados)

    # Tempo total será próximo da soma das durações (2.0 + 1.0 + 3.5 = 6.5 s).
    return time.perf_counter() - inicio, resultados


def executar_com_threads():
    resultados = [None] * len(TAREFAS)
    threads = []
    inicio = time.perf_counter()

    # 1. CRIAR: instancia uma Thread para cada tarefa, passando argumentos via 'args'.
    for indice, (nome, duracao) in enumerate(TAREFAS):
        thread = threading.Thread(
            target=executar_tarefa,
            args=(indice, nome, duracao, resultados),
            name=f"Thread-{indice + 1}",
        )
        threads.append(thread)

    # 2. INICIAR todas antes de esperar: permite que as esperas aconteçam ao mesmo tempo.
    for thread in threads:
        thread.start()

    # 3. AGUARDAR todas: bloqueia a thread principal até cada thread terminar seu trabalho.
    # O tempo total tende a acompanhar a tarefa mais longa (~3.5 s), e não a soma (6.5 s).
    for thread in threads:
        thread.join()

    return time.perf_counter() - inicio, resultados


def main():
    print("\n=== PRÁTICA 1: EXECUÇÃO SEQUENCIAL ===")
    tempo_seq, resultado_seq = executar_sequencial()
    print(f"Tempo sequencial: {tempo_seq:.2f} s")
    print("Resultados:", resultado_seq)