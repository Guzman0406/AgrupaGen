import tkinter as tk
from tkinter import ttk

import customtkinter as ctk

from app.core.config import TEMAS, obtener_distancia

COLOR_FONDO = "#eef1f6"
COLOR_TARJETA = "#ffffff"
COLOR_BORDE = "#e2e5ea"
COLOR_TEXTO = "#1f2937"
COLOR_TEXTO_SUAVE = "#6b7280"
COLOR_ACENTO = "#2563eb"
COLOR_ACENTO_HOVER = "#1d4ed8"

COLOR_VERDE_OSCURO = "#15803d"
COLOR_VERDE_CLARO = "#86efac"
COLOR_AMARILLO = "#fde047"
COLOR_ROJO_CLARO = "#fca5a5"

TODOS_LOS_TEMAS = "Todos los temas"


def _color_para_distancia(distancia):
    # Devuelve (color_fondo, color_texto) segun que tan lejos estan dos temas
    if distancia == 0.0:
        return COLOR_VERDE_OSCURO, "white"
    if distancia == 0.3:
        return COLOR_VERDE_CLARO, COLOR_TEXTO
    if distancia == 0.6:
        return COLOR_AMARILLO, COLOR_TEXTO
    return COLOR_ROJO_CLARO, COLOR_TEXTO


