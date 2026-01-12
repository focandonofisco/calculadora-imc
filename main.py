# Calculadora de IMC Simples
# Desenvolvido para o Projeto Integrador - Gran Faculdade

def calcular_imc():
    print("--- Bem-vindo à Calculadora de IMC ---")
    
    try:
        # Pergunta os dados ao usuário
        peso = float(input("Digite seu peso em kg (ex: 70.5): "))
        altura = float(input("Digite sua altura em metros (ex: 1.75): "))
        
        # Realiza o cálculo
        imc = peso / (altura ** 2)
        
        # Exibe o resultado
        print(f"\nSeu IMC é: {imc:.2f}")
        
        # Classificação básica
        if imc < 18.5:
            print("Classificação: Abaixo do peso")
        elif 18.5 <= imc < 24.9:
            print("Classificação: Peso normal")
        elif 25 <= imc < 29.9:
            print("Classificação: Sobrepeso")
        else:
            print("Classificação: Obesidade")
            
    except ValueError:
        print("Erro: Por favor, digite apenas números (use ponto para separar decimais).")

# Executa o programa
if __name__ == "__main__":
    calcular_imc()
