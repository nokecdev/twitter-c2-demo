import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

# Controller Service

# This script runs on the controller/server side.
# A client agent periodically polls the controller on port 8080
# to determine whether a predefined trigger condition is met.
# The trigger is time-based and becomes active once the current
# system time passes a predefined datetime threshold.
# Once activated, the controller allows the client to send a payload
# (e.g. collected input data) back to the server for logging and inspection.
# This project is intended for educational and demonstration purposes only.
###

hostName = "localhost"
serverPort = 8080
# Predetermined time.
y = 2026
m = 1
d = 16
h = 16

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/trigger":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"1" if should_trigger() else b"0")  # trigger ON
            return

        # default: 404
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b"Not found")

    # This endpoint invoked when the remote script executed
    def do_POST(self):
        if self.path != "/report":
            self.send_response(404)
            self.end_headers()
            return

        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        data = json.loads(body.decode("utf-8"))
        
        # print(f"data {data}")
        # print(f"body: {body}")
        # append data to the log
        with open("received.log", "a", encoding="utf-8") as f:
            f.write(f'Timestamp: {datetime.datetime.now()} | Received Data: {data.get("content", "")["value"]} \n')

        self.send_response(200)
        self.end_headers()

def should_trigger():
    now = datetime.datetime.now()
    trigger_time = datetime.datetime(year=y,month=m,day=d,hour=h)
    return now >= trigger_time
    
if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")