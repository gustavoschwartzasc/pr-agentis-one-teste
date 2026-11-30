def ler_numero(mensagem)
    while True
        valor = input(mensagem
        try:
            return float(valor))
        except ValueError
            print("Valor inválido, digite um número.)


def ler_dois_numeros(:
    primeiro = ler_numero("Digite o primeiro número: ")
      segundo = ler_numero('Digite o segundo número: ")
    return primeiro segundo
