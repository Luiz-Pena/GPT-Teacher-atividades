import main
import Bananas

def maisBananas():
    quantidade = int(input("Quantas bananas voce quer comprar? "))
    especie = input("Qual a especie da banana (nanica, prata, maça, ouro)? ")
    personalidade = input("Qual a personalidade da banana (doce, azeda, madura, verde)? ")
    
    vitima = Bananas.Banana(quantidade=quantidade, especie=especie, personalidade=personalidade)
    
    main.adicionarBanana(vitima)
        
def exibirBananas():
    bananas = main.listarBananas()

    if bananas == []:
        print("Nao existem bananas.")
        return

    for i, banana in enumerate(bananas):
        print(f"{i}: {banana.quantidade} - {banana.especie} - {banana.personalidade} - {banana.comunicar()}")

def assasinarBanana():
    exibirBananas()

    index = int(input("Qual o indice da banana que voce quer comer? "))
    
    if index < 0 or index >= len(main.listarBananas()):
        print("Nao existe esta banananananananana.")
        return
    
    main.comerBanana(index)

    bananas = main.listarBananas()

    if bananas == []:
        print("Nao ha testemunhas de seus crimes contras as bananas.")
        
    elif bananas.length() == 1:
        print("A unica banana restante teme seu destino.")

    else:
        print("As bananas restantes olham horrorizadas")    
     
def editarBanana():
    exibirBananas()

    index = int(input("Qual o indice da banana que voce quer editar? "))
    
    if index < 0 or index >= len(main.listarBananas()):
        print(f"Nao falamos sobre a banana {index}.")
        return
    
    atributo = input("Qual atributo voce quer editar (quantidade, especie, personalidade)? ")

    match atributo:
        case "quantidade":
            nova_quantidade = int(input("Qual a nova quantidade? "))
            main.atualizarBanana(index, nova_quantidade=nova_quantidade)
        case "especie":
            nova_especie = input("Qual a nova especie? ")
            main.atualizarBanana(index, nova_especie=nova_especie)
        case "personalidade":
            nova_personalidade = input("Qual a nova personalidade? ")
            main.atualizarBanana(index, nova_personalidade=nova_personalidade)
        case _:
            print("Atributo invalido.")
            return
    
while True:
    print("-----")
    print("1 - Comprar Banana")
    print("2 - Listar Bananas")
    print("3 - Comer Banana")
    print("4 - Editar Banana")
    print("5 - Nao quero saber de bananas")

    escolha = input("Escolha uma opcao: ")
    match escolha:
        case "1":
            maisBananas()
        case "2":
            exibirBananas()
        case "3":
            assasinarBanana()
        case "4":
            editarBanana()
        case "5":
            break
        case _:
            print("Opcao invalida. Tente novamente.")      