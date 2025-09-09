import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from tkinter import scrolledtext
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from scipy import stats

# Configuración general de CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==============================
# Prueba de Medias
# ==============================
class PruebaMediasApp(ctk.CTk):
    def __init__(self, parent=None, datos=None):
        super().__init__()
        self.title("Prueba de Medias")
        self.geometry("600x500")
        self.resizable(True, True)
        self.configure(bg_color="black")
        self.datos = datos or []

        frame = ctk.CTkFrame(self, bg_color="black", fg_color="black")
        frame.pack(pady=20, padx=20, fill="both", expand=True)

        ctk.CTkLabel(frame, text="Prueba de Medias", font=("Helvetica", 18, "bold"), text_color="white").pack(pady=10)
        ctk.CTkLabel(frame, text="Valor del Z crítico:", text_color="white", font=("Helvetica", 12)).pack(pady=5)
        self.z_critico_entry = ctk.CTkEntry(frame, width=200, placeholder_text="Ej: 1.96")
        self.z_critico_entry.insert(0, "1.96")
        self.z_critico_entry.pack(pady=5)

        self.resultado_text = scrolledtext.ScrolledText(frame, width=70, height=15, bg="black", fg="white",
                                                        font=("Courier", 10), wrap=tk.WORD)
        self.resultado_text.pack(pady=10, fill="both", expand=True)

        btn_frame = ctk.CTkFrame(frame, bg_color="black", fg_color="black")
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="Ejecutar Prueba de Medias", font=("Helvetica", 10),
                      fg_color="#00ff00", hover_color="#00cc00", command=self.ejecutar_prueba).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Exportar a .txt", font=("Helvetica", 10),
                      fg_color="#ffff00", hover_color="#cccc00", command=self.exportar_resultados).pack(side="left", padx=10)
        ctk.CTkButton(frame, text="Volver al generador", font=("Helvetica", 10),
                      fg_color="#00ff00", hover_color="#00cc00", command=self.destroy).place(x=400, y=10)

    def ejecutar_prueba(self):
        try:
            z_critico = float(self.z_critico_entry.get())
            if len(self.datos) == 0:
                messagebox.showwarning("Advertencia", "No hay datos generados. Primero genere números.")
                return
            media = np.mean(self.datos)
            desviacion = np.std(self.datos, ddof=1)
            n = len(self.datos)
            error_estandar = desviacion / np.sqrt(n)
            z_calculado = (media - 0.5) / error_estandar

            limite_inferior = -z_critico
            limite_superior = z_critico

            resultado = f"""
Resultados de la Prueba de Medias

Número de observaciones (n): {n}
Promedio calculado (μ̂): {media:.4f}
Límite de Aceptación Inferior (Z_c): {limite_inferior:.4f}
Límite de Aceptación Superior (Z_c): {limite_superior:.4f}

Z calculado: {z_calculado:.4f}

Conclusión: {'Se acepta la hipótesis nula' if limite_inferior <= z_calculado <= limite_superior else 'Se rechaza la hipótesis nula'}
"""
            self.resultado_text.delete(1.0, tk.END)
            self.resultado_text.insert(tk.END, resultado)
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un valor numérico válido para Z crítico.")

    def exportar_resultados(self):
        try:
            contenido = self.resultado_text.get(1.0, tk.END)
            with open("prueba_medias.txt", "w", encoding="utf-8") as f:
                f.write(contenido)
            messagebox.showinfo("Éxito", "Resultados exportados a 'prueba_medias.txt'")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo exportar: {e}")

