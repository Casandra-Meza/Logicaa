import tkinter as tk
from tkinter import scrolledtext
import itertools

def operadores(texto):
#convertir texto a minusculas porque and, AND, And son diferentes, entonces asi se evitan errores
    texto = texto.lower() 
    op = {
        "∧": " and ",
        "∨": " or ",
        "~": " not ",
        "→": " <= ", 
        "↔": " == ",
    }
    for simbolo, python_op in op.items():
        texto = texto.replace(simbolo, python_op) #cambia el operador para que python lo entienda
    return texto
#devuelve V y F en vez de True y False 
def to_vf(b):
    return "V" if b else "F"

def validar_argumento():
#Agarra las hipótesis que se ingresen 
    hr = []
    for entry in entradas_hip:
        val = entry.get().strip()
        if val:
            hr.append(val)
    
    conclusion_raw = entrada_conclu.get().strip()


#Define las variables que se pueden usar 
    permitidas = ["p", "q", "r", "s"]
    tt = "".join(hr) + conclusion_raw
    variables = [v for v in permitidas if v in tt.lower()]
#Manda error si no se usa p,q,r,s
    if not variables:
        resultado_label.config(text="Error: Usa variables p, q, r o s", fg="red")
        return

#Cambia los operadores para que Python lo entienda 
    hipl = [operadores(h) for h in hr]
    conl = operadores(conclusion_raw)

#Genera tabla 
    tabla_display.delete("1.0", tk.END)
    
#Parte de arriba 
    header = " | ".join(variables) + " || " + " | ".join([f"H{i+1}" for i in range(len(hipl))]) + " || Q || Renglón\n"
    tabla_display.insert(tk.END, header)
    tabla_display.insert(tk.END, "-" * (len(header) * 2) + "\n")

    argumento_valido = True

    for combinacion in itertools.product([True, False], repeat=len(variables)):
        contexto = dict(zip(variables, combinacion))
        
        try:
            res_hip = [bool(eval(h, {"__builtins__": None}, contexto)) for h in hipl]
            res_conclu = bool(eval(conl, {"__builtins__": None}, contexto))
            
            es_critico = all(res_hip)
            status_renglon = ""
            
            if es_critico:
                if not res_conclu:
                    argumento_valido = False
                    status_renglon = "I (Inválido)"
                else:
                    status_renglon = "C (Crítico)"

            v_str = " | ".join([to_vf(v) for v in combinacion])
            h_str = " | ".join([to_vf(h) for h in res_hip])
            c_str = to_vf(res_conclu)
            
            fila_texto = f"{v_str} || {h_str} || {c_str} || {status_renglon}\n"
            tabla_display.insert(tk.END, fila_texto)

        except Exception as e:
            resultado_label.config(text=f"Error en fórmula", fg="red")
            return

    if argumento_valido:
        resultado_label.config(text="Argumento Válido", fg="green")
    else:
        resultado_label.config(text="Argumento Inválido", fg="red")

# VISUAL

ventana = tk.Tk()
ventana.title("Validador Renglón Crítico")

frame_izq = tk.Frame(ventana, padx=10, pady=10)
frame_izq.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(frame_izq, text="Variables permitidas: p, q, r, s", font=("Arial", 10, "italic")).pack()
tk.Label(frame_izq, text="Símbolos: ∧, ∨, ~, →, ↔", font=("Arial", 9, "bold")).pack(pady=5)

tk.Label(frame_izq, text="Hipótesis (máx 10):").pack()
entradas_hip = []
for i in range(10): 
    e = tk.Entry(frame_izq, width=30)
    e.pack(pady=2)
    entradas_hip.append(e)

tk.Label(frame_izq, text="Conclusión (Q):").pack(pady=(10, 0))
entrada_conclu = tk.Entry(frame_izq, width=30)
entrada_conclu.pack()

boton_validar = tk.Button(frame_izq, text="Analizar Renglón Crítico", command=validar_argumento)
boton_validar.pack(pady=15)

resultado_label = tk.Label(frame_izq, text="", font=("Arial", 10, "bold"))
resultado_label.pack()

frame_der = tk.Frame(ventana, padx=10, pady=10)
frame_der.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)


tabla_display = tk.Text(frame_der, width=50, height=15, font=("Courier", 10))
tabla_display.pack(fill=tk.BOTH, expand=True)

ventana.mainloop()