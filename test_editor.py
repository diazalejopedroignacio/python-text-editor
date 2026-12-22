"""Pruebas del editor sin abrir ventanas ni modificar documentos personales."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from main import EditorTexto, estadisticas, posicion_cursor


class TestBarra(unittest.TestCase):
    def test_vacio(self):
        self.assertEqual(estadisticas(""), (0, 0))

    def test_lineas(self):
        self.assertEqual(estadisticas("Hola mundo\nPython"), (3, 17))

    def test_espacios(self):
        self.assertEqual(estadisticas(" ñ  á "), (2, 6))

    def test_inicio(self):
        self.assertEqual(posicion_cursor("1.0"), (1, 1))

    def test_columna(self):
        self.assertEqual(posicion_cursor("3.12"), (3, 13))


class TestEditor(unittest.TestCase):
    def setUp(self):
        # Evitamos crear una ventana real al ejecutar las pruebas.
        self.editor = EditorTexto.__new__(EditorTexto)
        self.editor.ventana = Mock()
        self.editor.area_texto = Mock()
        self.editor.area_texto.edit_modified.return_value = True
        self.editor.area_texto.index.return_value = "1.0"
        self.editor.area_texto.get.return_value = "  ¡Hola!\n\n"
        self.editor.recuento = Mock()
        self.editor.posicion = Mock()
        self.editor.pendiente = None
        self.editor.ruta_archivo = None
        self.editor.modificado = True
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "notas.txt"
        self.dialogos = self.simular("main.filedialog")
        self.mensajes = self.simular("main.messagebox")
        self.mensajes.askyesnocancel.return_value = False

    def simular(self, nombre):
        sustitucion = patch(nombre)
        self.addCleanup(sustitucion.stop)
        return sustitucion.start()

    def test_guardar_nuevo(self):
        self.dialogos.asksaveasfilename.return_value = str(self.ruta)
        self.assertTrue(self.editor.guardar_archivo())
        self.assertEqual(self.ruta.read_text(encoding="utf-8"), "  ¡Hola!\n\n")
        self.assertEqual(self.editor.ruta_archivo, self.ruta)
        self.assertFalse(self.editor.modificado)

    def test_guardar_existente(self):
        self.editor.ruta_archivo = self.ruta
        self.assertTrue(self.editor.guardar_archivo())
        self.dialogos.asksaveasfilename.assert_not_called()

    def test_cancelar_guardar_como(self):
        self.editor.ruta_archivo = self.ruta
        self.dialogos.asksaveasfilename.return_value = ""
        self.assertFalse(self.editor.guardar_como())
        self.assertEqual(self.editor.ruta_archivo, self.ruta)
        self.assertTrue(self.editor.modificado)

    def test_error_escritura(self):
        self.assertFalse(self.editor.escribir_archivo(self.ruta.parent))
        self.assertTrue(self.editor.modificado)
        self.assertIsNone(self.editor.ruta_archivo)
        self.mensajes.showerror.assert_called_once()

    def test_abrir(self):
        self.ruta.write_text("España", encoding="utf-8")
        self.dialogos.askopenfilename.return_value = str(self.ruta)
        self.editor.abrir_archivo()
        self.editor.area_texto.insert.assert_called_once_with("1.0", "España")
        self.editor.area_texto.edit_reset.assert_called_once()
        self.assertEqual(self.editor.ruta_archivo, self.ruta)

    def test_cancelar_apertura(self):
        self.dialogos.askopenfilename.return_value = ""
        self.editor.abrir_archivo()
        self.editor.area_texto.delete.assert_not_called()
        self.mensajes.askyesnocancel.assert_not_called()

    def test_archivo_inexistente(self):
        self.dialogos.askopenfilename.return_value = str(self.ruta)
        self.editor.abrir_archivo()
        self.editor.area_texto.delete.assert_not_called()
        self.mensajes.showerror.assert_called_once()

    def test_codificacion_invalida(self):
        self.ruta.write_bytes(b"\xff")
        self.dialogos.askopenfilename.return_value = str(self.ruta)
        self.editor.abrir_archivo()
        self.editor.area_texto.delete.assert_not_called()
        self.mensajes.showerror.assert_called_once()

    def test_nuevo_cancelado(self):
        self.mensajes.askyesnocancel.return_value = None
        self.editor.nuevo_archivo()
        self.editor.area_texto.delete.assert_not_called()

    def test_nuevo_descartando_cambios(self):
        self.editor.ruta_archivo = self.ruta
        self.editor.nuevo_archivo()
        self.assertIsNone(self.editor.ruta_archivo)
        self.assertFalse(self.editor.modificado)
        self.editor.area_texto.delete.assert_called_once()

    def test_cancelar_guardado_al_salir(self):
        self.mensajes.askyesnocancel.return_value = True
        self.dialogos.asksaveasfilename.return_value = ""
        self.editor.salir()
        self.editor.ventana.destroy.assert_not_called()

    def test_salir_sin_cambios(self):
        self.editor.area_texto.edit_modified.return_value = False
        self.editor.salir()
        self.mensajes.askyesnocancel.assert_not_called()
        self.editor.ventana.destroy.assert_called_once()

    def test_titulo_modificado(self):
        self.editor.ruta_archivo = self.ruta
        self.editor.actualizar_titulo()
        self.editor.ventana.title.assert_called_once_with("*notas.txt - Text Editor")

    def test_atajo(self):
        accion = Mock()
        self.assertEqual(self.editor.ejecutar_atajo(accion), "break")
        accion.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
