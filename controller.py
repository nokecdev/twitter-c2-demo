import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8080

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

def should_trigger():
    now = datetime.datetime.now()
    trigger_time = datetime.datetime(year=2026,month=1,day=16,hour=16,minute=0)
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