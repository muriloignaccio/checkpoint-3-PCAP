temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
]

maior_quantidade = 0
sala_maior_risco = 0

for i in range(len(temperaturas)):
    numero_sala = i + 1
    sala = temperaturas[i]
    numero_temperaturas = len(sala)

    soma = 0
    quantidade_critico = 0

    for temperatura in sala:
        if (temperatura >= 33):
            quantidade_critico += 1
        soma += temperatura

    media = soma / numero_temperaturas

    print(f"Sala {numero_sala}")
    print(f"Média: {media}")
    print(f"Registros críticos: {quantidade_critico}")
    print()

    if (maior_quantidade < quantidade_critico):
        maior_quantidade = quantidade_critico
        sala_maior_risco = numero_sala

print(f"Sala com maior risco: Sala {sala_maior_risco}")


