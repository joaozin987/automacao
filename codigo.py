import pyautogui
import time
import pandas 
#pyautogui.click -> clicar em algum lugar
#pyautogui.press -> apertar 1 tecla
#pyautogui.write -> escrever um texto
#pyautogui.hotkey -> apertar uma combinacao de teclas

pyautogui.PAUSE = 0.9

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

#digitar o site
pyautogui.press("enter")
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

time.sleep(1)
pyautogui.click(x=802, y=465)
pyautogui.write("joaozin231@outlook.com")
pyautogui.press("tab")
pyautogui.write("joazin o gostoso")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(1) 


tabela = pandas.read_csv("produtos.csv")

print(tabela)

for linha in tabela.index:
 pyautogui.click(x=676, y=321)

 codigo =  tabela.loc[linha, "codigo"]
 pyautogui.write(codigo)

 pyautogui.press("tab")
 marca = tabela.loc[linha, "marca"]
 pyautogui.write(marca) 

 pyautogui.press("tab")
 tipo = tabela.loc[linha, "tipo"]
 pyautogui.write(tipo) 

 pyautogui.press("tab")
 categoria = tabela.loc[linha, "categoria"]
 pyautogui.write(str(categoria))
 
 pyautogui.press("tab")
 preco_unitario = tabela.loc[linha, "preco_unitario"]
 pyautogui.write(str(preco_unitario))

 pyautogui.press("tab")
 custo = tabela.loc[linha, "custo"]
 pyautogui.write(str(custo))
 pyautogui.scroll(-30)

 pyautogui.press("tab")
 obs = tabela.loc[linha, "obs"]
 pyautogui.write(str(obs))
 pyautogui.press("tab")
 pyautogui.press("enter")
 pyautogui.scroll(-70)
 
 pyautogui.scroll(1000)