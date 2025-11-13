Letras_ord = ['A', 'B', 'C', 'Ç', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'X', 'Z']
# LISTA DE LETRAS QUE SE PODE USAR

#GERADORES

def cria_conjunto(let, occ):
  conj = {}
  letras_vistas = [] # Verificar se nao existe letras duplicadas no tuplo
  if not isinstance(let, tuple) or not isinstance(occ, tuple) or len(let)!=len(occ):
    raise ValueError("cria_conjunto: argumentos inválidos")
  if len(set(let)) != len(let):
    raise ValueError("cria_conjunto: argumentos inválidos")
  for i in range(len(let)):
    if not isinstance(let[i], str) or not (let[i] in Letras_ord) or len(let[i]) != 1 or not isinstance(occ[i], int) or occ[i] <= 0 or let[i] in letras_vistas:
      raise ValueError("cria_conjunto: argumentos inválidos")
    letras_vistas.append(let[i])
    conj[let[i]]= occ[i] # Adição a um dicionario um elemento com a respetiva letra e numero de ocorrências
  return conj

def gera_numero_aleatorio(num):
  if not isinstance(num,int) or num <= 0:
    raise ValueError("gera_numero_aleatorio: argumentos inválidos")
  num ^= ( num << 13 ) & 0xFFFFFFFF
  num ^= ( num >> 17 ) & 0xFFFFFFFF
  num ^= ( num << 5 ) & 0xFFFFFFFF
  return num # Devolve um numero pseudo-aleatorio gerado como pedido no projeto

def permuta_letras(letras, estado):
  for i in range(len(letras)-1, 0, -1): # Começar loop da posição n-1
    estado = gera_numero_aleatorio(estado) # Atualização do estado
    j = estado % (i+1)
    letras[i], letras[j] = letras[j], letras[i] # Troca de posições entre i e j

def baralha_conjunto(conj, estado):
  newlist = [] # Cria a lista para introduzir as letras
  for letra in Letras_ord:
    if letra in conj:
      newlist.extend([letra] * conj[letra])
  permuta_letras(newlist, estado) # Permuta a lista
  return newlist

def testa_palavra_padrao(palavra, padrao, conj):
  newconj = conj.copy() # Conjunto novo para não alterar o inicial
  if len(palavra) != len(padrao):
    return False
  for i in range(len(padrao)):
    if padrao[i] != ".": # Possui letra na posição
      if padrao[i] != palavra[i]: # Se não for igual, falha
        return False
    else:
      if palavra[i] not in conj or newconj[palavra[i]] == 0: # Se a letra estiver indisponivel
        return False
      else:
        newconj[palavra[i]] -=1 # Retira a letra do conjunto
  return True # É possivel formar a palavra fornecida substituindo os caracteres

#REPRESENTAÇÃO E FUNÇÕES DO TABULEIRO

def cria_tabuleiro(): # CRIA TABULEIRO 15x15
  tab = [["."] * 15 for i in range(15)] #Cria 15 listas através de um loop for, cada lista com 15 elementos "."
  return tab

def cria_casa(l, c): # L -> Linha, C -> Coluna
  if not isinstance(l, int) or not isinstance(c, int) or not 1 <= l <= 15 or not 1 <= c <= 15:
    raise ValueError("cria_casa: argumentos inválidos")
  casa = (l,c) # Cria um tuplo com a linha e coluna desejada
  return casa # Devolve o valor do tuplo

def obtem_valor(tab, casa):
  linha = casa[0]-1
  coluna = casa[1]-1
  valor = tab[linha][coluna] # O Indice começa em 0 logo retira-se 1 (0, 14)
  return valor

def insere_letra(tab, casa, char): # Insere uma letra na casa desejada do tabuleiro
  if not isinstance(char, str) or not len(char) == 1:
    raise ValueError("insere_letra: argumentos inválidos")
  linha = casa[0]-1
  coluna = casa[1]-1
  tab[linha][coluna] = char
  return tab #Altera a posição para o caracter novo

def obtem_sequencia(tab, casa, direcao, tamanho):
  res = "" # String onde vai ser inserida o resultado da sequência
  if direcao == "V":
    for i in range(tamanho):
      casa_final = (casa[0] + i, casa[1]) #Atualiza tuplo com a coluna a ser inserida a letra
      res += obtem_valor(tab, casa_final) #Adiciona letra a letra à string com o resultado
  elif direcao == "H":
    for i in range(tamanho):
      casa_final = (casa[0] , casa[1] + i) #Atualiza tuplo com a linha a ser inserida a letra
      res += obtem_valor(tab, casa_final)
  return res

