import socket
from urllib.parse import parse_qs
# similar to manage.py in django
HOST = "127.0.0.1"
PORT = 8000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen()

print(f"Server is listening on http://{HOST}:{PORT}")

# similar to templates in django
def render(file_name, data):
    with open(file_name,"r",encoding="utf-8") as file:
        html = file.read()
    # Replace placeholders with actual data
    for key, value in data.items():
        placeholder = "{{ " + key + " }}"
        html = html.replace(placeholder, str(value))
    return html

# similar to views in django
def home(request):
    data = {
        "name": "Deepu",
        "age": 25,
        "city": "Pune"      
    }
    html = render("home.html",data)
    return html, "HTTP/1.1 200 OK"

def about(request):
    html = render("about.html",{})
    return html, "HTTP/1.1 200 OK"

def contact(request):
    if request["method"] == "GET":
        html = render("contact.html",{})
        return html, "HTTP/1.1 200 OK"
    
    elif request["method"] == "POST":
        form_data = request["form"]

        print("SUbmitted data:", form_data)
        
        return None, "HTTP/1.1 303 See Other", "/thank-you"
    
    else:
        return "<h1>Method Not Allowed</h1>", "HTTP/1.1 405 Method Not Allowed"

def thank_you(request):
    html = """
    <h1>Form submitted Successfully!</h1>
    <p>Thank you for contacting us. We will get back to you soon.</p>"""

    return html, "HTTP/1.1 200 OK"

# similar to urls.py in django
routes = {
    "/": home,
    "/about": about,
    "/contact": contact,
    "/thank-you": thank_you
}

# Manage.py like functionality to handle incoming requests
while True:
    print("\nWaiting for a client...")

    client_socket, client_address = server.accept()

    print("Client Connected:", client_address)

    request_byte = client_socket.recv(1024)

# Check if any data was received
    if not request_byte:
        print("No data received. Closing connection.")
        client_socket.close()
        continue    

# Convert bytes to a Python string
    request_text = request_byte.decode()
    #print(request_text)

    parts = request_text.split("\r\n\r\n", 1)

    headers_section = parts[0]
    body = parts[1] if len(parts) > 1 else ""
    print("Headers Section:", headers_section)
    print("Body:", body)

# Separate request line and headers
    header_lines = headers_section.split("\r\n")

# Extract request line
    request_line = header_lines[0]

# Extract individual headers
    header_lines = header_lines[1:]

# Convert headers into a dictionary
    request_headers = {}

    for line in header_lines:
        key, value = line.split(": ", 1)
        request_headers[key] = value

# Extract data from the body 
    form_data = parse_qs(body)

    for key, value in form_data.items():
        if len(value) == 1:
            form_data[key] = value[0]        

# Extract method, path and HTTP version
    method, path, version = request_line.split(" ")

    request = {
        "method": method,
        "path": path,
        "version": version,
        "headers": request_headers,
        "body": body,
        "form": form_data
    }
 

    print("\n===== REQUEST PARSED =====")
    print("Method :", request["method"])
    print("Path   :", request["path"])
    print("Version:", request["version"])
    print("Headers:", request["headers"])
    print("Body:", request["body"])
    print("Form Data:", request["form"])
    print("==========================")


    view = routes.get(request["path"])

    if view is not None:
        response = view(request)

        if len(response) == 2:
            html,status = response
            redirect_url = None

        elif len(response) == 3:
            html, status, redirect_url = response
        

    else:
        html = "<h1>404 Not Found,<br> hehehe Loser!</h1>"
        status = "HTTP/1.1 404 Not Found"
        redirect_url = None 


    if html is None:
        html = "Redirecting..."

    body = html.encode("utf-8")

    response_headers = (
        f"{status}\r\n"
        "Content-Type: text/html; charset=utf-8\r\n"
    )

    if redirect_url:
        response_headers += f"Location: {redirect_url}\r\n"

    response_headers += (
        f"Content-Length: {len(body)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )

    client_socket.sendall(response_headers.encode("utf-8") + body)
    client_socket.close()