class VentanaPersonasMatriz(ctk.CTkToplevel):
    # Vista de solo consulta: muestra las personas de la corrida actual
    # (las mismas que ya genero correr_algoritmo, no genera unas nuevas)
    # y la matriz de afinidad fija entre temas.
    def __init__(self, master, personas):
        super().__init__(master)
        self.title("ForoGen - Personas y Matriz de Afinidad")
        self.geometry("1150x750")
        self.configure(fg_color=COLOR_FONDO)

        self.personas = personas
        self.personas_por_id = {}
        for persona in personas:
            self.personas_por_id[persona.id] = persona

        self.filtro_tema = TODOS_LOS_TEMAS
        self.persona_seleccionada = None

        self._construir_encabezado()
        self._construir_tabview()

    def _construir_encabezado(self):
        encabezado = ctk.CTkFrame(self, fg_color=COLOR_TARJETA, corner_radius=0, height=70)
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        frame_textos = ctk.CTkFrame(encabezado, fg_color="transparent")
        frame_textos.pack(side="left", padx=20, pady=12)

        titulo = ctk.CTkLabel(
            frame_textos, text="Personas y Matriz de Afinidad",
            font=ctk.CTkFont(weight="bold", size=18), text_color=COLOR_TEXTO,
        )
        titulo.pack(anchor="w")

        subtitulo = ctk.CTkLabel(
            frame_textos,
            text=f"Explora las preferencias individuales de las {len(self.personas)} personas "
                 "o consulta las distancias tematicas fijas.",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
        )
        subtitulo.pack(anchor="w")

        etiqueta_n = ctk.CTkLabel(
            encabezado, text=f"N = {len(self.personas)} personas  |  K = {len(TEMAS)} temas",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
        )
        etiqueta_n.pack(side="right", padx=20)

    def _construir_tabview(self):
        self.tabview = ctk.CTkTabview(self, fg_color=COLOR_TARJETA)
        self.tabview.pack(pady=10, padx=20, fill="both", expand=True)

        tab_personas = self.tabview.add("Personas")
        tab_matriz = self.tabview.add("Matriz de Afinidad")

        self._construir_tab_personas(tab_personas)
        self._construir_tab_matriz(tab_matriz)

    # ------------------------------------------------------------------
    # Pestaña Personas
    # ------------------------------------------------------------------
    def _construir_tab_personas(self, contenedor):
        cuerpo = ctk.CTkFrame(contenedor, fg_color="transparent")
        cuerpo.pack(fill="both", expand=True, padx=10, pady=10)
        cuerpo.grid_columnconfigure(0, weight=0)
        cuerpo.grid_columnconfigure(1, weight=1)
        cuerpo.grid_columnconfigure(2, weight=0)
        cuerpo.grid_rowconfigure(0, weight=1)

        self._construir_filtro_temas(cuerpo)
        self._construir_tabla_personas(cuerpo)
        self._construir_detalle_persona(cuerpo)

    def _construir_filtro_temas(self, contenedor):
        frame = ctk.CTkScrollableFrame(
            contenedor, width=190, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE
        )
        frame.grid(row=0, column=0, sticky="ns", padx=(0, 10))

        titulo = ctk.CTkLabel(frame, text="Gusto principal", font=ctk.CTkFont(weight="bold", size=12))
        titulo.pack(pady=(5, 0), padx=5, anchor="w")

        subtitulo = ctk.CTkLabel(
            frame, text="Filtrar por tema favorito",
            font=ctk.CTkFont(size=10), text_color=COLOR_TEXTO_SUAVE,
        )
        subtitulo.pack(pady=(0, 10), padx=5, anchor="w")

        conteos = {}
        for tema in TEMAS:
            conteos[tema] = 0
        for persona in self.personas:
            conteos[persona.gusto_principal] += 1

        self.botones_filtro = {}

        opciones = [TODOS_LOS_TEMAS] + list(TEMAS)
        for opcion in opciones:
            if opcion == TODOS_LOS_TEMAS:
                texto = f"{TODOS_LOS_TEMAS} ({len(self.personas)})"
            else:
                texto = f"{opcion} ({conteos[opcion]})"

            boton = ctk.CTkButton(
                frame, text=texto, anchor="w",
                fg_color=COLOR_ACENTO if opcion == self.filtro_tema else "transparent",
                text_color="white" if opcion == self.filtro_tema else COLOR_TEXTO,
                hover_color="#dbeafe",
                command=lambda opcion=opcion: self._al_filtrar(opcion),
            )
            boton.pack(pady=2, padx=5, fill="x")
            self.botones_filtro[opcion] = boton

    def _al_filtrar(self, tema):
        self.filtro_tema = tema
        for opcion, boton in self.botones_filtro.items():
            if opcion == tema:
                boton.configure(fg_color=COLOR_ACENTO, text_color="white")
            else:
                boton.configure(fg_color="transparent", text_color=COLOR_TEXTO)
        self._refrescar_tabla()

    def _personas_filtradas(self):
        resultado = []
        for persona in self.personas:
            if self.filtro_tema != TODOS_LOS_TEMAS and persona.gusto_principal != self.filtro_tema:
                continue
            resultado.append(persona)
        return resultado

    def _construir_tabla_personas(self, contenedor):
        frame = ctk.CTkFrame(contenedor, fg_color="transparent")
        frame.grid(row=0, column=1, sticky="nsew", padx=(0, 10))
        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        fila_titulos = ctk.CTkFrame(frame, fg_color="transparent")
        fila_titulos.grid(row=0, column=0, sticky="ew", pady=(0, 5))

        self.etiqueta_contador = ctk.CTkLabel(
            fila_titulos, text="", font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE
        )
        self.etiqueta_contador.pack(side="left")

        etiqueta_ayuda = ctk.CTkLabel(
            fila_titulos, text="Puntaje mas alto en verde - Puntajes >= 7 en negrita",
            font=ctk.CTkFont(size=11), text_color=COLOR_TEXTO_SUAVE,
        )
        etiqueta_ayuda.pack(side="right")

        # Contenedor con scroll vertical Y horizontal (el deslizador de abajo
        # es para desplazarse a la derecha y ver los temas que no caben a la vista).
        contenedor_scroll = ctk.CTkFrame(frame, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE)
        contenedor_scroll.grid(row=1, column=0, sticky="nsew")
        contenedor_scroll.grid_rowconfigure(0, weight=1)
        contenedor_scroll.grid_columnconfigure(0, weight=1)

        canvas = tk.Canvas(contenedor_scroll, bg=COLOR_TARJETA, highlightthickness=0)
        canvas.grid(row=0, column=0, sticky="nsew")

        scrollbar_vertical = ttk.Scrollbar(contenedor_scroll, orient="vertical", command=canvas.yview)
        scrollbar_vertical.grid(row=0, column=1, sticky="ns")

        scrollbar_horizontal = ttk.Scrollbar(contenedor_scroll, orient="horizontal", command=canvas.xview)
        scrollbar_horizontal.grid(row=1, column=0, sticky="ew")

        canvas.configure(yscrollcommand=scrollbar_vertical.set, xscrollcommand=scrollbar_horizontal.set)

        self.frame_tabla = ctk.CTkFrame(canvas, fg_color=COLOR_TARJETA)
        canvas.create_window((0, 0), window=self.frame_tabla, anchor="nw")

        def _al_cambiar_tamano(evento):
            canvas.configure(scrollregion=canvas.bbox("all"))

        self.frame_tabla.bind("<Configure>", _al_cambiar_tamano)

        self._refrescar_tabla()

    def _refrescar_tabla(self):
        for hijo in self.frame_tabla.winfo_children():
            hijo.destroy()

        personas_mostradas = self._personas_filtradas()
        self.etiqueta_contador.configure(
            text=f"Mostrando {len(personas_mostradas)} de {len(self.personas)} personas"
        )

        encabezado = ctk.CTkFrame(self.frame_tabla, fg_color="#f3f4f6")
        encabezado.pack(fill="x")
        self._agregar_celda(encabezado, "ID", ancho=8, negrita=True)
        self._agregar_celda(encabezado, "GUSTO PRINCIPAL", ancho=22, negrita=True)
        for tema in TEMAS:
            self._agregar_celda(encabezado, tema[:4].upper(), ancho=6, negrita=True)

        for persona in personas_mostradas:
            self._agregar_fila_persona(persona)

    def _agregar_celda(self, contenedor, texto, ancho, negrita=False, color_fondo=None, color_texto=None):
        etiqueta = ctk.CTkLabel(
            contenedor, text=str(texto), width=ancho * 8,
            font=ctk.CTkFont(weight="bold" if negrita else "normal", size=11),
            fg_color=color_fondo if color_fondo else "transparent",
            text_color=color_texto if color_texto else COLOR_TEXTO,
        )
        etiqueta.pack(side="left", padx=1, pady=1)
        return etiqueta

    def _agregar_fila_persona(self, persona):
        fila = ctk.CTkFrame(self.frame_tabla, fg_color="transparent")
        fila.pack(fill="x")

        maximo = max(persona.puntajes.values())

        self._agregar_celda(fila, persona.id, ancho=8)
        self._agregar_celda(fila, persona.gusto_principal, ancho=22)

        for tema in TEMAS:
            puntaje = persona.puntajes[tema]
            if puntaje == maximo:
                self._agregar_celda(fila, puntaje, ancho=6, negrita=True, color_fondo=COLOR_VERDE_CLARO)
            elif puntaje >= 7:
                self._agregar_celda(fila, puntaje, ancho=6, negrita=True)
            else:
                self._agregar_celda(fila, puntaje, ancho=6)

        fila.bind("<Button-1>", lambda evento, persona=persona: self._mostrar_detalle(persona))
        for hijo in fila.winfo_children():
            hijo.bind("<Button-1>", lambda evento, persona=persona: self._mostrar_detalle(persona))

    def _construir_detalle_persona(self, contenedor):
        frame = ctk.CTkFrame(
            contenedor, width=220, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE
        )
        frame.grid(row=0, column=2, sticky="ns")
        frame.grid_propagate(False)

        titulo = ctk.CTkLabel(frame, text="DETALLE DE PERSONA", font=ctk.CTkFont(weight="bold", size=12))
        titulo.pack(pady=10, padx=10, anchor="w")

        self.frame_detalle_contenido = ctk.CTkFrame(frame, fg_color="transparent")
        self.frame_detalle_contenido.pack(fill="both", expand=True, padx=10)

        ctk.CTkLabel(
            self.frame_detalle_contenido, text="Haz clic en una persona de la tabla.",
            font=ctk.CTkFont(size=11), text_color=COLOR_TEXTO_SUAVE, wraplength=180, justify="left",
        ).pack(pady=10)

    def _mostrar_detalle(self, persona):
        self.persona_seleccionada = persona

        for hijo in self.frame_detalle_contenido.winfo_children():
            hijo.destroy()

        maximo = max(persona.puntajes.values())

        ctk.CTkLabel(
            self.frame_detalle_contenido, text=f"ID: {persona.id}", font=ctk.CTkFont(weight="bold")
        ).pack(anchor="w", pady=2)
        ctk.CTkLabel(
            self.frame_detalle_contenido, text=f"Max: {maximo}", font=ctk.CTkFont(size=11)
        ).pack(anchor="w", pady=2)
        ctk.CTkLabel(
            self.frame_detalle_contenido, text=f"Gusto principal: {persona.gusto_principal}",
            font=ctk.CTkFont(size=11, weight="bold"), text_color=COLOR_VERDE_OSCURO,
            wraplength=180, justify="left",
        ).pack(anchor="w", pady=(5, 2))

        gustos_cercanos = [
            tema for tema in TEMAS if tema != persona.gusto_principal and persona.le_gusta(tema)
        ]
        ctk.CTkLabel(
            self.frame_detalle_contenido, text="Gustos cercanos (>= 7):",
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", pady=(10, 2))

        if len(gustos_cercanos) == 0:
            ctk.CTkLabel(
                self.frame_detalle_contenido, text="Ninguno",
                font=ctk.CTkFont(size=11), text_color=COLOR_TEXTO_SUAVE,
            ).pack(anchor="w")
        else:
            frame_etiquetas = ctk.CTkFrame(self.frame_detalle_contenido, fg_color="transparent")
            frame_etiquetas.pack(anchor="w", fill="x")
            for tema in gustos_cercanos:
                ctk.CTkLabel(
                    frame_etiquetas, text=tema, font=ctk.CTkFont(size=10),
                    fg_color="#dbeafe", text_color=COLOR_ACENTO, corner_radius=6,
                ).pack(side="left", padx=2, pady=2)

        ctk.CTkLabel(
            self.frame_detalle_contenido, text="Sus 10 puntajes:",
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", pady=(10, 2))

        for tema in TEMAS:
            puntaje = persona.puntajes[tema]
            es_principal = tema == persona.gusto_principal
            ctk.CTkLabel(
                self.frame_detalle_contenido, text=f"{tema}: {puntaje}",
                font=ctk.CTkFont(size=10, weight="bold" if es_principal else "normal"),
                text_color=COLOR_VERDE_OSCURO if es_principal else COLOR_TEXTO,
                wraplength=180, justify="left", anchor="w",
            ).pack(anchor="w")

    # ------------------------------------------------------------------
    # Pestaña Matriz de Afinidad
    # ------------------------------------------------------------------
    def _construir_tab_matriz(self, contenedor):
        titulo = ctk.CTkLabel(
            contenedor, text=f"Matriz de Afinidad ({len(TEMAS)} x {len(TEMAS)})",
            font=ctk.CTkFont(weight="bold", size=16),
        )
        titulo.pack(pady=(10, 5), padx=10, anchor="w")

        descripcion = ctk.CTkLabel(
            contenedor,
            text="0.0 mismo tema, 0.3 temas cercanos, 0.6 a 2 pasos, 0.9 temas lejanos. "
                 "Matriz fija, no cambia durante el algoritmo.",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE, justify="left",
        )
        descripcion.pack(padx=10, anchor="w")

        leyenda = ctk.CTkFrame(contenedor, fg_color="transparent")
        leyenda.pack(pady=10, padx=10, anchor="w")
        valores_leyenda = [
            (0.0, "0.0 mismo tema"),
            (0.3, "0.3 cercano"),
            (0.6, "0.6 a 2 pasos"),
            (0.9, "0.9 lejano"),
        ]
        for valor, texto in valores_leyenda:
            color_fondo, color_texto = _color_para_distancia(valor)
            ctk.CTkLabel(
                leyenda, text=texto, fg_color=color_fondo, text_color=color_texto,
                corner_radius=6, width=100,
            ).pack(side="left", padx=5)

        frame_tabla = ctk.CTkScrollableFrame(
            contenedor, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE
        )
        frame_tabla.pack(padx=10, pady=10, fill="both", expand=True)

        fila_encabezado = ctk.CTkFrame(frame_tabla, fg_color="transparent")
        fila_encabezado.pack()
        ctk.CTkLabel(fila_encabezado, text="", width=130).pack(side="left")
        for tema in TEMAS:
            ctk.CTkLabel(
                fila_encabezado, text=tema[:8], width=80, font=ctk.CTkFont(size=10, weight="bold")
            ).pack(side="left", padx=1)

        for tema_fila in TEMAS:
            fila = ctk.CTkFrame(frame_tabla, fg_color="transparent")
            fila.pack()
            ctk.CTkLabel(
                fila, text=tema_fila, width=130, font=ctk.CTkFont(size=10, weight="bold"), anchor="w"
            ).pack(side="left", padx=1)

            for tema_columna in TEMAS:
                distancia = obtener_distancia(tema_fila, tema_columna)
                color_fondo, color_texto = _color_para_distancia(distancia)
                ctk.CTkLabel(
                    fila, text=f"{distancia:.1f}", width=80,
                    fg_color=color_fondo, text_color=color_texto, font=ctk.CTkFont(size=10),
                ).pack(side="left", padx=1, pady=1)

        nota = ctk.CTkLabel(
            contenedor,
            text="La distancia se usa para calcular O2: que tan lejos quedo cada persona de su gusto principal.",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
        )
        nota.pack(pady=(0, 10), padx=10, anchor="w")
