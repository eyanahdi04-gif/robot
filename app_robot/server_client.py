import urllib.request
import json

class ServerClient:
    def __init__(self, base_url="http://127.0.0.1:5000"):
        self.base_url = base_url

    def _send_request(self, endpoint, method="GET", data=None):
        url = f"{self.base_url}{endpoint}"
        req = urllib.request.Request(url, method=method)
        req.add_header("Content-Type", "application/json")
        
        payload = None
        if data is not None:
            payload = json.dumps(data).encode("utf-8")
            
        try:
            with urllib.request.urlopen(req, data=payload) as response:
                return json.loads(response.read().decode("utf-8"))
        except Exception as e:
            print(f"Erreur [{method} {endpoint}]: {e}")
            return None

    def get_version(self):
        return self._send_request("/", method="GET")

    def hello(self):
        return self._send_request("/hello", method="POST")

    def start(self, rid):
        return self._send_request("/start", method="POST", data={"rid": rid})

    def step(self, rid, col, arm, exp):
        return self._send_request("/step", method="POST", data={"rid": rid, "col": col, "arm": arm, "exp": exp})

    def get_score(self, rid):
        return self._send_request(f"/score?rid={rid}", method="GET")

    def bye(self, rid):
        return self._send_request("/bye", method="POST", data={"rid": rid})