def insere_palavra(tab, casa, direcao, palavra):
  if direcao == "V":
    for i in range(len(palavra)): # Insere letra a letra até introduzir a palavra
      casa_final = (casa[0] + i, casa[1]) #Cria um novo tuplo com a coluna a ser inserida a letra
      insere_letra(tab, casa_final, palavra[i])
  elif direcao == "H":
    for i in range(len(palavra)):
      casa_final = (casa[0] , casa[1] + i) #Cria um novo tuplo com a linha a ser inserida a letra
      insere_letra(tab, casa_final, palavra[i])
  return tab # Devolve o tabuleiro com a palavra inserida


def tabuleiro_para_str(tab):
  res = "" # String que vai acumular todo o tabuleiro
  res += " " * 23 + "1 1 1 1 1 1\n" # Primeira linha com i das colunas >=10
  res += "     "
  for k in range(len(tab[0])): #Criar linha superior com o indice das colunas
    if k < 14:
      res += str((k+1) % 10) + " "
    else:
      res += str((k+1) % 10)
  res += "\n"
  res += "   +" + "-" * 31 + "+\n" # Cria as linhas por cima do tabuleiro
  for i in range(len(tab)):
        res += f"{i+1:2} | " # Cria o indice lateral das linhas ocupando 2 espaços
        for j in range(len(tab[i])):
            res += tab[i][j] + " " # adiciona caracter a caracter das linhas
        res += "|\n"
  res += "   +" + "-" * 31 + "+" # Cria a linha por baixo do tabuleiro
  return res

def cria_jogador(ordem, pontos, conj_letras):
  jogador = {} # Cria um dicionário vazio para adicionar os elementos
  #Validação de erros
  if type(ordem) is not int or ordem < 1 or ordem > 4:
    raise ValueError("cria_jogador: argumentos inválidos")
  if type(pontos) is not int or pontos < 0:
    raise ValueError("cria_jogador: argumentos inválidos")
  if not isinstance(conj_letras, dict):
    raise ValueError("cria_jogador: argumentos inválidos")
  for letra, ocorrencias in conj_letras.items():
    if not isinstance(letra, str) or len(letra) != 1 or not (letra in Letras_ord) or type(ocorrencias) is not int or ocorrencias <= 0:
      raise ValueError("cria_jogador: argumentos inválidos")
  if sum(conj_letras.values()) > 7:
    raise ValueError("cria_jogador: argumentos inválidos")
  jogador.update({"id": ordem, "pontos": pontos, "letras": conj_letras}) #Adiciona id, pontos e conjunto de letras do jogador
  return jogador # Devolve o dicionario do jogador

def jogador_para_str(jog):
  id_jog = jog["id"] # ID DO JOGADOR
  pts = jog["pontos"] # PONTOS DO JOGADOR
  newstr = f"#{id_jog} ({pts:3}): "# Cria string com o id e os pontos do jogador
  lista = [] # Criação de lista para ordenar as letras
  for letra in Letras_ord:
    lista.extend([letra] * jog["letras"].get(letra, 0)) # ADICIONA AS LETRAS A LISTA SEGUINDO A ORDEM DA LISTA LETRAS_ORD
  newstr += ' '.join(lista) # ADICIONA À STRING
  return newstr

def distribui_letra(letras, jogador):
  if len(letras) == 0:
    return False
  lastchar = letras.pop() # RETIRA A ULTIMA LETRA DA LISTA LETRAS
  if lastchar in jogador["letras"]:
    jogador["letras"][lastchar] += 1 # ADICIONA UMA OCORRÊNCIA CASO A LETRA JA EXISTA NO DICIONARIO
  else:
    jogador["letras"][lastchar] = 1 # ADICIONA A LETRA AO DICIONARIO
  return True

#FUNÇÕES DO JOGO