# ==============================
# Ventana de Prueba de Varianza
# ==============================
class PruebaVarianzaApp(ctk.CTk):
    def __init__(self, parent=None, datos=None):
        super().__init__()
        self.title("Prueba de Varianza")
        self.geometry("600x500")
        self.resizable(True, True)
        self.configure(bg_color="black")
        self.datos = datos or []

        frame = ctk.CTkFrame(self, bg_color="black", fg_color="black")
        frame.pack(pady=20, padx=20, fill="both", expand=True)

        ctk.CTkLabel(frame, text="Prueba de Varianza", font=("Helvetica", 18, "bold"), text_color="white").pack(pady=10)

        modo_frame = ctk.CTkFrame(frame, bg_color="black", fg_color="black")
        modo_frame.pack(pady=10)
        modo_label = ctk.CTkLabel(modo_frame, text="Modo de cálculo:", text_color="white", font=("Helvetica", 12))
        modo_label.pack(side="left")
        self.modo_var = tk.StringVar(value="automático")
        ctk.CTkRadioButton(modo_frame, text="Automático", variable=self.modo_var, value="automático", font=("Helvetica", 10),
                            command=self.cambiar_modo).pack(side="left", padx=10)
        ctk.CTkRadioButton(modo_frame, text="Manual", variable=self.modo_var, value="manual", font=("Helvetica", 10),
                            command=self.cambiar_modo).pack(side="left", padx=10)

        self.chi_inferior_entry = ctk.CTkEntry(frame, width=200, placeholder_text="Ej: 0.0334")
        self.chi_superior_entry = ctk.CTkEntry(frame, width=200, placeholder_text="Ej: 0.1958")
        self.chi_inferior_entry.pack_forget()
        self.chi_superior_entry.pack_forget()

        self.resultado_text = scrolledtext.ScrolledText(frame, width=70, height=15, bg="black", fg="white",
                                                        font=("Courier", 10), wrap=tk.WORD)
        self.resultado_text.pack(pady=10, fill="both", expand=True)

        btn_frame = ctk.CTkFrame(frame, bg_color="black", fg_color="black")
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="Ejecutar Prueba", font=("Helvetica", 10),
                      fg_color="#00ff00", hover_color="#00cc00", command=self.ejecutar_prueba).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Exportar a .txt", font=("Helvetica", 10),
                      fg_color="#ffff00", hover_color="#cccc00", command=self.exportar_resultados).pack(side="left", padx=10)
        ctk.CTkButton(frame, text="Volver al generador", font=("Helvetica", 10),
                      fg_color="#00ff00", hover_color="#00cc00", command=self.destroy).place(x=400, y=10)

    def cambiar_modo(self):
        if self.modo_var.get()=="manual":
            self.chi_inferior_entry.pack(pady=5)
            self.chi_superior_entry.pack(pady=5)
        else:
            self.chi_inferior_entry.pack_forget()
            self.chi_superior_entry.pack_forget()

    def ejecutar_prueba(self):
        try:
            if self.modo_var.get()=="automático":
                if len(self.datos)==0:
                    messagebox.showwarning("Advertencia","No hay datos generados. Primero genere números.")
                    return
                n = len(self.datos)
                varianza = np.var(self.datos, ddof=1)
                esperada = 1/12
                chi_calculado = (n-1)*varianza/esperada
                alpha = 0.05
                chi_inf = stats.chi2.ppf(alpha/2,n-1)
                chi_sup = stats.chi2.ppf(1-alpha/2,n-1)
                resultado = f"""
Resultados de la Prueba de Varianza

Número de observaciones (n): {n}
Grados de libertad: {n-1}
Nivel de confianza: 95%

Valores críticos calculados:
Límite de Aceptación Inferior: {chi_inf:.4f}
Límite de Aceptación Superior: {chi_sup:.4f}

Chi² calculado: {chi_calculado:.4f}

Conclusión: {'Se acepta que los números tienen varianza adecuada' if chi_inf<=chi_calculado<=chi_sup else 'Se rechaza la hipótesis de varianza'}
"""
            else:
                chi_inf = float(self.chi_inferior_entry.get())
                chi_sup = float(self.chi_superior_entry.get())
                n = len(self.datos)
                varianza = np.var(self.datos, ddof=1)
                chi_calculado = (n-1)*varianza/(1/12)
                resultado = f"""
Resultados de la Prueba de Varianza (Manual)

Número de observaciones (n): {n}
Grados de libertad: {n-1}

Valores críticos ingresados:
Inferior: {chi_inf:.4f}
Superior: {chi_sup:.4f}

Chi² calculado: {chi_calculado:.4f}

Conclusión: {'Se acepta que los números tienen varianza adecuada' if chi_inf<=chi_calculado<=chi_sup else 'Se rechaza la hipótesis de varianza'}
"""
            self.resultado_text.delete(1.0, tk.END)
            self.resultado_text.insert(tk.END, resultado)
        except Exception as e:
            messagebox.showerror("Error", f"{e}")

    def exportar_resultados(self):
        try:
            contenido = self.resultado_text.get(1.0, tk.END)
            with open("prueba_varianza.txt","w",encoding="utf-8") as f:
                f.write(contenido)
            messagebox.showinfo("Éxito","Resultados exportados a 'prueba_varianza.txt'")
        except Exception as e:
            messagebox.showerror("Error",f"No se pudo exportar: {e}")

