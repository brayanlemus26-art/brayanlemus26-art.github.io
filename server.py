"""
R17 ESCAPE - Servidor local simple en Python.
Uso:
    python server.py
Luego abre: http://localhost:8000
"""
import http.server
import socketserver

PORT = 8000

Handler = http.server.SimpleHTTPRequestHandler
Handler.extensions_map.update({
    ".mp4": "video/mp4",
    ".js":  "application/javascript",
})

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"R17 ESCAPE corriendo en http://localhost:{PORT}")
    print("Presiona Ctrl+C para detener.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
