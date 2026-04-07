README.md 
# Sistema de Gestão de Peças com Python
## 1.	Funcionamento
O sistema desenvolvido tem como objetivo automatizar o processo de cadastro, validação e organização de peças em uma linha de produção.
O funcionamento inicia com um menu interativo, no qual o usuário pode escolher entre diferentes opções, como cadastrar novas peças, visualizar peças aprovadas e reprovadas, remover peças, listar caixas e gerar relatórios.
Ao cadastrar uma nova peça, o usuário informa os dados necessários: ID, peso, cor e comprimento. O sistema então realiza automaticamente a validação com base em critérios pré-definidos. Caso a peça atenda a todos os requisitos, ela é classificada como “aprovada”; caso contrário, é classificada como “reprovada”, sendo também identificado o motivo da reprovação.
As peças aprovadas e reprovadas são então armazenadas separadamente. Além disso, o sistema organiza as peças aprovadas em caixas com capacidade máxima de 10 unidades, criando automaticamente uma nova caixa quando o limite é atingido.
O sistema também permite a remoção de peças já cadastradas, garantindo a atualização das listas e das caixas. Por fim, é possível gerar um relatório consolidado com informações como quantidade de peças aprovadas, reprovadas, motivos de reprovação e número de caixas utilizadas.
O desenvolvimento desse sistema permitiu aplicar na prática conceitos de lógica de programação e organização de dados.
________________________________________
## 2.	Passo a passo para execução
Para executar o programa, é necessário ter o Python instalado no computador (versão 3 ou superior).
(Caso o Python não esteja instalado, é possível baixá-lo gratuitamente no site oficial: https://www.python.org/)

Logo após, siga os passos listados abaixo:

1. Baixe o arquivo do projeto (sistema_pecas.py) ou clone o repositório do GitHub.
2. Abra o terminal (Prompt de Comando no Windows ou Terminal no Mac/Linux).
3. Navegue até a pasta onde o arquivo está salvo, utilizando o comando "cd".
4. Execute o programa com o seguinte comando: python sistema_pecas.py
5. O sistema será iniciado e exibirá um menu interativo com as opções disponíveis.
6. Digite o número da opção desejada e siga as instruções na tela.
________________________________________
## 3.	Exemplos de entradas e saídas

A seguir, são apresentados exemplos de utilização do sistema:
Exemplo 1 – Peça aprovada
Entrada:
Digite o ID da peca: 001
Digite o peso: 100
Digite a cor: azul
Digite o comprimento: 15
Saída:
Peça APROVADA

Exemplo 2 – Peça reprovada por peso
Entrada:
Digite o ID da peca: 002
Digite o peso: 50
Digite a cor: verde
Digite o comprimento: 15

Saída:
Peça REPROVADA - Peso fora do padrão


Exemplo 3 – Peça reprovada por cor

Entrada:
Digite o ID da peca: 003
Digite o peso: 100
Digite a cor: vermelho
Digite o comprimento: 15

Saída:
Peça REPROVADA - Cor inválida

Exemplo 4 – Relatório final

Saída:
=== RELATORIO FINAL ===
Total aprovadas: 2
Total reprovadas: 2
Quantidade de caixas: 1
Total de caixas reprovadas: 1
Motivos de reprovação:
Peso fora do padrão : 1
Cor inválida : 1

## 4. Tecnologias utilizadas
- Python 3
