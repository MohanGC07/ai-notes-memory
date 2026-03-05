import json
import os

class NotesManager:

    def __init__(self, path="data/notes.json"):
        self.path = path

        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump([], f)

    def load_notes(self):
        try:
           with open(self.path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
                return []

    def save_note(self, note):
        notes = self.load_notes()
        notes.append(note)

        with open(self.path, "w") as f:
            json.dump(notes, f, indent=4)