def joga_palavra(tab, palavra, casa, direcao, conj_letras, primeira):
  ocupa_centro = False
  toca_noutra = False
  letras_usadas = [] # LISTA PARA DEVOLVER NO FIM SE A PALAVRA FOR JOGADA
  padrao = "" # STR PARA CRIAR O PADRAO PARA FAZER O TESTE_PALAVRA_PADRAO
  if (direcao == "H" and casa[1] + len(palavra) -1 > 15): # SE A PALAVRA ULTRAPASSAR OS LIMITES RETORNA ()
    return ()
  elif (direcao == "V" and casa[0] + len(palavra) -1 > 15): # SE A PALAVRA ULTRAPASSAR OS LIMITES RETORNA (
    return () 
  for i in range(len(palavra)):
    if direcao == "H":
      pos = (casa[0], casa[1] + i) # Se for horizontal vai movimentando no segundo espaço da casa
    else:
      pos = (casa[0] + i, casa[1]) # Se for vertical vai movimentando no primeiro espaço da casa
    valor = obtem_valor(tab, pos) # Verifica o valor da posição
    padrao += valor # CRIAR O PADRÃO PARA TESTAR
    if valor != ".": 
      if valor != palavra[i]: # Se o valor for uma letra e não equivaler a letra da palavra então retorna ()
        return ()
      toca_noutra = True
  if primeira:
    if len(palavra) < 2:
      return ()
    ocupa_centro = False
    for i in range(len(palavra)):
      if direcao == "H" and (casa[0] == 8) and (casa[1]+i == 8): # VERIFICA SE OCUPA O CENTRO (8,8)
        ocupa_centro = True # SENDO A PRIMEIRA, TEM QUE OCUPAR O CENTRO (8,8)
      elif direcao == "V" and casa[0] + i == 8 and casa[1] == 8:
        ocupa_centro = True # SENDO A PRIMEIRA, TEM QUE OCUPAR O CENTRO (8,8)
    if not ocupa_centro:
      return () # SE N OCUPAR DEVOLVE UM TUPLO VAZIO
  else:
    if not toca_noutra:
      return ()
  if not testa_palavra_padrao(palavra, padrao, conj_letras):
    return () # SE O PADRÃO NAO CONTER LETRAS COINCIDENTES COM A PALAVRA DEVOLVE UM TUPLO VAZIO
  for i in range(len(palavra)):
    if direcao == "H":
      pos = (casa[0], casa[1] + i)
    else:
      pos = (casa[0] + i, casa[1])
    if obtem_valor(tab, pos) == ".":
      letra = palavra[i]
      insere_letra(tab, pos, letra) # INSERE LETRA A LETRA A PALAVRA JOGADA
      letras_usadas.append(letra) # INSERE NA LISTA AS LETRAS QUE FORAM USADAS
  return tuple(sorted(letras_usadas)) # DEVOLVE UM TUPLO COM AS LETRAS USADAS

def processa_jogada(tab, jog, pilha, pontos, primeira):
  letras_usadas = 0
  texto = f"Jogada J{jog['id']}: " # TEXTO QUE IRA APARECER NO INPUT OU SE HOUVER ERRO NO INPUT
  while True:
    jogada = input(texto).strip().upper() # INPUT PARA O JOGADOR FAZER A JOGADA
    if len(jogada) == 0: # SE A JOGADA FOR INVALIDA RETOMA AO INPUT
      continue
    if jogada[0] == "P":
      return False # DEVOLVE FALSO SE PASSAR A JOGADA
    elif jogada[0] == "T": # TROCA DE LETRAS
      partes = jogada.split() # DIVIDE A JOGADA EM PALAVRAS
      if len(partes) < 2: # SE NÃO INDICOU LETRAS A TROCAR, REPETE O INPUT
        continue
      for letra_trocada in partes[1:]:
        if letra_trocada in jog["letras"]:
          if jog["letras"][letra_trocada] > 1:
            jog["letras"][letra_trocada] -= 1 # REMOVE UMA OCORRÊNCIA DA LETRA CASO A SUA OCORRÊNCIA SEJA 2 OU MAIOR
          else: 
            del jog["letras"][letra_trocada] # SE SÓ EXISTIR UMA OCORRÊNCIA, APAGA A LETRA DO CONJUNTO DE LETRAS DO JOGADOR
          letras_usadas += 1
      for i in range(letras_usadas): # PARA CADA LETRA QUE FOI TROCADA
        letra_retirada = pilha.pop() # RETIRA UMA LETRA DA PILHA
        if letra_retirada in jog["letras"]:
          jog["letras"][letra_retirada] += 1 # ADICIONA UMA OCORRÊNCIA A UMA LETRA JÁ EXISTENTE
        else:
          jog["letras"][letra_retirada] = 1 # ADICIONA A LETRA AO CONJUNTO DE LETRAS DO JOGADOR
      return True
    elif jogada[0] == "J": # JOGOU PALAVRA
      partes = jogada.split()
      if len(partes) < 5: # JOGADA INCOMPLETA, REPETE INPUT
        continue

      try:
        casa = cria_casa(int(partes[1]), int(partes[2]))
      except ValueError:
        continue # ENTRADA INVALIDA, REPETE INPUT 

      direcao = partes[3]
      palavra = partes[4]
      if direcao not in ("H", "V") or any(c not in Letras_ord for c in palavra):
        continue
      letras_colocadas = joga_palavra(tab, palavra, casa, direcao, jog["letras"], primeira)
      if letras_colocadas == (): # PALAVRA INVÁLIDA OU NÃO PODE SER JOGADA
        continue
      # REMOVE LETRAS USADAS
      for letra in letras_colocadas:
        if letra in jog["letras"]:
          if jog["letras"][letra] > 1:
            jog["letras"][letra] -= 1
          else:
            del jog["letras"][letra]
      jog["pontos"] += sum(pontos.get(l, 0) for l in palavra) # ADIÇÃO DE PONTOS DA PALAVRA AO JOGADOR
      for _ in range(len(letras_colocadas)):
        distribui_letra(pilha, jog) # DISTRIBUI NOVAS LETRAS AO JOGADOR
      return True # PALAVRA JOGADA COM SUCESSO

