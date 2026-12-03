# AVA1_PDA_UVA_Pratica1
Prática 1 da atividade acadêmica de programação de aplicações de alto desempenho

# Comparação de Execução: Sequencial vs. Concorrente com Threads em Python

Este projeto demonstra na prática a diferença de desempenho entre a **execução sequencial** e a **execução concorrente utilizando threads** (`threading`) para tarefas limitadas por Entrada/Saída (I/O-bound) em Python.

## 📋 Sobre o Código

O script simula três operações típicas de espera (como consultas a sensores, bancos de dados e envios de rede) usando `time.sleep()`:

1. **Consulta ao sensor:** 2.0 segundos
2. **Leitura do banco de dados:** 1.0 segundo
3. **Envio do relatório:** 3.5 segundos

### Modos de Execução Implementados

* **Execução Sequencial (`executar_sequencial`):** Roda uma tarefa por vez na `MainThread`. O tempo total corresponde à soma de todas as tarefas (**~6,5 segundos**).
* **Execução com Threads (`executar_com_threads`):** Cria, inicia e aguarda múltiplas threads simultaneamente (`Thread-1`, `Thread-2`, `Thread-3`). Como as esperas ocorrem em paralelo, o tempo total se aproxima apenas da duração da tarefa mais longa (**~3,5 segundos**).

## 🧠 Conceitos Abordados

* Criação e gerenciamento de threads com o módulo nativo `threading` (`Thread`, `start()`, `join()`).
* Prevenção de condições de corrida (*race conditions*) através da pré-alocação de lista por índice exclusivo.
* Medição de tempo de alta precisão com `time.perf_counter()`.
* Comportamento de tarefas *I/O-bound* em Python.

## 🚀 Como Executar

### Pré-requisitos
* **Python 3.x** instalado (nenhuma biblioteca externa é necessária, pois utiliza apenas módulos nativos: `threading` e `time`).

### Passo a passo
1. Clone este repositório ou baixe o arquivo `.py`.
2. Abra o terminal na pasta do projeto e execute:

```bash
python nome_do_seu_arquivo.py
```

*(Nota: Certifique-se de incluir a chamada `if __name__ == "__main__": main()` e a execução de `executar_com_threads()` na função `main()` para visualizar ambas as práticas no terminal).*

## 📊 Saída Esperada

```text
=== PRÁTICA 1: EXECUÇÃO SEQUENCIAL ===
[MainThread] Iniciou: Consulta ao sensor (2.0 s)
[MainThread] Finalizou: Consulta ao sensor
[MainThread] Iniciou: Leitura do banco de dados (1.0 s)
[MainThread] Finalizou: Leitura do banco de dados
[MainThread] Iniciou: Envio do relatório (3.5 s)
[MainThread] Finalizou: Envio do relatório
Tempo sequencial: 6.50 s
Resultados: ['Consulta ao sensor: concluída', 'Leitura do banco de dados: concluída', 'Envio do relatório: concluída']
```
