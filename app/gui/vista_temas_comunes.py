import customtkinter as ctk

from app.core.config import PUNTAJE_GUSTO_CERCANO, TEMAS

COLOR_FONDO = "#eef1f6"
COLOR_TARJETA = "#ffffff"
COLOR_BORDE = "#e2e5ea"
COLOR_TEXTO = "#1f2937"
COLOR_TEXTO_SUAVE = "#6b7280"
COLOR_ACENTO = "#2563eb"

COLOR_VERDE_OSCURO = "#15803d"
COLOR_VERDE_CLARO = "#86efac"
COLOR_BLANCO = "#f9fafb"


def _color_para_puntaje(puntaje, es_gusto_principal):
   
    if es_gusto_principal:
        return COLOR_VERDE_OSCURO, "white"
    if puntaje >= PUNTAJE_GUSTO_CERCANO:
        return COLOR_VERDE_CLARO, COLOR_TEXTO
    return COLOR_BLANCO, COLOR_TEXTO


class VentanaTemasComunes(ctk.CTkToplevel):
 
    def __init__(self, master, personas, detalle_por_foro):
        super().__init__(master)
        self.title("ForoGen - Temas en Comun por Foro")
        self.geometry("1150x750")
        self.configure(fg_color=COLOR_FONDO)

        self.personas_por_id = {}
        for persona in personas:
            self.personas_por_id[persona.id] = persona

        self.detalle_por_foro = detalle_por_foro
        self.temas_disponibles = [fila["tema"] for fila in detalle_por_foro]

        self._construir_encabezado(len(personas))
        self._construir_selector()
        self._construir_cuerpo()

        self._mostrar_foro(self.temas_disponibles[0])

    def _construir_encabezado(self, cantidad_personas):
        encabezado = ctk.CTkFrame(self, fg_color=COLOR_TARJETA, corner_radius=0, height=70)
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        frame_textos = ctk.CTkFrame(encabezado, fg_color="transparent")
        frame_textos.pack(side="left", padx=20, pady=12)

        titulo = ctk.CTkLabel(
            frame_textos, text="Temas en Comun por Foro",
            font=ctk.CTkFont(weight="bold", size=18), text_color=COLOR_TEXTO,
        )
        titulo.pack(anchor="w")

        subtitulo = ctk.CTkLabel(
            frame_textos, text="Compara los puntajes de las personas dentro de un mismo foro.",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
        )
        subtitulo.pack(anchor="w")

        boton_salir = ctk.CTkButton(
            encabezado, text="Salir", command=self.destroy,
            fg_color="#ef4444", hover_color="#dc2626", text_color="white", width=90,
        )
        boton_salir.pack(side="right", padx=20, pady=12)

        etiqueta_n = ctk.CTkLabel(
            encabezado,
            text=f"N = {cantidad_personas} personas  |  K = {len(self.temas_disponibles)} foros",
            font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
        )
        etiqueta_n.pack(side="right", padx=20)

    def _construir_selector(self):
        frame = ctk.CTkFrame(self, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE)
        frame.pack(padx=20, pady=10, fill="x")

        etiqueta = ctk.CTkLabel(frame, text="Foro:", font=ctk.CTkFont(weight="bold"))
        etiqueta.pack(side="left", padx=(15, 5), pady=12)

        self.selector_foro = ctk.CTkOptionMenu(
            frame, values=self.temas_disponibles, command=self._mostrar_foro,
            fg_color=COLOR_ACENTO, button_color=COLOR_ACENTO,
        )
        self.selector_foro.pack(side="left", padx=5, pady=12)

        self.etiqueta_cantidad_foro = ctk.CTkLabel(
            frame, text="", font=ctk.CTkFont(weight="bold"), text_color=COLOR_ACENTO
        )
        self.etiqueta_cantidad_foro.pack(side="left", padx=15, pady=12)

    def _construir_cuerpo(self):
        tarjeta = ctk.CTkFrame(self, fg_color=COLOR_TARJETA, border_width=1, border_color=COLOR_BORDE)
        tarjeta.pack(padx=20, pady=(0, 10), fill="both", expand=True)

        titulo = ctk.CTkLabel(
            tarjeta, text="Temas en comun por foro", font=ctk.CTkFont(weight="bold", size=14)
        )
        titulo.pack(pady=(15, 5), padx=15, anchor="w")

        self.etiqueta_resumen = ctk.CTkLabel(
            tarjeta, text="", font=ctk.CTkFont(size=12), text_color=COLOR_TEXTO_SUAVE,
            wraplength=1050, justify="left",
        )
        self.etiqueta_resumen.pack(padx=15, anchor="w")

        self.frame_leyenda_chips = ctk.CTkFrame(tarjeta, fg_color="transparent")
        self.frame_leyenda_chips.pack(pady=10, padx=15, anchor="w")
        for texto, color_fondo, color_texto in [
            ("Gusto principal", COLOR_VERDE_OSCURO, "white"),
            ("Puntaje >= 7", COLOR_VERDE_CLARO, COLOR_TEXTO),
            ("Menos de 7", COLOR_BLANCO, COLOR_TEXTO),
        ]:
            ctk.CTkLabel(
                self.frame_leyenda_chips, text=texto, fg_color=color_fondo, text_color=color_texto,
                corner_radius=6, width=110,
            ).pack(side="left", padx=5)

        self.frame_tabla = ctk.CTkScrollableFrame(tarjeta, fg_color=COLOR_TARJETA)
        self.frame_tabla.pack(padx=15, pady=10, fill="both", expand=True)

        nota = ctk.CTkLabel(
            tarjeta,
            text="Verde oscuro: gusto principal. Verde claro: puntaje de 7 o mas. Blanco: menos de 7. "
                 "Si una columna se ve verde de arriba a abajo, ese tema es comun en el foro. "
                 "Si una fila se ve casi toda en blanco, esa persona quedo sola en el foro.",
            font=ctk.CTkFont(size=11), text_color=COLOR_TEXTO_SUAVE,
            wraplength=1050, justify="left",
        )
        nota.pack(pady=(0, 15), padx=15, anchor="w")

    
    def _mostrar_foro(self, tema_foro):
        fila_foro = None
        for fila in self.detalle_por_foro:
            if fila["tema"] == tema_foro:
                fila_foro = fila
                break

        miembros_ids = fila_foro["miembros"]
        miembros = [self.personas_por_id[pid] for pid in miembros_ids]

        self.etiqueta_cantidad_foro.configure(text=f"{len(miembros)} personas en este foro")

        self._actualizar_resumen(tema_foro, miembros)
        self._actualizar_tabla(miembros)

    def _actualizar_resumen(self, tema_foro, miembros):
        conteos = {}
        for tema in TEMAS:
            conteos[tema] = 0
            for persona in miembros:
                if persona.puntajes[tema] >= PUNTAJE_GUSTO_CERCANO:
                    conteos[tema] += 1

        otros_temas = [tema for tema in TEMAS if tema != tema_foro]
        otros_ordenados_desc = sorted(otros_temas, key=lambda tema: conteos[tema], reverse=True)
        segundo_tema = otros_ordenados_desc[0]

        candidatos_tercero = [tema for tema in otros_temas if tema != segundo_tema]
        tercer_tema = min(candidatos_tercero, key=lambda tema: conteos[tema])

        total = len(miembros)
        texto = (
            f"{conteos[tema_foro]} de {total} comparten {tema_foro}, "
            f"{conteos[segundo_tema]} de {total} comparten {segundo_tema}, "
            f"{conteos[tercer_tema]} de {total} comparten {tercer_tema}."
        )
        self.etiqueta_resumen.configure(text=texto)

    def _actualizar_tabla(self, miembros):
        for hijo in self.frame_tabla.winfo_children():
            hijo.destroy()

        encabezado = ctk.CTkFrame(self.frame_tabla, fg_color="#f3f4f6")
        encabezado.pack(fill="x")
        self._agregar_celda(encabezado, "PERSONA", ancho=10, negrita=True)
        for tema in TEMAS:
            self._agregar_celda(encabezado, tema[:9].upper(), ancho=9, negrita=True)

        for persona in miembros:
            maximo = max(persona.puntajes.values())

            fila = ctk.CTkFrame(self.frame_tabla, fg_color="transparent")
            fila.pack(fill="x")

            self._agregar_celda(fila, persona.id, ancho=10, negrita=True)
            for tema in TEMAS:
                puntaje = persona.puntajes[tema]
                es_gusto_principal = puntaje == maximo
                color_fondo, color_texto = _color_para_puntaje(puntaje, es_gusto_principal)
                self._agregar_celda(
                    fila, puntaje, ancho=9,
                    negrita=es_gusto_principal or puntaje >= PUNTAJE_GUSTO_CERCANO,
                    color_fondo=color_fondo, color_texto=color_texto,
                )

    def _agregar_celda(self, contenedor, texto, ancho, negrita=False, color_fondo=None, color_texto=None):
        etiqueta = ctk.CTkLabel(
            contenedor, text=str(texto), width=ancho * 8,
            font=ctk.CTkFont(weight="bold" if negrita else "normal", size=11),
            fg_color=color_fondo if color_fondo else "transparent",
            text_color=color_texto if color_texto else COLOR_TEXTO,
        )
        etiqueta.pack(side="left", padx=1, pady=1)
        return etiqueta
