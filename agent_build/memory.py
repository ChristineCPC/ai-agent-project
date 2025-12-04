import json
import os

#TODO: fix this later; sessions don't acctually save
class Memory:
    def __init__(self, path="../memory/sessions.json"):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)

        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump([], f)
        
    def session(self, session_data):
        with open(self.path, "r") as f:
            sessions = json.load(f)

        sessions.append(session_data)
        with open(self.path, "w") as f:
            json.dump(sessions, f, indent=4)