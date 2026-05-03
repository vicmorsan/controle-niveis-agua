# IMPORTAÇÃO E INICIALIZAÇÃO DA BIBLIOTECA
from colorama import init, Fore, Style
init()

# LISTA DE NÍVEIS DO RESERVATÓRIO
mensagens = [
    "Muito Baixo (Crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito Alto (Alerta)"
]

# COMANDO DAS CORES
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE

# SIMULAÇÃO DO NÍVEL ATUAL DO RESERVATÓRIO
nivel_atual = 5 

cor = definir_cor(nivel_atual)
mensagem = mensagens[nivel_atual - 1]

#ESPAÇO
print()

#MENSAGEM
print("Olá, seja bem vindo ao sistema de monitoramento do reservatório de água.")
print("A Situação atual é:")
print(cor + f"Nível {nivel_atual} - {mensagem}" + Style.RESET_ALL)

#ESPAÇO
print()