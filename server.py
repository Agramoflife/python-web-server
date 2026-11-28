import socket
# similar to manage.py in django
HOST = "127.0.0.1"
PORT = 8000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen()

print(f"Server is listening on http://{HOST}:{PORT}")


def render(file_name, data):
    with open(file_name,"r",encoding="utf-8") as file:
        html = file.read()
    # Replace placeholders with actual data
    for key, value in data.items():
        placeholder = "{{ " + key + " }}"
        html = html.replace(placeholder, str(value))
    return html


def home(request):
    data = {
        "name": "Deepu",
        "age": 25,
        "city": "Pune"      
    }
    html = render("home.html",data)
    return html

def about(request):
    html = render("about.html",{})
    return html

def contact(request):
    html = render("contact.html",{})
    return html

routes = {
    "/": home,
    "/about": about,
    "/contact": contact
}


while True:
    print("\nWaiting for a client...")

    client_socket, client_address = server.accept()

    print("Client Connected:", client_address)

    request_byte = client_socket.recv(1024)

# Convert bytes to a Python string
    request_text = request_byte.decode()
    #print(request_text)

# Split the request into lines
    lines = request_text.split("\r\n")

# The first line is the Request Line
    first_line = lines[0]

# Split the first line by spaces
    parts = first_line.split(" ")

# Extract individual pieces

    request = {
        "method": parts[0],
        "path": parts[1],
        "version": parts[2]
    }

    print("\n===== REQUEST PARSED =====")
    print("Method :", request["method"])
    print("Path   :", request["path"])
    print("Version:", request["version"])
    print("==========================")


    view = routes.get(request["path"])

    if view is not None:
        html = view(request)
        status = "HTTP/1.1 200 OK"

    else:
        html = "<h1>404 Not Found,<br> hehehe Loser!</h1>"
        status = "HTTP/1.1 404 Not Found"

    response = (
        f"{status}\r\n"
        "Content-Type: text/html\r\n"
        "\r\n"
        f"{html}"
    )

    client_socket.sendall(response.encode())
    client_socket.close()