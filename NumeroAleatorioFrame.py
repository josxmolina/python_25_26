from tkinter import *
import random

window = Tk()
window.title("Bienvenido a RandomNumber app")
window.geometry('350x200')

label_instruccion = Label(window, text='Ingresa un numerín', anchor="center")
label_instruccion.pack()

numero = Entry(window)
numero.pack()

label_resultado = Label(window, text="", anchor="center")
label_resultado.pack()

secreto = random.randint(1, 100)

def comprobar():
    try:
        num = int(numero.get())
        intentos = int(10)
        if num < secreto:
            label_resultado.config(text="El número "+ str(num)+" es menor que el secreto " + " quedan "+ str(intentos) + " intentos")
            intentos -= 1

        elif num > secreto:
            label_resultado.config(text="El número "+ str(num)+" es mayor que el secreto " + " quedan "+ str(intentos) + " intentos")
            intentos -= 1
        else:
            label_resultado.config(text="¡Bien hecho, has ganado!")
            comprobar_btn.config(state=DISABLED)
        if intentos == 0:
            comprobar_btn.config(state = DISABLED)
    
    except ValueError:
        label_resultado.config(text="Debes escribir un número válido")

comprobar_btn = Button(window, text='Comprobar', command=comprobar)
comprobar_btn.pack()

window.mainloop()
