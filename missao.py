# MISSAO

nome_missao = "Space Guardian Alpha"
nome_equipe = "RM: 570374ENEJOTA"

dados_missao = [
    [24, 92, 88, 96, 90],
    [27, 80, 72, 94, 85],
    [31, 65, 58, 91, 70],
    [36, 42, 38, 87, 55],
    [39, 28, 19, 78, 35],
    [34, 55, 32, 82, 50]
]

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional"
]


def analisar_temperatura(valor):
    if valor < 18:
        return "ATENÇÃO", 1
    elif valor <= 30:
        return "NORMAL", 0
    elif valor <= 35:
        return "ATENÇÃO", 1
    else:
        return "CRÍTICO", 2


def analisar_comunicacao(valor):
    if valor < 30:
        return "CRÍTICO", 2
    elif valor < 60:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0


def analisar_bateria(valor):
    if valor < 20:
        return "CRÍTICO", 2
    elif valor < 50:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0


def analisar_oxigenio(valor):
    if valor < 80:
        return "CRÍTICO", 2
    elif valor < 90:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0


def analisar_estabilidade(valor):
    if valor < 40:
        return "CRÍTICO", 2
    elif valor < 70:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0


def classificar_ciclo(risco):
    if risco <= 2:
        return "MISSÃO ESTÁVEL"
    elif risco <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"


def gerar_recomendacao(risco):
    if risco <= 2:
        return "Manter operacao normal e continuar monitoramento."
    elif risco <= 5:
        return "Monitorar sistemas em atencao e preparar plano de contingencia."
    else:
        return "Ativar modo de seguranca e priorizar sistemas criticos."

riscos_ciclos = []
pontuacao_areas = [0, 0, 0, 0, 0]

print("=" * 60)
print("MISSION CONTROL AI")
print("=" * 60)
print("Missão:", nome_missao)
print("Equipe:", nome_equipe)
print("Quantidade de ciclos:", len(dados_missao))
print("=" * 60)

for indice, ciclo in enumerate(dados_missao, start=1):

    temperatura = ciclo[0]
    comunicacao = ciclo[1]
    bateria = ciclo[2]
    oxigenio = ciclo[3]
    estabilidade = ciclo[4]

    status_temp, risco_temp = analisar_temperatura(temperatura)
    status_com, risco_com = analisar_comunicacao(comunicacao)
    status_bat, risco_bat = analisar_bateria(bateria)
    status_oxi, risco_oxi = analisar_oxigenio(oxigenio)
    status_est, risco_est = analisar_estabilidade(estabilidade)

    risco_total = (
        risco_temp +
        risco_com +
        risco_bat +
        risco_oxi +
        risco_est
    )

    riscos_ciclos.append(risco_total)

    pontuacao_areas[0] += risco_temp
    pontuacao_areas[1] += risco_com
    pontuacao_areas[2] += risco_bat
    pontuacao_areas[3] += risco_oxi
    pontuacao_areas[4] += risco_est

    classificacao = classificar_ciclo(risco_total)

    print(f"\nCICLO {indice}")
    print("-" * 40)
    print(f"Temperatura: {temperatura}°C - {status_temp}")
    print(f"Comunicação: {comunicacao}% - {status_com}")
    print(f"Bateria: {bateria}% - {status_bat}")
    print(f"Oxigênio: {oxigenio}% - {status_oxi}")
    print(f"Estabilidade: {estabilidade}% - {status_est}")
    print(f"Risco total: {risco_total}")
    print(f"Classificação: {classificacao}")
    print("Recomendacao:", gerar_recomendacao(risco_total))

#RELATORIO FINAL
media_temperatura = sum(c[0] for c in dados_missao) / len(dados_missao)
media_comunicacao = sum(c[1] for c in dados_missao) / len(dados_missao)
media_bateria = sum(c[2] for c in dados_missao) / len(dados_missao)
media_oxigenio = sum(c[3] for c in dados_missao) / len(dados_missao)
media_estabilidade = sum(c[4] for c in dados_missao) / len(dados_missao)

ciclo_mais_critico = riscos_ciclos.index(max(riscos_ciclos)) + 1
maior_risco = max(riscos_ciclos)

#tendencia da missao
if riscos_ciclos[-1] > riscos_ciclos[0]:
    tendencia = "A missão apresentou tendência de piora."
elif riscos_ciclos[-1] < riscos_ciclos[0]:
    tendencia = "A missão apresentou tendência de melhora."
else:
    tendencia = "A missão permaneceu estável."

#area mais afetada
indice_area = pontuacao_areas.index(max(pontuacao_areas))
area_mais_afetada = areas_monitoradas[indice_area]

#ciclos criticos
ciclos_criticos = 0
for risco in riscos_ciclos:
    if risco >= 6:
        ciclos_criticos += 1

#risco medio
risco_medio = sum(riscos_ciclos) / len(riscos_ciclos)

print("\n")
print("=" * 60)
print("RELATÓRIO FINAL DA MISSÃO")
print("=" * 60)

print("Missão:", nome_missao)
print("Equipe:", nome_equipe)

print(f"Média de temperatura: {media_temperatura:.2f}°C")
print(f"Média de comunicação: {media_comunicacao:.2f}%")
print(f"Média de bateria: {media_bateria:.2f}%")
print(f"Média de oxigênio: {media_oxigenio:.2f}%")
print(f"Média de estabilidade: {media_estabilidade:.2f}%")

print(f"Ciclo mais crítico: {ciclo_mais_critico}")
print(f"Maior risco registrado: {maior_risco}")
print(f"Risco médio da missão: {risco_medio:.2f}")
print(f"Quantidade de ciclos críticos: {ciclos_criticos}")

print("\nTendência da missão:")
print(tendencia)

print("\nPontuação acumulada por área:")
for i in range(len(areas_monitoradas)):
    print(f"{areas_monitoradas[i]}: {pontuacao_areas[i]} pontos")

print("\nÁrea mais afetada:")
print(area_mais_afetada)

print("\nClassificação Final:")
print(classificar_ciclo(round(risco_medio)))