def scrabble(jogadores, saco, pontos, seed):
  #VALIDAÇÃO DE ARGUMENTOS CONFORME PEDIDO
  if not isinstance(jogadores,int) or not isinstance(saco, dict) or not isinstance(pontos,dict) or not isinstance(seed, int) or not (2 <= jogadores <= 4) or seed <= 0 or not saco:
    raise ValueError("scrabble: argumentos inválidos")
  for letra, occ in saco.items():
    if not isinstance(letra, str) or len(letra) != 1 or not (letra in Letras_ord) or not isinstance(occ, int) or occ <= 0:
      raise ValueError("scrabble: argumentos inválidos")
  if set(Letras_ord) != set(pontos.keys()):
    raise ValueError("scrabble: argumentos inválidos")
  for valor in pontos.values():
    if not isinstance(valor, int) or valor <= 0:
      raise ValueError("scrabble: argumentos inválidos")

  print("Bem-vindo ao SCRABBLE.") # PRINT DE COMEÇO
  tab = cria_tabuleiro() # CRIA O TABULEIRO VAZIO
  pilha = baralha_conjunto(saco, seed) # CRIA E BARALHA A PILHA DE LETRAS
  lista_jogadores = []
  for i in range(1, jogadores + 1): # CRIA CADA JOGADOR
    jog = cria_jogador(i, 0, cria_conjunto((), ()))
    for _ in range(7):
      distribui_letra(pilha, jog) # DISTRIBUI 7 LETRAS INICIAIS A CADA JOGADOR
    lista_jogadores.append(jog)
  print(tabuleiro_para_str(tab)) # MOSTRA TABULEIRO INICIAL
  for j in lista_jogadores:
    print(jogador_para_str(j)) # MOSTRA LETRAS E PONTOS DE CADA JOGADOR

  primeira = True # PRIMEIRA JOGADA OU NÃO
  passou = 0 # CONTADOR DE JOGADORES QUE PASSARAM

  while True: # LOOP PRINCIPAL DO JOGO
    for jog in lista_jogadores:
      res = processa_jogada(tab, jog, pilha, pontos, primeira)
      if res is True:
        if primeira:
          primeira = False
        passou = 0 # COMO ALGUM JOGADOR JOGOU, PASSOU VOLTA A 0
      elif res is False: # SE JOGADOR PASSOU
        passou += 1
      #CONDIÇÕES DE TERMINO, TODOS PASSARAM OU NÃO OU NÃO HÁ MAIS LETRAS NEM JOGADORES COM LETRAS
      if passou == jogadores or (not any(j["letras"] for j in lista_jogadores) and not pilha):
        return tuple(j["pontos"] for j in lista_jogadores) # DEVOLVE PONTOS FINAIS
      if passou != jogadores: # SE NÃO TERMINOU, MOSTRA TABULEIRO E JOGADORES
        print(tabuleiro_para_str(tab))
        for j in lista_jogadores:
          print(jogador_para_str(j))