# ==============================
# Generadores unificados con botones de prueba
# ==============================
def crear_ventana_generador(titulo,tipo="cuadrados"):
    ventana_menu.withdraw()
    ventana = tk.Toplevel()
    ventana.title(titulo)
    numeros_generados=[]

    def generar():
        nonlocal numeros_generados
        numeros_generados=[]
        try:
            n=int(entry_n.get())
            if tipo=="cuadrados":
                x=int(entry_semilla.get())
                d=len(str(x))
                for i in range(n):
                    y=x*x
                    y_str=str(y).zfill(2*d)
                    inicio=(len(y_str)-d)//2
                    x=int(y_str[inicio:inicio+d])
                    r=x/(10**d)
                    numeros_generados.append(r)
                    tree.insert("",tk.END,values=(f"Y{i}",y,x,f"{r:.4f}"))
            elif tipo=="productos":
                x0=int(entry_semilla1.get())
                x1=int(entry_semilla2.get())
                d=len(str(x0))
                x=[x0,x1]
                for i in range(n):
                    y=x[-2]*x[-1]
                    y_str=str(y).zfill(2*d)
                    inicio=(len(y_str)-d)//2
                    nuevo=int(y_str[inicio:inicio+d])
                    r=nuevo/(10**d)
                    numeros_generados.append(r)
                    x.append(nuevo)
                    tree.insert("",tk.END,values=(f"Y{i}",y,nuevo,f"{r:.4f}"))
            elif tipo=="multiplicador":
                x=int(entry_semilla.get())
                a=int(entry_a.get())
                d=len(str(x))
                for i in range(n):
                    y=a*x
                    y_str=str(y).zfill(2*d)
                    inicio=(len(y_str)-d)//2
                    x=int(y_str[inicio:inicio+d])
                    r=x/(10**d)
                    numeros_generados.append(r)
                    tree.insert("",tk.END,values=(f"Y{i}",y,x,f"{r:.4f}"))
        except:
            messagebox.showerror("Error","Entrada inválida")

    def limpiar():
        for widget in ventana.grid_slaves():
            if isinstance(widget,tk.Entry):
                widget.delete(0,tk.END)
        for row in tree.get_children():
            tree.delete(row)

    def prueba_media():
        if numeros_generados:
            PruebaMediasApp(datos=numeros_generados).mainloop()
        else:
            messagebox.showwarning("Advertencia","Primero genere números para la prueba de medias.")

    def prueba_varianza():
        if numeros_generados:
            PruebaVarianzaApp(datos=numeros_generados).mainloop()
        else:
            messagebox.showwarning("Advertencia","Primero genere números para la prueba de varianza.")

    def volver():
        ventana.destroy()
        ventana_menu.deiconify()

    # Entradas
    row_idx=0
    if tipo=="cuadrados":
        tk.Label(ventana,text="Semilla (X₀):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla=tk.Entry(ventana)
        entry_semilla.grid(row=row_idx,column=1)
        row_idx+=1
    elif tipo=="productos":
        tk.Label(ventana,text="Semilla 1 (X₀):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla1=tk.Entry(ventana)
        entry_semilla1.grid(row=row_idx,column=1)
        row_idx+=1
        tk.Label(ventana,text="Semilla 2 (X₁):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla2=tk.Entry(ventana)
        entry_semilla2.grid(row=row_idx,column=1)
        row_idx+=1
    elif tipo=="multiplicador":
        tk.Label(ventana,text="Semilla (X₀):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla=tk.Entry(ventana)
        entry_semilla.grid(row=row_idx,column=1)
        row_idx+=1
        tk.Label(ventana,text="Constante (a):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_a=tk.Entry(ventana)
        entry_a.grid(row=row_idx,column=1)
        row_idx+=1

    tk.Label(ventana,text="Cantidad de números:").grid(row=row_idx,column=0,padx=5,pady=5)
    entry_n=tk.Entry(ventana)
    entry_n.grid(row=row_idx,column=1)
    row_idx+=1

    tk.Button(ventana,text="Generar",command=generar).grid(row=row_idx,column=0,pady=10)
    tk.Button(ventana,text="Limpiar",command=limpiar).grid(row=row_idx,column=1,pady=10)
    tk.Button(ventana,text="Prueba de Medias",command=prueba_media).grid(row=row_idx,column=2,pady=10)
    tk.Button(ventana,text="Prueba de Varianza",command=prueba_varianza).grid(row=row_idx,column=3,pady=10)
    tk.Button(ventana,text="Volver",command=volver).grid(row=row_idx,column=4,pady=10)

    columns=("Yi","Valor","Xi","ri")
    tree=ttk.Treeview(ventana,columns=columns,show="headings",height=12)
    for col in columns:
        tree.heading(col,text=col)
        tree.column(col,width=100,anchor="center")
    tree.grid(row=row_idx+1,column=0,columnspan=5,padx=10,pady=10)

# ==============================
# Prueba de Uniformidad
# ==============================
class PruebaUniformidadApp(ctk.CTk):
    def __init__(self, parent=None, datos=None):
        super().__init__()
        self.title("Prueba de Uniformidad")
        self.geometry("800x700")
        self.resizable(True, True)
        self.configure(bg_color="black")
        self.datos = datos or []

        frame = ctk.CTkFrame(self, bg_color="black", fg_color="black")
        frame.pack(pady=20, padx=20, fill="both", expand=True)

        ctk.CTkLabel(frame, text="Prueba de Uniformidad", font=("Helvetica", 18, "bold"), text_color="white").pack(pady=10)

        self.m_entry = ctk.CTkEntry(frame, width=200)
        self.m_entry.insert(0, "10")
        self.m_entry.pack(pady=5)
        self.alpha_entry = ctk.CTkEntry(frame, width=200)
        self.alpha_entry.insert(0,"0.95")
        self.alpha_entry.pack(pady=5)

        self.resultado_text = scrolledtext.ScrolledText(frame, width=80, height=10, bg="black", fg="white",
                                                        font=("Courier", 10), wrap=tk.WORD)
        self.resultado_text.pack(pady=10, fill="both", expand=True)

        btn_frame = ctk.CTkFrame(frame, bg_color="black", fg_color="black")
        btn_frame.pack(pady=10)

        ctk.CTkButton(btn_frame,text="Ejecutar Prueba",command=self.ejecutar_prueba).pack(side="left",padx=5)
        ctk.CTkButton(btn_frame,text="Mostrar Histograma",command=self.mostrar_histograma).pack(side="left",padx=5)
        ctk.CTkButton(btn_frame,text="Exportar a .txt",command=self.exportar_resultados).pack(side="left",padx=5)
        ctk.CTkButton(frame, text="Volver al generador", command=self.destroy).place(x=600,y=10)

        self.canvas=None

    def ejecutar_prueba(self):
        try:
            m=int(self.m_entry.get())
            alpha=float(self.alpha_entry.get())
            if len(self.datos)==0:
                messagebox.showwarning("Advertencia","No hay datos generados.")
                return
            intervalos=np.linspace(0,1,m+1)
            frecuencia_esperada=len(self.datos)/m
            frecuencia_observada=np.zeros(m)
            for x in self.datos:
                i=np.searchsorted(intervalos,x,side='right')-1
                if 0<=i<m:
                    frecuencia_observada[i]+=1
            chi_calculado=sum((frecuencia_observada-frecuencia_esperada)**2/frecuencia_esperada)
            df=m-1
            chi_critico=stats.chi2.ppf(1-alpha,df)
            resultado=f"""
Resultados de la Prueba de Uniformidad (Chi-cuadrado):

Número de observaciones (n): {len(self.datos)}
Número de intervalos (m): {m}
Grados de libertad: {df}
Nivel de confianza: {alpha}

Frecuencia Esperada por intervalo: {frecuencia_esperada:.2f}

Chi² calculado: {chi_calculado:.4f}
Chi² crítico ({alpha}, {df}): {chi_critico:.4f}

Conclusión: 
Si Chi² calculado < Chi² crítico → Se acepta la hipótesis nula.
"""
            self.resultado_text.delete(1.0, tk.END)
            self.resultado_text.insert(tk.END,resultado)
        except Exception as e:
            messagebox.showerror("Error",f"{e}")

    def mostrar_histograma(self):
        try:
            m=int(self.m_entry.get())
            if len(self.datos)==0:
                messagebox.showwarning("Advertencia","No hay datos generados.")
                return
            fig,ax=plt.subplots(figsize=(8,5),dpi=100)
            n,bins,patches=ax.hist(self.datos,bins=m,edgecolor='green',color='green',alpha=0.8,rwidth=0.8)
            esperada=len(self.datos)/m
            ax.axhline(y=esperada,color='red',linestyle='--',linewidth=1.5,label=f'Frecuencia Esperada ({esperada:.2f})')
            kde=stats.gaussian_kde(self.datos)
            x_kde=np.linspace(0,1,100)
            y_kde=kde(x_kde)
            ax.plot(x_kde,y_kde*len(self.datos),color='yellow',linewidth=1.5,label='KDE')
            ax.set_xlabel("Intervalos (0,1)")
            ax.set_ylabel("Frecuencia Observada")
            ax.set_title("Histograma de Frecuencias con KDE")
            ax.legend()
            if self.canvas:
                self.canvas.get_tk_widget().destroy()
            self.canvas=FigureCanvasTkAgg(fig,master=self)
            self.canvas.draw()
            self.canvas.get_tk_widget().pack(pady=10,fill="both",expand=True)
        except Exception as e:
            messagebox.showerror("Error",f"{e}")

    def exportar_resultados(self):
        try:
            contenido=self.resultado_text.get(1.0,tk.END)
            with open("prueba_uniformidad.txt","w",encoding="utf-8") as f:
                f.write(contenido)
            messagebox.showinfo("Éxito","Resultados exportados a 'prueba_uniformidad.txt'")
        except Exception as e:
            messagebox.showerror("Error",f"No se pudo exportar: {e}")

# ==============================
# Generadores unificados con botones de prueba
# ==============================
def crear_ventana_generador(titulo,tipo="cuadrados"):
    ventana_menu.withdraw()
    ventana=tk.Toplevel()
    ventana.title(titulo)
    numeros_generados=[]

    def generar():
        nonlocal numeros_generados
        numeros_generados=[]
        try:
            n=int(entry_n.get())
            if tipo=="cuadrados":
                x=int(entry_semilla.get())
                d=len(str(x))
                for i in range(n):
                    y=x*x
                    y_str=str(y).zfill(2*d)
                    inicio=(len(y_str)-d)//2
                    x=int(y_str[inicio:inicio+d])
                    r=x/(10**d)
                    numeros_generados.append(r)
                    tree.insert("",tk.END,values=(f"Y{i}",y,x,f"{r:.4f}"))
            elif tipo=="productos":
                x0=int(entry_semilla1.get())
                x1=int(entry_semilla2.get())
                d=len(str(x0))
                x=[x0,x1]
                for i in range(n):
                    y=x[-2]*x[-1]
                    y_str=str(y).zfill(2*d)
                    inicio=(len(y_str)-d)//2
                    nuevo=int(y_str[inicio:inicio+d])
                    r=nuevo/(10**d)
                    numeros_generados.append(r)
                    x.append(nuevo)
                    tree.insert("",tk.END,values=(f"Y{i}",y,nuevo,f"{r:.4f}"))
            elif tipo=="multiplicador":
                x=int(entry_semilla.get())
                a=int(entry_a.get())
                d=len(str(x))
                for i in range(n):
                    y=a*x
                    y_str=str(y).zfill(2*d)
                    inicio=(len(y_str)-d)//2
                    x=int(y_str[inicio:inicio+d])
                    r=x/(10**d)
                    numeros_generados.append(r)
                    tree.insert("",tk.END,values=(f"Y{i}",y,x,f"{r:.4f}"))
        except:
            messagebox.showerror("Error","Entrada inválida")

    def limpiar():
        for widget in ventana.grid_slaves():
            if isinstance(widget,tk.Entry):
                widget.delete(0,tk.END)
        for row in tree.get_children():
            tree.delete(row)

    def prueba_media():
        if numeros_generados:
            PruebaMediasApp(datos=numeros_generados).mainloop()
        else:
            messagebox.showwarning("Advertencia","Primero genere números para la prueba de medias.")

    def prueba_varianza():
        if numeros_generados:
            PruebaVarianzaApp(datos=numeros_generados).mainloop()
        else:
            messagebox.showwarning("Advertencia","Primero genere números para la prueba de varianza.")

    def prueba_uniformidad():
        if numeros_generados:
            PruebaUniformidadApp(datos=numeros_generados).mainloop()
        else:
            messagebox.showwarning("Advertencia","Primero genere números para la prueba de uniformidad.")

    def volver():
        ventana.destroy()
        ventana_menu.deiconify()

    row_idx=0
    if tipo=="cuadrados":
        tk.Label(ventana,text="Semilla (X₀):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla=tk.Entry(ventana)
        entry_semilla.grid(row=row_idx,column=1)
        row_idx+=1
    elif tipo=="productos":
        tk.Label(ventana,text="Semilla 1 (X₀):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla1=tk.Entry(ventana)
        entry_semilla1.grid(row=row_idx,column=1)
        row_idx+=1
        tk.Label(ventana,text="Semilla 2 (X₁):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla2=tk.Entry(ventana)
        entry_semilla2.grid(row=row_idx,column=1)
        row_idx+=1
    elif tipo=="multiplicador":
        tk.Label(ventana,text="Semilla (X₀):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_semilla=tk.Entry(ventana)
        entry_semilla.grid(row=row_idx,column=1)
        row_idx+=1
        tk.Label(ventana,text="Constante (a):").grid(row=row_idx,column=0,padx=5,pady=5)
        entry_a=tk.Entry(ventana)
        entry_a.grid(row=row_idx,column=1)
        row_idx+=1

    tk.Label(ventana,text="Cantidad de números:").grid(row=row_idx,column=0,padx=5,pady=5)
    entry_n=tk.Entry(ventana)
    entry_n.grid(row=row_idx,column=1)
    row_idx+=1

    tk.Button(ventana,text="Generar",command=generar).grid(row=row_idx,column=0,pady=10)
    tk.Button(ventana,text="Limpiar",command=limpiar).grid(row=row_idx,column=1,pady=10)
    tk.Button(ventana,text="Prueba de Medias",command=prueba_media).grid(row=row_idx,column=2,pady=10)
    tk.Button(ventana,text="Prueba de Varianza",command=prueba_varianza).grid(row=row_idx,column=3,pady=10)
    tk.Button(ventana,text="Prueba de Uniformidad",command=prueba_uniformidad).grid(row=row_idx,column=4,pady=10)
    tk.Button(ventana,text="Volver",command=volver).grid(row=row_idx,column=5,pady=10)

    columns=("Yi","Valor","Xi","ri")
    tree=ttk.Treeview(ventana,columns=columns,show="headings",height=12)
    for col in columns:
        tree.heading(col,text=col)
        tree.column(col,width=100,anchor="center")
    tree.grid(row=row_idx+1,column=0,columnspan=6,padx=10,pady=10)

# ==============================
# Menú Principal
# ==============================
ventana_menu=tk.Tk()
ventana_menu.title("Menú Principal")
ventana_menu.geometry("600x400")

tk.Label(ventana_menu,text="Seleccione un algoritmo").pack(pady=20)
tk.Button(ventana_menu,text="Cuadrados Medios",width=30,command=lambda: crear_ventana_generador("Cuadrados Medios","cuadrados")).pack(pady=5)
tk.Button(ventana_menu,text="Productos Medios",width=30,command=lambda: crear_ventana_generador("Productos Medios","productos")).pack(pady=5)
tk.Button(ventana_menu,text="Multiplicador Constante",width=30,command=lambda: crear_ventana_generador("Multiplicador Constante","multiplicador")).pack(pady=5)
tk.Button(ventana_menu,text="Salir",width=30,command=ventana_menu.destroy).pack(pady=20)

ventana_menu.mainloop()

