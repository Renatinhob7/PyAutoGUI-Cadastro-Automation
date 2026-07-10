# Passo 1 : Entrar no sistema da empresa
# Passo 2 : Fazer login
# Passo 3 : Abrir a base de dados
# Passo 4 : Cadastrar 1 produto
# Passo 5 : Repetir o processo do passo 4 ate acabar a lista de produtos

import pyautogui 
import time

# Passo 1 : Entrar no sistema da empresa
pyautogui.PAUSE = 0.5
link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'
pyautogui.press('win')
pyautogui.write('edge')
pyautogui.press('enter')
pyautogui.write(link)
pyautogui.press('enter')
#pausa pro site carregar 
time.sleep(3)

# Passo 2 : Fazer login
# clicar no campo de email 
pyautogui.click(x=677, y=502)
pyautogui.write('teste@gmail.com')
pyautogui.press('tab')
pyautogui.write('teste123')
pyautogui.press('tab')
pyautogui.press('enter')

time.sleep(3)

# Passo 3 : Abrir a base de dados
import pandas

tabela = pandas.read_csv('produtos.csv')
print(tabela)

for linha in tabela.index:
# Passo 4 : Cadastrar 1 produto
#codigo
    pyautogui.click(x=677, y=359)
    codigo = str(tabela.loc[linha, 'codigo'])
    pyautogui.write(codigo)
    pyautogui.press('tab')
#marca
    marca = str(tabela.loc[linha, 'marca'])
    pyautogui.write(marca)
    pyautogui.press('tab')
#tipo
    tipo = str(tabela.loc[linha, 'tipo'])
    pyautogui.write(tipo)
    pyautogui.press('tab')
#categooria
    categoria = str(tabela.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')
#preco_unitario
    preco_unitario = str(tabela.loc[linha, 'preco_unitario'])
    pyautogui.write(preco_unitario)
    pyautogui.press('tab')
#custo
    custo = str(tabela.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')
#obs
    obs = str(tabela.loc[linha, 'obs'])
    if obs != 'nan':
        pyautogui.write(obs)
    pyautogui.press('tab')

    pyautogui.press('enter')

    pyautogui.scroll(4000)

# Passo 5 : Repetir o processo do passo 4 ate acabar a lista de produtos