# Sieve of Eratosthenes Parallel

Implementação do Crivo de Eratóstenes utilizando multiprocessamento em Python para análise de desempenho em arquiteturas multicore.

## Objetivo

Avaliar o impacto do paralelismo na busca de números primos, comparando diferentes quantidades de núcleos de processamento e analisando métricas como:

- Tempo de execução
- Throughput
- Consumo de memória
- Escalabilidade
- Speedup

## Estrutura do Projeto

### arquitetura_teste_paralelo.py

Versão paralela utilizando:

- multiprocessing.Pool
- Divisão do intervalo em segmentos
- Processamento simultâneo em múltiplos núcleos
- Medição de desempenho

### arquitetura_teste_reservado.py

Versão avançada utilizando:

- CPU Affinity
- Núcleos dedicados para workers
- Isolamento de CPU
- Controle explícito dos recursos do sistema

## Requisitos

```bash
pip install numpy psutil
```

## Execução

```bash
python arquitetura_teste_paralelo.py
```

ou

```bash
python arquitetura_teste_reservado.py
```

## Tecnologias

- Python 3
- NumPy
- Multiprocessing
- Psutil

## Conceitos Estudados

- Paralelismo
- Multiprocessamento
- Afinidade de CPU
- Arquitetura de Computadores
- Crivo de Eratóstenes
- Speedup e Escalabilidade

## Trabalho Acadêmico

Projeto desenvolvido para a disciplina de Arquitetura de Computadores com foco na análise de desempenho de algoritmos paralelos para identificação de números primos. Baseado na proposta descrita no artigo do projeto. 
