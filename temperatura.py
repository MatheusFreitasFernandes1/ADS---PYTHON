import sys
import random

def dados_gerar_sensor(x):
    dados_sensor = [round(random.uniform(1.0,35.0),1) for _ in range(x)]
    return (dados_sensor)


def main():
    print("_______________TEMPERATURA_______________")
    quantidade_leitura = int(input("quantas leituras? "))
    dados = dados_gerar_sensor(quantidade_leitura)
    print(f"quantidade de leituras geradas: {len(dados)}")

    for i, temperatura in enumerate(dados[:quantidade_leitura]):
        if temperatura <= 15:
            UMD = " frio"
        elif temperatura <= 29:
            UMD = " agradavel"
        else:
            UMD = " quente"
        print(f"Leitura {i+1}: {temperatura}C°{UMD} ")
        print("-----------------------------------------")

if __name__ == "__main__":
    main()