import tempfile
import unittest
from pathlib import Path
from core.engine import NexusEngine

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = NexusEngine(str(Path(self.tmp.name) / "test.db"))
    def tearDown(self): self.tmp.cleanup()
    def test_research_roundtrip(self):
        self.db.add_research("Bluetooth", "Protocolo inalámbrico", "manual oficial")
        self.assertEqual(self.db.search_research("Bluetooth")[0][0], "Bluetooth")
    def test_device_requires_permission_scope(self):
        with self.assertRaises(ValueError): self.db.add_device("Teléfono", "Android")
        self.db.add_device("Teléfono", "Android", "Wi-Fi", "Prueba local autorizada")
        self.assertEqual(self.db.stats()["devices"], 1)
    def test_module_is_metadata_only(self):
        self.db.register_module("Conector demo", "Android", "solo lectura", False)
        self.assertEqual(self.db.list_modules()[0][3], 0)
    def test_research_questions(self):
        self.assertTrue(self.db.suggest_research_questions())
        self.db.add_research("Sensores", "Acelerómetro y giroscopio")
        self.assertIn("Sensores", self.db.suggest_research_questions()[0])

if __name__ == "__main__": unittest.main()
