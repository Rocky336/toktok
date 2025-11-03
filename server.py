import http.server
import socketserver
import requests
import html

class Server(socketserver.TCPServer):

    # Avoid "address already used" error when frequently restarting the script 
    allow_reuse_address = True


class Handler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):
        response = requests.get("https://vm.tiktok.com"+(self.path),headers={
          "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
          "Accept-Encoding": "gzip, deflate, br, zstd",
          "Accept-Language": "en-US;q=0.8,en;q=0.7",
          "Connection": "keep-alive",
          "Cookie":"",
          "Host": "vm.tiktok.com",
          "Sec-Fetch-Dest": "document",
          "Sec-Fetch-Mode": "navigate",
          "Sec-Fetch-Site": "none",
          "Sec-Fetch-User": "?1",
          "Upgrade-Insecure-Requests": "1",
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
          "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
          "sec-ch-ua-mobile": "?0",
          "sec-ch-ua-platform": "\"Windows\""
    }
)
        error = response.text;
        
        url = html.unescape(error[error.find("&#64;"):error.find("&#63;"):1])

        htmlval ="<html><head><script>window.location.href='https://www.tiktok.com/"+url+"'</script></head></html>"

        self.send_response(200, "OK")
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(htmlval.encode("utf-8"))


with Server(("", 8888), Handler) as httpd:
    httpd.handle_request()


