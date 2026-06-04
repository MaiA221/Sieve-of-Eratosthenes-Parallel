import numpy as np
import multiprocessing as mp
import time
import tracemalloc
import os
import psutil

primos_base_global = None

def init_worker(pb, cpu_id):
    global primos_base_global
    primos_base_global = pb
    # Cada worker fixado no SEU núcleo específico
    psutil.Process().cpu_affinity([cpu_id])

def gerar_primos_base(limite):
    is_prime = np.ones(limite + 1, dtype=bool)
    is_prime[0:2] = False
    for i in range(2, int(limite**0.5) + 1):
        if is_prime[i]:
            is_prime[i*i::i] = False
    return np.where(is_prime)[0]

def calculo_primo(inicio, fim, cpu_id):
    # Reaplica affinity dentro da função (garante após fork)
    psutil.Process().cpu_affinity([cpu_id])

    tamanho = fim - inicio
    is_prime = np.ones(tamanho, dtype=bool)

    if inicio == 0:
        is_prime[0:2] = False
    elif inicio == 1:
        is_prime[0] = False

    for p in primos_base_global:
        primeiro = max(p*p, ((inicio + p - 1) // p) * p)
        is_prime[primeiro - inicio::p] = False

    return np.where(is_prime)[0] + inicio

if __name__ == '__main__':
    # Verifica se o isolamento do GRUB está ativo
    total_cpus = os.cpu_count()
    print(f"CPUs totais do sistema : {total_cpus}")
    print(f"CPUs visíveis ao processo principal: {psutil.Process().cpu_affinity()}")
    print()

    # Fixa o processo principal nos núcleos reservados ao SO (0 e 1)
    processo_principal = psutil.Process()
    processo_principal.cpu_affinity([0, 1])
    print(f"Processo principal fixado em: {processo_principal.cpu_affinity()}")
    print()

    n = 50_000_000
    limite = int(n**0.5) + 1
    primos_base = gerar_primos_base(limite)

    # Núcleos isolados via GRUB — exclusivos para os workers
    nucleos_workers = [2, 3, 4, 5, 6, 7]

    for num_nucleos in [1, 2, 4, 6]:
        nucleos_selecionados = nucleos_workers[:num_nucleos]

        tamanho = n // num_nucleos
        intervalos = [
            (i * tamanho, (i + 1) * tamanho if i != num_nucleos - 1 else n)
            for i in range(num_nucleos)
        ]

        # Cada segmento recebe seu núcleo dedicado
        args = [
            (inicio, fim, cpu)
            for (inicio, fim), cpu in zip(intervalos, nucleos_selecionados)
        ]

        # O initializer já faz a fixação inicial do worker
        pool = mp.Pool(
            processes=num_nucleos,
            initializer=init_worker,
            initargs=(primos_base, nucleos_selecionados[0])
        )

        tracemalloc.start()
        t0 = time.perf_counter()

        resultados = pool.starmap(calculo_primo, args)
        primos = np.concatenate(resultados)

        elapsed = time.perf_counter() - t0
        mem_current, mem_peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        pool.close()
        pool.join()

        print(f"Núcleos usados     : {nucleos_selecionados}")
        print(f"Teste com {num_nucleos} núcleos:")
        print(f"Primos encontrados : {len(primos):,}")
        print(f"Tempo de execução  : {elapsed:.4f} s")
        print(f"Throughput         : {len(primos)/elapsed:,.0f} primos/s")
        print(f"Memória pico       : {mem_peak / 1024**2:.1f} MB")
        print(f"Maior primo        : {primos[-1]:,}")
        print()