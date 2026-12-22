"""Editor de texto UTF-8 con Tkinter. Ejecutar con python main.py."""

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

TIPOS = [("Archivos de texto", "*.txt"), ("Todos los archivos", "*")]


def estadisticas(texto: str) -> tuple[int, int]:
    """Cuenta palabras y caracteres, incluidos los espacios y saltos de línea."""
    return len(texto.split()), len(texto)


def posicion_cursor(indice: str) -> tuple[int, int]:
    """Convierte un índice de Tkinter en línea y columna desde uno."""
    linea, columna = indice.split(".")
    return int(linea), int(columna) + 1


class EditorTexto:
    """Gestiona una ventana y un documento de texto."""

    def __init__(self) -> None:
        self.ventana = tk.Tk()
        self.ventana.geometry("900x600")
        self.ventana.minsize(600, 400)
        self.ruta_archivo: Path | None = None
        self.modificado = False
        self.pendiente: str | None = None
        self.crear_barra_estado()
        self.crear_area_texto()
        self.crear_menu()
        self.configurar_eventos()
        self.actualizar_titulo()
        self.actualizar_barra_estado()
        self.ventana.protocol("WM_DELETE_WINDOW", self.salir)

    def crear_area_texto(self) -> None:
        self.area_texto = ScrolledText(
            self.ventana,
            font=("DejaVu Sans Mono", 13),
            wrap="word",
            padx=15,
            pady=15,
            undo=True,
            relief="flat",
            bg="white",
            fg="#222936",
            insertbackground="#2459c4",
        )
        self.area_texto.pack(fill="both", expand=True)
        self.area_texto.focus_set()

    def crear_barra_estado(self) -> None:
        barra = tk.Frame(self.ventana, bg="#e8eef7")
        barra.pack(side="bottom", fill="x")
        self.recuento = tk.StringVar(self.ventana)
        self.posicion = tk.StringVar(self.ventana)
        estilo = dict(
            bg="#e8eef7", fg="#263752", padx=8, pady=6, font=("DejaVu Sans", 10)
        )
        tk.Label(barra, text="UTF-8", **estilo).pack(side="right")
        tk.Label(barra, textvariable=self.posicion, **estilo).pack(side="right")
        tk.Label(barra, textvariable=self.recuento, **estilo).pack(side="left")

    def crear_menu(self) -> None:
        """Define cada acción una vez para el menú y su atajo."""
        self.barra_menu = tk.Menu(self.ventana)
        self.ventana.config(menu=self.barra_menu)
        menus = {
            "Archivo": [
                ("Nuevo", "n", self.nuevo_archivo),
                ("Abrir…", "o", self.abrir_archivo),
                ("Guardar", "s", self.guardar_archivo),
                ("Guardar como…", "Shift-S", self.guardar_como),
                None,
                ("Salir", "q", self.salir),
            ],
            "Editar": [
                ("Deshacer", "z", self.deshacer),
                ("Rehacer", "y", self.rehacer),
                None,
                ("Cortar", "x", self.cortar),
                ("Copiar", "c", self.copiar),
                ("Pegar", "v", self.pegar),
                None,
                ("Seleccionar todo", "a", self.seleccionar_todo),
            ],
            "Ayuda": [("Acerca de", "", self.mostrar_acerca_de)],
        }
        for titulo, opciones in menus.items():
            menu = tk.Menu(self.barra_menu, tearoff=False)
            self.barra_menu.add_cascade(label=titulo, menu=menu)
            for opcion in opciones:
                if opcion is None:
                    menu.add_separator()
                    continue
                nombre, tecla, accion = opcion
                atajo = ""
                if tecla:
                    atajo = "Ctrl+" + tecla.replace("-", "+").upper()
                    self.area_texto.bind(
                        f"<Control-{tecla}>",
                        lambda evento, funcion=accion: self.ejecutar_atajo(funcion),
                    )
                menu.add_command(label=nombre, command=accion, accelerator=atajo)

    def ejecutar_atajo(self, funcion) -> str:
        """Evita que Tkinter ejecute dos veces la acción del teclado."""
        funcion()
        return "break"

    def configurar_eventos(self) -> None:
        self.area_texto.bind("<<Modified>>", self.detectar_modificacion)
        self.area_texto.bind("<KeyRelease>", self.programar_actualizacion)
        self.area_texto.bind("<ButtonRelease-1>", self.programar_actualizacion)
        self.area_texto.bind("<ButtonRelease-2>", self.programar_actualizacion)
        for evento in ("<<Paste>>", "<<Cut>>", "<<Undo>>", "<<Redo>>"):
            self.area_texto.bind(evento, self.programar_actualizacion, add="+")

    def programar_actualizacion(self, evento=None) -> None:
        """Agrupa pulsaciones seguidas para evitar recuentos innecesarios."""
        self.actualizar_posicion()
        if self.pendiente is not None:
            self.ventana.after_cancel(self.pendiente)
        self.pendiente = self.ventana.after(100, self.actualizar_barra_estado)

    def actualizar_posicion(self) -> None:
        linea, columna = posicion_cursor(self.area_texto.index("insert"))
        self.posicion.set(f"Línea: {linea}    Columna: {columna}")

    def contenido(self) -> str:
        """Excluye únicamente el salto de línea que añade Tkinter."""
        return self.area_texto.get("1.0", "end-1c")

    def actualizar_barra_estado(self) -> None:
        if self.pendiente is not None:
            self.ventana.after_cancel(self.pendiente)
            self.pendiente = None
        palabras, caracteres = estadisticas(self.contenido())
        self.recuento.set(f"Palabras: {palabras}    Caracteres: {caracteres}")
        self.actualizar_posicion()

    def detectar_modificacion(self, evento=None) -> None:
        self.modificado = bool(self.area_texto.edit_modified())
        self.actualizar_titulo()
        self.programar_actualizacion()

    def actualizar_titulo(self) -> None:
        nombre = self.ruta_archivo.name if self.ruta_archivo else "Sin título"
        marca = "*" if self.modificado else ""
        self.ventana.title(f"{marca}{nombre} - Text Editor")

    def marcar_guardado(self, ruta: Path | None) -> None:
        self.ruta_archivo = ruta
        self.area_texto.edit_modified(False)
        self.modificado = False
        self.actualizar_titulo()

    def confirmar_cambios(self) -> bool:
        """Permite continuar solo si se descarta o guarda el trabajo pendiente."""
        if not self.area_texto.edit_modified():
            return True
        respuesta = messagebox.askyesnocancel(
            "Cambios sin guardar",
            "¿Deseas guardar los cambios antes de continuar?",
            parent=self.ventana,
        )
        if respuesta is None:
            return False
        if respuesta:
            return self.guardar_archivo()
        return True

    def mostrar_documento(self, texto: str, ruta: Path | None) -> None:
        """Reemplaza el documento y elimina el historial del anterior."""
        self.area_texto.delete("1.0", tk.END)
        self.area_texto.insert("1.0", texto)
        self.area_texto.mark_set("insert", "1.0")
        self.area_texto.see("1.0")
        self.area_texto.edit_reset()
        self.marcar_guardado(ruta)
        self.actualizar_barra_estado()
        self.area_texto.focus_set()

    def nuevo_archivo(self) -> None:
        if self.confirmar_cambios():
            self.mostrar_documento("", None)

    def abrir_archivo(self) -> None:
        ruta = filedialog.askopenfilename(
            parent=self.ventana, title="Abrir archivo", filetypes=TIPOS
        )
        if not ruta or not self.confirmar_cambios():
            return
        archivo = Path(ruta)
        try:
            texto = archivo.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            messagebox.showerror(
                "Error de lectura", "El archivo no está en UTF-8.", parent=self.ventana
            )
            return
        except OSError as error:
            messagebox.showerror("Error de lectura", str(error), parent=self.ventana)
            return
        self.mostrar_documento(texto, archivo)

    def guardar_como(self) -> bool:
        ruta = filedialog.asksaveasfilename(
            parent=self.ventana,
            title="Guardar como",
            filetypes=TIPOS,
            defaultextension=".txt",
            confirmoverwrite=True,
        )
        if not ruta:
            return False
        return self.escribir_archivo(Path(ruta))

    def guardar_archivo(self) -> bool:
        if self.ruta_archivo is None:
            return self.guardar_como()
        return self.escribir_archivo(self.ruta_archivo)

    def escribir_archivo(self, ruta: Path) -> bool:
        """Actualiza la ruta del documento solo tras escribir correctamente."""
        try:
            ruta.write_text(self.contenido(), encoding="utf-8")
        except (OSError, UnicodeError) as error:
            messagebox.showerror("Error de escritura", str(error), parent=self.ventana)
            return False
        self.marcar_guardado(ruta)
        return True

    def deshacer(self) -> None:
        try:
            self.area_texto.edit_undo()
        except tk.TclError:
            return
        self.programar_actualizacion()

    def rehacer(self) -> None:
        try:
            self.area_texto.edit_redo()
        except tk.TclError:
            return
        self.programar_actualizacion()

    def cortar(self) -> None:
        self.area_texto.event_generate("<<Cut>>")

    def copiar(self) -> None:
        self.area_texto.event_generate("<<Copy>>")

    def pegar(self) -> None:
        self.area_texto.event_generate("<<Paste>>")

    def seleccionar_todo(self) -> None:
        self.area_texto.tag_add("sel", "1.0", "end-1c")
        self.area_texto.mark_set("insert", "1.0")
        self.area_texto.see("insert")
        self.area_texto.focus_set()
        self.actualizar_posicion()

    def mostrar_acerca_de(self) -> None:
        messagebox.showinfo(
            "Acerca de Text Editor",
            "Text Editor v1.0\n\nEditor de texto en Python y Tkinter.\n"
            "Pedro Ignacio Díaz-Alejo",
            parent=self.ventana,
        )

    def salir(self) -> None:
        if self.confirmar_cambios():
            if self.pendiente is not None:
                self.ventana.after_cancel(self.pendiente)
            self.ventana.destroy()

    def ejecutar(self) -> None:
        self.ventana.mainloop()


if __name__ == "__main__":
    editor = EditorTexto()
    editor.ejecutar()
