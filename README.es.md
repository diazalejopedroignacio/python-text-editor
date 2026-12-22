# 📝 Python Text Editor

[English](README.md) | **Español**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-blue)
![Pruebas](https://img.shields.io/badge/Pruebas-19%20superadas-brightgreen)
![Versión](https://img.shields.io/badge/Versi%C3%B3n-1.0-blue)

Editor de escritorio para archivos de texto plano en UTF-8, desarrollado con Python y Tkinter. Detecta los cambios sin guardar, cuenta palabras y caracteres mientras escribes y pide confirmación antes de sustituir o cerrar un documento modificado.

## Capturas de pantalla

### Edición de un documento

![Documento abierto con el recuento de palabras y caracteres y la posición del cursor](screenshots/editor.png)

### Menú Archivo

![Opciones del menú Archivo con sus atajos de teclado](screenshots/file_menu.png)

### Menú Editar

![Texto seleccionado y opciones de edición](screenshots/edit_menu.png)

### Cambios sin guardar

![Diálogo de confirmación para guardar, descartar los cambios o cancelar](screenshots/unsaved_changes.png)

## Funcionalidades

- Crea, abre y guarda documentos de texto plano. Utiliza **Guardar como** para elegir otro archivo.
- Deshaz y rehace cambios, corta, copia, pega y selecciona todo el texto.
- Consulta el nombre del archivo en el título. Un asterisco indica cambios pendientes.
- Consulta las palabras, los caracteres, la línea y la columna en la barra de estado.
- Conserva el texto en el editor si falla la apertura de un archivo o cancelas el guardado.

## Tecnologías

| Tecnología | Finalidad |
| --- | --- |
| Python 3.10+ | Lógica de la aplicación y anotaciones de tipos |
| Tkinter · `ScrolledText` | Menús, eventos de teclado y área de edición con desplazamiento |
| `pathlib` | Rutas y lectura y escritura de texto en UTF-8 |
| `unittest` · `unittest.mock` | Pruebas automatizadas y simulación de diálogos |
| `tempfile` | Archivos temporales para las pruebas |
| Git | Control de versiones |

## Instalación

Descarga o clona el repositorio y abre una terminal en la carpeta raíz. Necesitas Python 3.10 o posterior con Tkinter. Todos los módulos pertenecen a la biblioteca estándar, así que no hace falta instalar paquetes con pip.

### Linux y macOS

En Ubuntu, si te falta Tkinter o el soporte para entornos virtuales, instala primero estos paquetes.

```bash
sudo apt install python3-tk python3-venv
```

Crea y activa un entorno virtual.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Uso

```bash
python main.py
```

La interfaz está en español. Escribe en el documento vacío o elige **Archivo → Abrir** para abrir un archivo. La primera vez que guardes un documento nuevo, el editor te pedirá un nombre y una ubicación.

### Atajos de teclado

Estos atajos funcionan cuando el área de escritura tiene el foco.

| Acción | Atajo |
| --- | --- |
| Nuevo documento | Ctrl + N |
| Abrir | Ctrl + O |
| Guardar | Ctrl + S |
| Guardar como | Ctrl + Shift + S |
| Salir | Ctrl + Q |
| Deshacer / Rehacer | Ctrl + Z / Ctrl + Y |
| Cortar / Copiar / Pegar | Ctrl + X / Ctrl + C / Ctrl + V |
| Seleccionar todo | Ctrl + A |

### Protección de cambios pendientes

Antes de crear un documento, abrir otro archivo o cerrar la ventana, el editor comprueba si hay cambios pendientes.

- **Sí** guarda el documento antes de continuar. Si cancelas el guardado o falla la escritura, el documento permanece abierto.
- **No** permite continuar sin guardar.
- **Cancelar** devuelve el control al documento actual.

### Barra de estado

Las palabras se separan por espacios en blanco, tabulaciones o saltos de línea. El recuento de caracteres incluye los espacios y los saltos de línea. Las líneas y columnas empiezan en 1. El ajuste visual de una línea larga al ancho de la ventana no aumenta el número de línea.

## Pruebas automatizadas

```bash
python -m unittest discover -v
```

| Área | Pruebas |
| --- | ---: |
| Recuento de palabras y caracteres y posición del cursor | 5 |
| Guardado, cancelación y errores de escritura | 4 |
| Apertura, cancelación y errores de lectura | 4 |
| Creación de documentos y cierre del editor | 4 |
| Título de la ventana y gestión de atajos | 2 |
| **Total** | **19** |

Las pruebas utilizan archivos temporales y simulan los controles y diálogos de Tkinter. Se ejecutan sin abrir ventanas. La distribución visual y las pulsaciones de teclado se comprueban manualmente en el escritorio.

### Resultado de las pruebas

```text
Ran 19 tests

OK
```

## Estructura del proyecto

| Ruta | Descripción |
| --- | --- |
| `main.py` | Punto de entrada, clase del editor y funciones de texto |
| `test_editor.py` | Pruebas automatizadas |
| `screenshots/` | Cuatro capturas utilizadas en ambas guías |
| `.gitignore` | Archivos excluidos del control de versiones |
| `README.md` | Documentación en inglés |
| `README.es.md` | Documentación en español |

## Privacidad

El editor funciona sin conexión y guarda los archivos en la ubicación que elijas. No envía documentos a servicios externos ni mantiene una lista de archivos recientes.

## Limitaciones

- El editor admite un documento de texto plano en UTF-8 a la vez.
- El editor carece de guardado automático y recuperación tras un cierre inesperado. Guarda con frecuencia para evitar perder cambios.
- El recuento de palabras y caracteres recorre todo el documento, lo que puede ralentizar la edición de archivos muy grandes.

## Objetivos de aprendizaje

- Organizar una aplicación de escritorio mediante una clase de Python y atributos de instancia.
- Reutilizar los mismos métodos en las opciones de menú y los atajos de teclado.
- Detectar cambios en el documento y gestionar cancelaciones y errores de archivo.
- Actualizar la barra de estado con eventos y llamadas programadas de Tkinter.
- Probar las operaciones con archivos de forma aislada mediante directorios temporales y objetos simulados.
