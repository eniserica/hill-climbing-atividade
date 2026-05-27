import random

tamanho = random.randint(15, 30)
terreno = [random.randint(0, 100) for _ in range(tamanho)]

posicao_atual = random.randint(0, tamanho - 1)

print("=" * 60)
print("TERRENO GERADO:")
print(terreno)
print("=" * 60)

print(f"Posição inicial do agente: {posicao_atual}")
print(f"Altitude inicial: {terreno[posicao_atual]}")
print("=" * 60)

#Hill Climbing
passo = 1

while True:
    valor_atual = terreno[posicao_atual]

    esquerda = posicao_atual - 1 if posicao_atual > 0 else None
    direita = posicao_atual + 1 if posicao_atual < tamanho - 1 else None

    valor_esquerda = terreno[esquerda] if esquerda is not None else -1
    valor_direita = terreno[direita] if direita is not None else -1

    print("PASSO ", passo)
    print("Posição atual: ", posicao_atual)
    print("Altitude atual: ", valor_atual)

    if valor_esquerda > valor_atual or valor_direita > valor_atual:

        if valor_esquerda >= valor_direita:
            print(f"Subiu para a ESQUERDA "
                  f"(posição {esquerda}, altitude {valor_esquerda})")
            posicao_atual = esquerda
        else:
            print(f"Subiu para a DIREITA "
                  f"(posição {direita}, altitude {valor_direita})")
            posicao_atual = direita

    else:
        print("Nenhum vizinho possui valor maior.")
        print("ÓTIMO LOCAL ENCONTRADO!")
        break

    passo += 1
    
valor_encontrado = terreno[posicao_atual]
melhor_global = max(terreno)
posicao_global = terreno.index(melhor_global)

print("\n" + "=" * 60)
print("RESULTADO FINAL")
print("=" * 60)

print(f"Posição final do agente: {posicao_atual}")
print(f"Valor encontrado: {valor_encontrado}")

print("Ótimo global do terreno: ")
print("Posição: ", posicao_global)
print("Valor máximo real: ", melhor_global)

if valor_encontrado == melhor_global:
    print("O agente encontrou o otimo global!")
else:
    print("O agente ficou preso em um otimo local")