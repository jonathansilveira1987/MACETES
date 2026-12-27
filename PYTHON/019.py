def analisar_valores(valores: list[float]) -> dict[str, float]:
    if not valores:
        raise ValueError("A lista de valores não pode estar vazia.")

    total = sum(valores)
    media = total / len(valores)
    return {
        "quantidade": float(len(valores)),
        "soma": total,
        "media": media,
        "minimo": min(valores),
        "maximo": max(valores),
    }


def main() -> None:
    entrada = input("Digite números separados por espaço (ex.: 10 20.5 30): ")
    try:
        numeros = [float(item.replace(",", ".")) for item in entrada.split()]
        resultado = analisar_valores(numeros)
    except ValueError as erro:
        print(f"Erro: {erro}")
        return

    print(f"Quantidade: {int(resultado['quantidade'])}")
    print(f"Soma: {resultado['soma']:.2f}")
    print(f"Média: {resultado['media']:.2f}")
    print(f"Mínimo: {resultado['minimo']:.2f}")
    print(f"Máximo: {resultado['maximo']:.2f}")


if __name__ == "__main__":
    main()