aprovadas = []
caixas_aprovadas = [ [] ]
reprovadas = []
caixas_reprovadas = [ [] ]
motivos_reprovacao = []

while True:
    print('=== SISTEMA DE PECAS ===')

    print('1 - Cadastrar nova peca')
    print('2 - Ver aprovadas')
    print('3 - Ver reprovadas')
    print('4 - Remover peca')
    print('5 - Listar caixas fechadas')
    print('6 - Gerar relatorio')
    print('7 - Sair')

    opcao = input('Escolha uma opcao: ')

    if opcao == '1':
        while True:
            id_peca = input('Digite o ID da peca: ')
            peso = float(input('Digite o peso: '))
            cor = input('Digite a cor: ').lower()
            comprimento = float (input('Digite o comprimento: '))
            
            #validacao
            if 95 <= peso <= 105 and (cor == 'azul' or cor == 'verde') and 10 <= comprimento <=20:
                print('Peca APROVADA')
                aprovadas.append(id_peca)

                caixas_aprovadas[-1].append(id_peca)

                if  len(caixas_aprovadas[-1]) == 10:
                    caixas_aprovadas.append([])
                 
            else:
                motivo = ''

                if not(95 <= peso <= 105):
                     motivo = 'Peso fora do padrao'
                elif not(cor == 'azul' or cor == 'verde'):
                    motivo = 'Cor invalida'
                elif not(10 <= comprimento <= 20):
                    motivo = 'Comprimento fora do padrao'
                
                print('Peca REPROVADA - ', motivo)

                reprovadas.append(id_peca)
                motivos_reprovacao.append(motivo)

                caixas_reprovadas[-1].append(id_peca)

                if len(caixas_reprovadas[-1]) == 10:
                    caixas_reprovadas.append([])

            continuar = input('Deseja cadastrar uma nova peca? (s/n): ').lower()

            if continuar == 'n':
                break        
     
    elif opcao == '2':
        print("Pecas aprovadas: ", aprovadas)
        print("Caixas aprovadas:")

        for i, caixa in enumerate(caixas_aprovadas, start=1):
            print(f"Caixa {i}: {caixa}")

    elif opcao == '3':
        print('Pecas reprovadas: ', reprovadas)
        print('Caixas reprovadas: ')

        for i, caixa in enumerate(caixas_reprovadas, start=1):
            print(f'Caixa {i}: {caixa}')


    elif opcao == '4':
        id_remover = input('Digite o ID da peca que deseja remover: ')

        if id_remover in aprovadas:
            aprovadas.remove(id_remover)

            for caixa in caixas_aprovadas:
                if id_remover in caixa:
                    caixa.remove(id_remover)

            caixas_aprovadas = [caixa for caixa in caixas_aprovadas if len(caixa)>0]

            print('Peca removida das aprovadas')
            
        elif id_remover in reprovadas:
            index = reprovadas.index(id_remover)
        
            reprovadas.pop(index)
            motivos_reprovacao.pop(index)

            for caixa in caixas_reprovadas:
                if id_remover in caixa:
                    caixa.remove(id_remover)

            caixas_reprovadas = [caixa for caixa in caixas_reprovadas if len(caixa)>0]

            print('Peca removida das reprovadas')

        else:
            print('Peca nao encontrada')

    elif opcao == '5':
        print('Caixas fechadas: ')

        encontrou = False

        for i, caixa in enumerate(caixas_aprovadas, start=1):
            if len(caixa) == 10:
                print(f'Caixa {i}: {caixa}')
                encontrou = True

        if not encontrou:
            print('Nenhuma caixa fechada ainda')

    elif opcao == '6':
        print('=== RELATORIO FINAL ===')

        print('Total aprovadas:', len(aprovadas))
        print('Total reprovadas:', len(reprovadas))

        caixas_validas = [caixa for caixa in caixas_aprovadas if len(caixa) > 0]

        print('Quantidade de caixas:', len(caixas_validas))
        print('Total de caixas reprovadas:', len([c for c in caixas_reprovadas if len(c) > 0]))

        print('Motivos de reprovacao:')

        for motivo in set(motivos_reprovacao):
            print(motivo, ':', motivos_reprovacao.count(motivo))
       


    elif opcao == '7':
        print('Sair')
        break

    else:
        print('Opcao invalida, digite novamente: ')

        
print('Aprovadas:', aprovadas)
print('Reprovadas:', reprovadas)


