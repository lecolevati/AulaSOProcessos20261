def main():
    vetor: str = []
    entrada: str = ''
    valor: float = 0.0
    desc: float = 0.0

    entrada = input('Digite uma frase: ')
    # vetor = entrada.split(' ')
    vetor = entrada.split(';')
    valor = float(vetor[2])
    desc = 0.9 * valor
    print('Valor com desconto = R$',desc)

    print(vetor)
if __name__ == '__main__':
    main()