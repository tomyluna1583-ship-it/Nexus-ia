from kivy.app import App
from kivy.lang import Builder
from kivy.factory import Factory
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty
from pathlib import Path
from core.engine import NexusEngine

KV = """
ScreenManager:
    Home:
    Research:
    Devices:

<Home>:
    name: "home"
    BoxLayout:
        orientation: "vertical"
        padding: "18dp"
        spacing: "12dp"
        Label:
            text: "NEXUS AI 2.2"
            font_size: "28sp"
            size_hint_y: None
            height: "55dp"
        Label:
            text: "Laboratorio de investigación tecnológica"
        Button:
            text: "Investigaciones"
            on_release: app.root.current = "research"
        Button:
            text: "Dispositivos registrados"
            on_release: app.root.current = "devices"
        Button:
            text: "Preguntas de investigación"
            on_release: app.show_questions()
        Label:
            text: app.status_text
        Label:
            id: suggestions
            text: ""

<Research>:
    name: "research"
    BoxLayout:
        orientation: "vertical"
        padding: "14dp"
        spacing: "8dp"
        TextInput:
            id: topic
            hint_text: "Tema de investigación"
            size_hint_y: None
            height: "46dp"
            multiline: False
        TextInput:
            id: notes
            hint_text: "Notas / conocimiento documentado"
        TextInput:
            id: source
            hint_text: "Fuente (opcional)"
            size_hint_y: None
            height: "46dp"
            multiline: False
        Button:
            text: "Guardar investigación"
            size_hint_y: None
            height: "48dp"
            on_release: app.save_note(topic.text, notes.text, source.text)
        Label:
            id: result
            text: ""
        Button:
            text: "Volver"
            size_hint_y: None
            height: "44dp"
            on_release: app.root.current = "home"

<Devices>:
    name: "devices"
    BoxLayout:
        orientation: "vertical"
        padding: "14dp"
        spacing: "8dp"
        TextInput:
            id: device_name
            hint_text: "Nombre/modelo"
            size_hint_y: None
            height: "46dp"
            multiline: False
        TextInput:
            id: device_type
            hint_text: "Tipo (móvil, PC, sensor...)"
            size_hint_y: None
            height: "46dp"
            multiline: False
        TextInput:
            id: capabilities
            hint_text: "Funciones documentadas"
        TextInput:
            id: permission
            hint_text: "Alcance autorizado"
            size_hint_y: None
            height: "60dp"
        Button:
            text: "Registrar dispositivo"
            size_hint_y: None
            height: "48dp"
            on_release: app.save_device(device_name.text, device_type.text, capabilities.text, permission.text)
        Label:
            id: result
            text: ""
        Button:
            text: "Volver"
            size_hint_y: None
            height: "44dp"
            on_release: app.root.current = "home"
"""

class Home(Screen): pass
class Research(Screen): pass
class Devices(Screen): pass

class NexusApp(App):
    status_text = StringProperty("")
    def build(self):
        self.nexus = NexusEngine(str(Path(self.user_data_dir) / "nexus.db"))
        Factory.register("Home", cls=Home)
        Factory.register("Research", cls=Research)
        Factory.register("Devices", cls=Devices)
        root = Builder.load_string(KV)
        self.refresh_status()
        return root

    def refresh_status(self):
        s = self.nexus.stats()
        self.status_text = f"Notas: {s['research']} | Dispositivos: {s['devices']} | Módulos: {s['modules']}"

    def show_questions(self):
        screen = self.root.get_screen("home")
        screen.ids.suggestions.text = "\n".join("• " + q for q in self.nexus.suggest_research_questions())

    def save_note(self, topic, notes, source):
        screen = self.root.get_screen("research")
        try:
            self.nexus.add_research(topic, notes, source)
            screen.ids.result.text = "Investigación guardada."
            screen.ids.topic.text = ""; screen.ids.notes.text = ""; screen.ids.source.text = ""
            self.refresh_status()
        except Exception as e: screen.ids.result.text = str(e)

    def save_device(self, name, kind, caps, permission):
        screen = self.root.get_screen("devices")
        try:
            self.nexus.add_device(name, kind, caps, permission)
            screen.ids.result.text = "Dispositivo registrado."
            screen.ids.device_name.text = ""; screen.ids.device_type.text = ""
            screen.ids.capabilities.text = ""; screen.ids.permission.text = ""
            self.refresh_status()
        except Exception as e: screen.ids.result.text = str(e)

if __name__ == "__main__": NexusApp().run()
