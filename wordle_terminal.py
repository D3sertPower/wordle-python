import random
with open('br-sem-acentos.txt', 'r') as arquivo:
    listaDePalavrasCuradas = [p.strip() for p in arquivo if len(p.strip()) == 5]
def roundNovo():
    global listaDePalavrasCuradas
    qntdPalavras = len(listaDePalavrasCuradas)
    puxarElemento = random.randint(0, qntdPalavras - 1)
    elemento = listaDePalavrasCuradas[puxarElemento]
    palavraAtual = str(elemento).lower()
    while True:
        advinha = input('Qual é a palavra? \n').lower()
        if advinha not in listaDePalavrasCuradas:
            print('Escolha uma palavra válida, de exatamente 5 letras.')
            continue
        if advinha == palavraAtual:
            print('Parabéns você acertou a palavra.')
            acao = input("Você deseja continuar ou parar? \n")
            if "continu" in acao.lower():
                roundNovo()
            break
        if not advinha == palavraAtual and not advinha == None:
            checker = 0
            print('Vamos ver se você acertou alguma letra.')
            resultado_ordem = []
            for i in range(5):
                if advinha[i] == palavraAtual[i]:
                    resultado_ordem.append(advinha[i])
                    checker = 1
                elif advinha[i] in palavraAtual:
                    resultado_ordem.append("$")
                    checker = 1
                else:
                    resultado_ordem.append("*")
            if checker == 1:
                print('Resultado da tentativa:')
                print(" ".join(resultado_ordem))
            else:
                print('Você não acertou nenhuma letra.')
roundNovo()