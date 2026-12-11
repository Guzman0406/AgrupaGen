import time

import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import messagebox, ttk

from app.core.config import (
    LIMITE_MAX_PERSONAS,
    LIMITE_MIN_PERSONAS,
    MAX_GENERACIONES,
    PROB_CRUCE,
    PROB_MUTACION,
    TAMANO_POBLACION,
)
from app.modules.comparacion.service import reparto_codicioso
from app.modules.experimento.graficas import construir_figura_evolucion
from app.modules.experimento.reportes import construir_detalle_por_foro
from app.modules.genetico import fitness
from app.modules.genetico.algoritmo import ejecutar
from app.modules.personas.service import cantidad_es_valida, generar_personas
from app.gui.vista_personas_matriz import VentanaPersonasMatriz
from app.gui.vista_temas_comunes import VentanaTemasComunes

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

COLOR_FONDO = "#eef1f6"
COLOR_TARJETA = "#ffffff"
COLOR_BORDE = "#e2e5ea"
COLOR_TEXTO = "#1f2937"
COLOR_TEXTO_SUAVE = "#6b7280"
COLOR_ACENTO = "#2563eb"
COLOR_ACENTO_HOVER = "#1d4ed8"


class VentanaPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("ForoGen")
        self.geometry("1150x750")
        self.configure(fg_color=COLOR_FONDO)

        self.detalle_actual = []
        self.canvas_grafica = None
        self.personas_actual = []

     
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        self._estilizar_tablas()
        self._construir_encabezado()
        self._construir_panel_parametros()
        self._construir_panel_resultados()

    def _construir_encabezado(self):
        encabezado = ctk.CTkFrame(self, fg_color=COLOR_TARJETA, corner_radius=0, height=70)
        encabezado.grid(row=0, column=0, columnspan=2, sticky="ew")
        encabezado.grid_propagate(False)

        icono = ctk.CTkLabel(
            encabezado, text="FG", width=46, height=46, corner_radius=12,
            fg_color=COLOR_ACENTO, text_color="white", font=ctk.CTkFont(weight="bold", size=16),
        )
        icono.pack(side="left", padx=(20, 12), pady=12)

        frame_textos = ctk.CTkFrame(encabezado, fg_color="transparent")
        frame_textos.pack(side="left", pady=10)

        titulo = ctk.CTkLabel(
            frame_textos, text="ForoGen", font=ctk.CTkFont(weight="bold", size=20), text_color=COLOR_TEXTO
        )
        titulo.pack(anchor="w")

        subtitulo = ctk.CTkLabel(
            frame_textos, text="Laboratorio de asignacion optima",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
        )
        subtitulo.pack(anchor="w")

        self.boton_salir = ctk.CTkButton(
            encabezado, text="Salir", command=self.salir,
            fg_color="#ef4444", hover_color="#dc2626", text_color="white", width=90,
        )
        self.boton_salir.pack(side="right", padx=20, pady=12)

        self.boton_personas_matriz = ctk.CTkButton(
            encabezado, text="Personas y Matriz", command=self.abrir_vista_personas_matriz,
            fg_color=COLOR_TARJETA, hover_color="#f3f4f6", text_color=COLOR_ACENTO,
            border_width=1, border_color=COLOR_BORDE, width=150,
        )
        self.boton_personas_matriz.pack(side="right", padx=(0, 10), pady=12)

        self.boton_temas_comunes = ctk.CTkButton(
            encabezado, text="Temas en Comun", command=self.abrir_vista_temas_comunes,
            fg_color=COLOR_TARJETA, hover_color="#f3f4f6", text_color=COLOR_ACENTO,
            border_width=1, border_color=COLOR_BORDE, width=150,
        )
        self.boton_temas_comunes.pack(side="right", padx=(0, 10), pady=12)

    def salir(self):
        self.destroy()

    def abrir_vista_personas_matriz(self):
        if len(self.personas_actual) == 0:
            messagebox.showwarning(
                "Sin corrida todavia",
                "Corre el algoritmo primero para ver las personas de esta corrida.",
            )
            return

        VentanaPersonasMatriz(self, self.personas_actual)

    def abrir_vista_temas_comunes(self):
        if len(self.personas_actual) == 0 or len(self.detalle_actual) == 0:
            messagebox.showwarning(
                "Sin corrida todavia",
                "Corre el algoritmo primero para ver los temas en comun de esta corrida.",
            )
            return

        VentanaTemasComunes(self, self.personas_actual, self.detalle_actual)

    def _estilizar_tablas(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Treeview",
            background=COLOR_TARJETA,
            fieldbackground=COLOR_TARJETA,
            foreground=COLOR_TEXTO,
            rowheight=28,
            borderwidth=0,
        )
        estilo.configure(
            "Treeview.Heading",
            background="#f3f4f6",
            foreground=COLOR_TEXTO_SUAVE,
            relief="flat",
            font=("", 10, "bold"),
        )
        estilo.map("Treeview", background=[("selected", COLOR_ACENTO)], foreground=[("selected", "white")])

    def _construir_panel_parametros(self):
        panel = ctk.CTkFrame(self, width=260, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE, corner_radius=12)
        panel.grid(row=1, column=0, sticky="ns", padx=10, pady=10)

        titulo = ctk.CTkLabel(panel, text="Parametros del Algoritmo Genetico", font=ctk.CTkFont(weight="bold"))
        titulo.pack(pady=(10, 15), padx=10)

        self.slider_poblacion, self.label_poblacion = self._crear_slider(
            panel, "Tamano de poblacion", desde=10, hasta=200, valor_inicial=TAMANO_POBLACION, es_entero=True
        )
        self.slider_generaciones, self.label_generaciones = self._crear_slider(
            panel, "Generaciones", desde=10, hasta=500, valor_inicial=MAX_GENERACIONES, es_entero=True
        )
        self.slider_mutacion, self.label_mutacion = self._crear_slider(
            panel, "Probabilidad de mutacion", desde=0.0, hasta=1.0, valor_inicial=PROB_MUTACION, es_entero=False
        )
        self.slider_cruce, self.label_cruce = self._crear_slider(
            panel, "Probabilidad de cruce", desde=0.0, hasta=1.0, valor_inicial=PROB_CRUCE, es_entero=False
        )

        etiqueta_cantidad = ctk.CTkLabel(panel, text=f"Numero de personas ({LIMITE_MIN_PERSONAS}-{LIMITE_MAX_PERSONAS})")
        etiqueta_cantidad.pack(pady=(10, 2), padx=10, anchor="w")
        self.entrada_cantidad = ctk.CTkEntry(panel, placeholder_text="Ej. 100")
        self.entrada_cantidad.insert(0, "100")
        self.entrada_cantidad.pack(pady=(0, 5), padx=10, fill="x")

        etiqueta_semilla = ctk.CTkLabel(panel, text="Semilla aleatoria (opcional)")
        etiqueta_semilla.pack(pady=(15, 2), padx=10, anchor="w")
        self.entrada_semilla = ctk.CTkEntry(panel, placeholder_text="Ej. 42")
        self.entrada_semilla.pack(pady=(0, 15), padx=10, fill="x")

        self.boton_correr = ctk.CTkButton(
            panel, text="Ejecutar Algoritmo Genetico", command=self.correr_algoritmo,
            fg_color=COLOR_ACENTO, hover_color=COLOR_ACENTO_HOVER, text_color="white",
        )
        self.boton_correr.pack(pady=10, padx=10, fill="x")

        self.etiqueta_estado = ctk.CTkLabel(panel, text="Listo")
        self.etiqueta_estado.pack(pady=5, padx=10)

        self._construir_glosario(panel)

    def _construir_glosario(self, contenedor):
        separador = ctk.CTkFrame(contenedor, height=1, fg_color=COLOR_BORDE)
        separador.pack(pady=(15, 10), padx=10, fill="x")

        titulo_glosario = ctk.CTkLabel(
            contenedor, text="Glosario", font=ctk.CTkFont(weight="bold", size=12), text_color=COLOR_TEXTO
        )
        titulo_glosario.pack(padx=10, anchor="w")

        terminos = [
            ("Tam. poblacion", "Cuantos repartos distintos prueba el algoritmo en cada generacion."),
            ("Generaciones", "Cuantas veces se repite el ciclo de seleccionar, cruzar y mutar."),
            ("Prob. mutacion", "Probabilidad de que un hijo sufra un cambio aleatorio (mueve a 1 persona de foro)."),
            ("Prob. cruce", "Probabilidad de combinar dos padres para crear un hijo, en vez de clonar uno solo."),
        ]

        for nombre, explicacion in terminos:
            fila = ctk.CTkFrame(contenedor, fg_color="transparent")
            fila.pack(pady=4, padx=10, fill="x")

            etiqueta_nombre = ctk.CTkLabel(
                fila, text=nombre, font=ctk.CTkFont(weight="bold", size=11),
                text_color=COLOR_ACENTO, anchor="w",
            )
            etiqueta_nombre.pack(anchor="w")

            etiqueta_explicacion = ctk.CTkLabel(
                fila, text=explicacion, font=ctk.CTkFont(size=11), text_color=COLOR_TEXTO_SUAVE,
                wraplength=220, justify="left", anchor="w",
            )
            etiqueta_explicacion.pack(anchor="w", fill="x")

    def _crear_slider(self, contenedor, texto, desde, hasta, valor_inicial, es_entero):
        fila_encabezado = ctk.CTkFrame(contenedor, fg_color="transparent")
        fila_encabezado.pack(pady=(10, 0), padx=10, fill="x")

        etiqueta_nombre = ctk.CTkLabel(fila_encabezado, text=texto)
        etiqueta_nombre.pack(side="left")

        formato_valor = str(valor_inicial) if es_entero else f"{valor_inicial:.2f}"
        etiqueta_valor = ctk.CTkLabel(fila_encabezado, text=formato_valor)
        etiqueta_valor.pack(side="right")

        pasos = (hasta - desde) if es_entero else 100

        def al_mover(valor):
            if es_entero:
                etiqueta_valor.configure(text=str(round(valor)))
            else:
                etiqueta_valor.configure(text=f"{valor:.2f}")

        slider = ctk.CTkSlider(
            contenedor, from_=desde, to=hasta, number_of_steps=pasos, command=al_mover
        )
        slider.set(valor_inicial)
        slider.pack(pady=(0, 5), padx=10, fill="x")

        return slider, etiqueta_valor

    def _construir_panel_resultados(self):
        panel = ctk.CTkFrame(self)
        panel.grid(row=1, column=1, sticky="nsew", padx=(0, 10), pady=10)

        panel.grid_rowconfigure(0, weight=1)
        panel.grid_rowconfigure(1, weight=1)
        panel.grid_columnconfigure(0, weight=1)

        self.frame_grafica = ctk.CTkFrame(panel, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE, corner_radius=12)
        self.frame_grafica.grid(row=0, column=0, sticky="nsew", padx=10, pady=(10, 5))

        frame_abajo = ctk.CTkFrame(panel, fg_color="transparent")
        frame_abajo.grid(row=1, column=0, sticky="nsew", padx=10, pady=(5, 10))
        frame_abajo.grid_columnconfigure(0, weight=1)
        frame_abajo.grid_columnconfigure(1, weight=1)
        frame_abajo.grid_rowconfigure(0, weight=1)

        self._construir_tabla_reparto(frame_abajo)
        self._construir_tabla_comparacion(frame_abajo)

    def _construir_tabla_reparto(self, contenedor):
        frame = ctk.CTkFrame(contenedor, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE, corner_radius=12)
        frame.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

        etiqueta = ctk.CTkLabel(frame, text="Mejor Reparto Encontrado", font=ctk.CTkFont(weight="bold"))
        etiqueta.pack(pady=5)

        columnas = ("tema", "cantidad", "satisfechas")
        self.tabla_reparto = ttk.Treeview(frame, columns=columnas, show="headings", height=8)
        self.tabla_reparto.heading("tema", text="Tema")
        self.tabla_reparto.heading("cantidad", text="Personas")
        self.tabla_reparto.heading("satisfechas", text="Satisfechas")
        self.tabla_reparto.column("tema", width=160)
        self.tabla_reparto.column("cantidad", width=70, anchor="center")
        self.tabla_reparto.column("satisfechas", width=80, anchor="center")
        self.tabla_reparto.bind("<<TreeviewSelect>>", self.mostrar_miembros_seleccionados)

    
        self.caja_miembros = ctk.CTkTextbox(frame, height=80)
        self.caja_miembros.pack(side="bottom", pady=(0, 10), padx=10, fill="x")
        self.caja_miembros.insert("1.0", "Haz clic en un foro de la tabla para ver quienes estan en el.")

        etiqueta_ids = ctk.CTkLabel(frame, text="IDs asignados a ese foro:")
        etiqueta_ids.pack(side="bottom", pady=(10, 2), padx=10, anchor="w")

        self.tabla_reparto.pack(side="top", fill="both", expand=True, padx=10, pady=(0, 5))

    def _construir_tabla_comparacion(self, contenedor):
        frame = ctk.CTkFrame(contenedor, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE, corner_radius=12)
        frame.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        etiqueta = ctk.CTkLabel(frame, text="Comparacion con el Codicioso", font=ctk.CTkFont(weight="bold"))
        etiqueta.pack(pady=5)

        columnas = ("metodo", "o1", "o2", "o3", "aptitud", "tiempo")
        self.tabla_comparacion = ttk.Treeview(frame, columns=columnas, show="headings", height=4)
        self.tabla_comparacion.heading("metodo", text="Metodo")
        self.tabla_comparacion.heading("o1", text="O1")
        self.tabla_comparacion.heading("o2", text="O2")
        self.tabla_comparacion.heading("o3", text="O3")
        self.tabla_comparacion.heading("aptitud", text="A")
        self.tabla_comparacion.heading("tiempo", text="Tiempo (s)")
        for columna in columnas:
            self.tabla_comparacion.column(columna, width=85, anchor="center")
        self.tabla_comparacion.column("metodo", width=100, anchor="w")
        self.tabla_comparacion.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.tabla_comparacion.tag_configure("genetico", background="#1f6aa5", foreground="white")

    def correr_algoritmo(self):
        texto_cantidad = self.entrada_cantidad.get().strip()
        try:
            cantidad_personas = int(texto_cantidad)
        except ValueError:
            messagebox.showerror("Numero invalido", "El numero de personas debe ser un entero.")
            return

        if not cantidad_es_valida(cantidad_personas):
            messagebox.showerror(
                "Numero fuera de rango",
                f"El numero de personas debe estar entre {LIMITE_MIN_PERSONAS} y {LIMITE_MAX_PERSONAS}.",
            )
            return

        self.etiqueta_estado.configure(text="Ejecutando...")
        self.update()  

        tamano_poblacion = round(self.slider_poblacion.get())
        max_generaciones = round(self.slider_generaciones.get())
        prob_mutacion = self.slider_mutacion.get()
        prob_cruce = self.slider_cruce.get()

        texto_semilla = self.entrada_semilla.get().strip()
        semilla = int(texto_semilla) if texto_semilla != "" else None

        personas = generar_personas(cantidad=cantidad_personas, semilla=semilla)
        self.personas_actual = personas
        personas_por_id = {}
        for persona in personas:
            personas_por_id[persona.id] = persona

        inicio_genetico = time.time()
        resultado_genetico = ejecutar(
            personas,
            tamano_poblacion=tamano_poblacion,
            max_generaciones=max_generaciones,
            prob_cruce=prob_cruce,
            prob_mutacion=prob_mutacion,
            semilla=semilla,
        )
        tiempo_genetico = time.time() - inicio_genetico
        evaluacion_genetico = fitness.evaluar(resultado_genetico["mejor_individuo"], personas_por_id)

        inicio_codicioso = time.time()
        reparto_codicioso_actual = reparto_codicioso(personas)
        tiempo_codicioso = time.time() - inicio_codicioso
        evaluacion_codicioso = fitness.evaluar(reparto_codicioso_actual, personas_por_id)

        self.detalle_actual = construir_detalle_por_foro(resultado_genetico["mejor_individuo"], personas_por_id)
        self._llenar_tabla_reparto(self.detalle_actual)
        self._llenar_tabla_comparacion(evaluacion_genetico, tiempo_genetico, evaluacion_codicioso, tiempo_codicioso)
        self._mostrar_grafica(resultado_genetico["historial_mejor"], resultado_genetico["historial_promedio"])

        self.etiqueta_estado.configure(text=f"Completado en {tiempo_genetico:.2f} s")

    def _llenar_tabla_reparto(self, detalle):
        for fila in self.tabla_reparto.get_children():
            self.tabla_reparto.delete(fila)

        for fila in detalle:
            self.tabla_reparto.insert("", "end", values=(fila["tema"], fila["cantidad"], fila["satisfechas"]))

    def _llenar_tabla_comparacion(self, evaluacion_genetico, tiempo_genetico, evaluacion_codicioso, tiempo_codicioso):
        for fila in self.tabla_comparacion.get_children():
            self.tabla_comparacion.delete(fila)

        self.tabla_comparacion.insert(
            "", "end",
            values=(
                "Genetico",
                f"{evaluacion_genetico['o1']:.3f}",
                f"{evaluacion_genetico['o2']:.3f}",
                f"{evaluacion_genetico['o3']:.3f}",
                f"{evaluacion_genetico['aptitud']:.3f}",
                f"{tiempo_genetico:.2f}",
            ),
            tags=("genetico",),
        )
        self.tabla_comparacion.insert(
            "", "end",
            values=(
                "Codicioso",
                f"{evaluacion_codicioso['o1']:.3f}",
                f"{evaluacion_codicioso['o2']:.3f}",
                f"{evaluacion_codicioso['o3']:.3f}",
                f"{evaluacion_codicioso['aptitud']:.3f}",
                f"{tiempo_codicioso:.2f}",
            ),
        )

    def mostrar_miembros_seleccionados(self, evento):
        seleccion = self.tabla_reparto.selection()
        if len(seleccion) == 0:
            return

        indice = self.tabla_reparto.index(seleccion[0])
        fila = self.detalle_actual[indice]

        texto = fila["tema"] + ": " + ", ".join(fila["miembros"])
        self.caja_miembros.delete("1.0", "end")
        self.caja_miembros.insert("1.0", texto)

    def _mostrar_grafica(self, historial_mejor, historial_promedio):
        if self.canvas_grafica is not None:
            self.canvas_grafica.get_tk_widget().destroy()

        figura = construir_figura_evolucion(historial_mejor, historial_promedio)
        self.canvas_grafica = FigureCanvasTkAgg(figura, master=self.frame_grafica)
        self.canvas_grafica.draw()
        self.canvas_grafica.get_tk_widget().pack(fill="both", expand=True)


def iniciar_gui():
    ventana = VentanaPrincipal()
    ventana.mainloop()