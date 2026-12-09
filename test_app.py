import os
import tempfile
import unittest
from app import app, init_db, get_db


class TienditaTestCase(unittest.TestCase):
    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        app.config["DATABASE"] = self.db_path
        app.config["TESTING"] = True
        init_db()
        self.client = app.test_client()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def login(self):
        return self.client.post("/login", data={"username": "donalupe", "password": "lupe2026"}, follow_redirects=True)

    def test_1_proteccion_rutas_y_login(self):
        resp_sin_login = self.client.get("/", follow_redirects=True)
        self.assertIn(b"inicia sesi", resp_sin_login.data)
        resp_con_login = self.login()
        self.assertIn(b"Resumen del D", resp_con_login.data)

    def test_2_crud_productos(self):
        self.login()
        self.client.post("/productos", data={"nombre": "Atún Agua", "precio": "21.50", "stock": "12", "stock_minimo": "3"})
        conn = get_db()
        prod = conn.execute("SELECT * FROM productos WHERE nombre = 'Atún Agua'").fetchone()
        self.assertIsNotNone(prod)
        self.client.post(f"/productos/editar/{prod['id']}", data={"nombre": "Atún Agua", "precio": "23.00", "stock": "10", "stock_minimo": "3"})
        prod_edit = conn.execute("SELECT * FROM productos WHERE id = ?", (prod["id"],)).fetchone()
        self.assertEqual(prod_edit["precio"], 23.0)
        conn.close()

    def test_3_venta_descuenta_inventario(self):
        self.login()
        conn = get_db()
        prod = conn.execute("SELECT id, stock FROM productos WHERE nombre = 'Leche Entera 1L'").fetchone()
        self.client.post("/ventas", data={"producto_id[]": [str(prod["id"])], "cantidad[]": ["4"]})
        prod_despues = conn.execute("SELECT stock FROM productos WHERE id = ?", (prod["id"],)).fetchone()
        self.assertEqual(prod_despues["stock"], prod["stock"] - 4)
        conn.close()

    def test_4_rechaza_venta_sin_stock_suficiente(self):
        self.login()
        conn = get_db()
        prod = conn.execute("SELECT id, stock FROM productos WHERE nombre = 'Aceite Vegetal 1L'").fetchone()
        resp = self.client.post("/ventas", data={"producto_id[]": [str(prod["id"])], "cantidad[]": ["999"]}, follow_redirects=True)
        self.assertIn(b"Stock insuficiente", resp.data)
        conn.close()

    def test_5_fiado_y_abonos(self):
        self.login()
        self.client.post("/fiado", data={"nombre": "Don Carlos", "telefono": "7221234567"})
        conn = get_db()
        cid = conn.execute("SELECT id FROM clientes_fiado WHERE nombre = 'Don Carlos'").fetchone()["id"]
        self.client.post(f"/fiado/movimiento/{cid}", data={"tipo": "cargo", "monto": "150", "descripcion": "Mandado"})
        self.client.post(f"/fiado/movimiento/{cid}", data={"tipo": "abono", "monto": "60", "descripcion": "Abono parcial"})
        resp = self.client.get("/fiado")
        self.assertIn(b"Debe: $90.00", resp.data)
        conn.close()

    def test_6_resumen_y_exportacion_csv(self):
        self.login()
        self.client.post("/ventas", data={"producto_id[]": ["1"], "cantidad[]": ["2"]})
        csv_resp = self.client.get("/exportar-csv")
        self.assertEqual(csv_resp.status_code, 200)
        self.assertIn(b"Leche Entera 1L,2,56.00", csv_resp.data)


if __name__ == "__main__":
    unittest.main()
