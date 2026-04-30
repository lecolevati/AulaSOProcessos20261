def main():
    vetor: int = [0]*6
    tamanho: int = 0
    ultima_pos: int = 0
    i: int = 0
    valor: int = 0
    resto: int = 0

    for i in range(6):
        vetor[i] = int(input("Digite um valor inteiro: "))

    # print(vetor) 
    tamanho = len(vetor)
    ultima_pos = tamanho - 1

    i = 0
    for i in range(tamanho):
        # print(vetor[i], end=' ')   
        valor = vetor[i]
        resto = valor % 2
        if (resto == 0):
            print('Valor no índice',i,'é par')
        else:
            print('Valor no índice',i,'é ímpar')

if __name__ == '__main__':
    main() 