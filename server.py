from http.server import HTTPServer, SimpleHTTPRequestHandler

# Simple student-style web server
server_address = ("", 8000)
httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)

print("Restaurant website is running...")
print("Open http://localhost:8000 in your browser")

httpd.serve_forever()
