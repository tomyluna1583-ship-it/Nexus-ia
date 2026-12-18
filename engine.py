import sqlite3
from pathlib import Path
from datetime import datetime, timezone

class NexusEngine:
    """Local research notebook and transparent, consent-based module registry."""
    def __init__(self, db_path="database/nexus.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as con:
            con.execute("""CREATE TABLE IF NOT EXISTS research (
                id INTEGER PRIMARY KEY AUTOINCREMENT, topic TEXT NOT NULL,
                notes TEXT NOT NULL, source TEXT DEFAULT '', created_at TEXT NOT NULL)""")
            con.execute("""CREATE TABLE IF NOT EXISTS devices (
                id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
                kind TEXT NOT NULL, capabilities TEXT DEFAULT '',
                permission_note TEXT DEFAULT '', created_at TEXT NOT NULL)""")
            con.execute("""CREATE TABLE IF NOT EXISTS modules (
                id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
                platform TEXT NOT NULL, permissions TEXT NOT NULL,
                approved INTEGER NOT NULL CHECK(approved IN (0,1)),
                created_at TEXT NOT NULL)""")

    def _connect(self):
        return sqlite3.connect(self.db_path)

    @staticmethod
    def _now():
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def add_research(self, topic, notes, source=""):
        if not topic.strip() or not notes.strip():
            raise ValueError("El tema y las notas son obligatorios.")
        with self._connect() as con:
            con.execute("INSERT INTO research(topic,notes,source,created_at) VALUES(?,?,?,?)",
                        (topic.strip(), notes.strip(), source.strip(), self._now()))

    def search_research(self, query=""):
        with self._connect() as con:
            return con.execute("""SELECT topic,notes,source,created_at FROM research
                WHERE topic LIKE ? OR notes LIKE ? ORDER BY id DESC LIMIT 100""",
                (f"%{query}%", f"%{query}%")).fetchall()

    def add_device(self, name, kind, capabilities="", permission_note=""):
        if not name.strip() or not kind.strip():
            raise ValueError("El nombre y tipo son obligatorios.")
        if not permission_note.strip():
            raise ValueError("Describe el permiso o alcance autorizado.")
        with self._connect() as con:
            con.execute("""INSERT INTO devices(name,kind,capabilities,permission_note,created_at)
                VALUES(?,?,?,?,?)""",
                (name.strip(), kind.strip(), capabilities.strip(), permission_note.strip(), self._now()))

    def list_devices(self):
        with self._connect() as con:
            return con.execute("""SELECT name,kind,capabilities,permission_note,created_at
                FROM devices ORDER BY id DESC""").fetchall()

    def register_module(self, name, platform, permissions, approved=False):
        """Record module metadata. This does not install or execute the module."""
        if not name.strip() or not platform.strip() or not permissions.strip():
            raise ValueError("Nombre, plataforma y permisos son obligatorios.")
        with self._connect() as con:
            con.execute("INSERT INTO modules(name,platform,permissions,approved,created_at) VALUES(?,?,?,?,?)",
                        (name.strip(), platform.strip(), permissions.strip(), int(bool(approved)), self._now()))

    def list_modules(self):
        with self._connect() as con:
            return con.execute("SELECT name,platform,permissions,approved,created_at FROM modules ORDER BY id DESC").fetchall()

    def suggest_research_questions(self, limit=8):
        """Generate transparent next-step prompts from topics already in the notebook."""
        rows = self.search_research("")
        topics = list(dict.fromkeys(row[0] for row in rows))
        if not topics:
            return [
                "¿Qué sistemas operativos y versiones ofrece el fabricante?",
                "¿Qué APIs oficiales documenta el fabricante?",
                "¿Qué sensores y protocolos declara el dispositivo?",
                "¿Qué permisos necesita cada función y por qué?",
                "¿Qué límites de compatibilidad y seguridad existen?",
            ][:limit]
        questions = []
        for topic in topics:
            questions.extend([
                f"¿Qué documentación oficial respalda la investigación sobre {topic}?",
                f"¿Qué requisitos, límites y permisos tiene {topic}?",
                f"¿Con qué tecnologías compatibles se puede comparar {topic}?",
            ])
        questions.extend([
            "¿Qué afirmaciones aún no tienen una fuente verificable?",
            "¿Qué pruebas seguras y autorizadas permitirían validar lo aprendido?",
        ])
        return questions[:limit]

    def stats(self):
        with self._connect() as con:
            return {
                "research": con.execute("SELECT COUNT(*) FROM research").fetchone()[0],
                "devices": con.execute("SELECT COUNT(*) FROM devices").fetchone()[0],
                "modules": con.execute("SELECT COUNT(*) FROM modules").fetchone()[0],
            }
