import tkinter as tk
from itertools import product


def implicacion(a, b):
   if a == True and b == False:
       return False
   else:
       return True




def validar():
   hipotesis = []


   for i in range(10):
       texto = entradas[i].get()


       # funcion extra que agregue para convertir el "y" a un and yy vaya para q sea mas ameno al español supongo
       texto = texto.replace(" y ", " and ")
       texto = texto.replace(" o ", " or ")


       if texto != "":
           hipotesis.append(texto)


   conclu = entrada_conclu.get()


   if len(hipotesis) == 0 or conclu == "":
       resultado_label.config(text="Faltan datos")
       return


   variables = []


   for h in hipotesis:
       for letra in h:
           if letra.isalpha() and letra not in variables:
               variables.append(letra)


   for letra in conclu:
       if letra.isalpha() and letra not in variables:
           variables.append(letra)


   #mmm aqui creo q mostrare la formulita
   formula = "(" + " and ".join(hipotesis) + ") -> " + conclu
   formula_label.config(text="Fórmula: " + formula)


   tabla_text.delete("1.0", tk.END)


   es_tautologia = True


   encabezado = ""
   for v in variables:
       encabezado += v + "  "
   encabezado += "Resultado\n"
   tabla_text.insert(tk.END, encabezado)


   tabla_text.insert(tk.END, "-"*40 + "\n")
   for valores in product([True, False], repeat=len(variables)):
       contexto = dict(zip(variables, valores))


       conjuncion = True


       for h in hipotesis:
           conjuncion = conjuncion and eval(h, {}, contexto)


       resultado = implicacion(conjuncion, eval(conclu, {}, contexto))
       fila = ""
       for v in valores:
           fila += str(v) + " "
       fila += str(resultado) + "\n"


       tabla_text.insert(tk.END, fila)


       if resultado == False:
           es_tautologia = False


   if es_tautologia:
       resultado_label.config(text="Es Tautología → Argumento Válido")
   else:
       resultado_label.config(text="No es Tautología → Argumento Inválido")


ventana = tk.Tk()
ventana.title("Validador por Tautología")


tk.Label(ventana, text="Hipótesis (máx 10):").grid(row=0, column=0)
              # te amo sam
entradas = []

frame_izq = tk.Frame(ventana, padx=10, pady=10)
frame_izq.grid(row=0, column=0, sticky="nsew")

tk.Label(frame_izq, text="Variables permitidas: p, q, r, s", font=("Arial", 10, "italic")).pack()
tk.Label(frame_izq, text="Símbolos: y (∧), o (∨), ~ (not)", font=("Arial", 9, "bold")).pack(pady=5)

for i in range(10):
   e = tk.Entry(ventana, width=30)
   e.grid(row=i+1, column=0)
   entradas.append(e)


tk.Label(ventana, text="Conclusión:").grid(row=11, column=0)


entrada_conclu = tk.Entry(ventana, width=30)
entrada_conclu.grid(row=12, column=0)


boton = tk.Button(ventana, text="Validar por Tautología", command=validar)
boton.grid(row=13, column=0, pady=10)


formula_label = tk.Label(ventana, text="")
formula_label.grid(row=14, column=0)


resultado_label = tk.Label(ventana, text="", fg="blue")
resultado_label.grid(row=15, column=0)


tabla_text = tk.Text(ventana, width=50, height=15)
tabla_text.grid(row=0, column=1, rowspan=16, padx=10)


ventana.mainloop()