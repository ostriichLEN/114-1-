# app.py
from http.server import HTTPServer, BaseHTTPRequestHandler
import pyfiglet  

class ArtHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        
        # pyfiglet藝術字
        art_text = pyfiglet.figlet_format("NCYU CSIE")
        
        # HTML
        html_content = f"""
        <html>
        <body>
            <h1>114-1 軟體工程導論期末報告</h1>
            <p> pyfiglet 測試：</p>
            <pre>{art_text}</pre> 
        </body>
        </html>
        """
        self.wfile.write(html_content.encode('utf-8'))

# 監聽 8000 Port
httpd = HTTPServer(('0.0.0.0', 8000), ArtHandler)
print("Server running on port 8000...")
httpd.serve_forever()