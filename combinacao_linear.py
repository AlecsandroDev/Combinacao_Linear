def combinacao_linear(*args):
  texto = ""

  v1 = args[0] #(2,6)
  v2 = args[1] #(1,3)
  v = args[2] #(3,7)

  list_vetores = [v1, v2, v]
  equacao = []


  texto += f"Vetores:\n"
  texto += f" -> Vetor 1 = ({(list_vetores[0][0])},{(list_vetores[0][1])})\n"
  texto += f" -> Vetor 2 = ({(list_vetores[1][0])},{(list_vetores[1][1])})\n"
  texto += f" -> Vetor de Comparação = ({(list_vetores[2][0])},{(list_vetores[2][1])})\n\n"

  texto += f"Fórmula para Combinação Linear:\nv = x.v1 + y.2\n"
  texto += f"({(list_vetores[2][0])},{(list_vetores[2][1])}) = x.({(list_vetores[0][0])},{(list_vetores[0][1])}) + y.({(list_vetores[1][0])},{(list_vetores[1][1])})\n\n"

  equacao.append([int((list_vetores[0][0])), int(list_vetores[1][0]), int(list_vetores[2][0])])
  equacao.append([int(list_vetores[0][1]), int(list_vetores[1][1]), int(list_vetores[2][1])])
  
  texto += f"Equação ao aplicar a fórmula:\n"
  texto += f"{int((list_vetores[0][0]))}x + {int(list_vetores[1][0])}y = {int(list_vetores[2][0])}\n" if list_vetores[1][0] >= 0 else f"{int((list_vetores[0][0]))}x {int(list_vetores[1][0])}y = {int(list_vetores[2][0])}\n"
  texto += f"{int((list_vetores[0][1]))}x + {int(list_vetores[1][1])}y = {int(list_vetores[2][1])}\n\n" if list_vetores[1][1] >= 0 else f"{int((list_vetores[0][1]))}x {int(list_vetores[1][1])}y = {int(list_vetores[2][1])}\n\n"

  texto += f"Resolução por método de Gauss: \n"
  
  pivo = list_vetores[0][1] / list_vetores[0][0]

  for i, element in enumerate(equacao[0]):
    equacao[1][i] -= equacao[0][i] * pivo
  
  texto += f"{int((equacao[0][0]))}x + {int(equacao[0][1])}y = {int(equacao[0][2])}\n" if equacao[0][1] >= 0 else f"{int((equacao[0][0]))}x {int(equacao[0][1])}y = {int(equacao[1][2])}\n"
  texto += f"{int((equacao[1][0]))}x + {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n" if equacao[1][1] >= 0 else f"{int((equacao[1][1]))}x {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n"

  if equacao[1] == [0,0,0]:
    texto += f"É combinação linear\nSPI 'Sistema Possível Determinado', pois o sistema a seguir foi totalmente anulado -> "
    texto += f"{int((equacao[0][1]))}x + {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n" if equacao[1][1] >= 0 else f"{int((equacao[0][1]))}x {int(equacao[1][2])}y = {int(equacao[1][2])}\n\n"
  elif (equacao[1][0] == 0) and (equacao[1][1] == 0) and (equacao[1][2] != 0):
    texto += f"Não é combinação linear\nSI 'Sistema Impossível', pois a equação não é possível -> "
    texto += f"{int((equacao[0][1]))}x + {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n" if equacao[1][1] >= 0 else f"{int((equacao[0][1]))}x {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n"
  else:
    texto += f" É combinação linear\nSPD 'Sistema Possível Determinado', pois o sistema teve uma das variaveis anualada -> "
    texto += f"{int((equacao[0][1]))}x + {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n" if equacao[1][1] >= 0 else f"{int((equacao[0][1]))}x {int(equacao[1][1])}y = {int(equacao[1][2])}\n\n"

  return texto
