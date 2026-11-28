
# This Server listent for incoming connections and prints the request received from the client.
# it justs connects 
# import socket

# HOST = "127.0.0.1"
# PORT = 8000
# server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# server.bind((HOST, PORT))

# server.listen()

# print(f"Server is listening on http://{HOST}:{PORT}")

# client_socket, client_address = server.accept()

# print("Client Connected:", client_address)

# client_socket.close()

# server.close()

import socket

HOST = "127.0.0.1"
PORT = 8000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen()

print(f"Server is listening on http://{HOST}:{PORT}")

# This line of code just received the request but does not send any response back to the client.
# while True:
#     print("\nWaiting for a client...")

#     client_socket, client_address = server.accept()

#     print("Client Connected:", client_address)

#     request = client_socket.recv(1024)

#     print("\n===== REQUEST RECEIVED =====")
#     print(request)
#     print("============================")

#     client_socket.close()

# This follow the DRY principle and uses a dictionary, this is outside of the while loop because we don't want to create a new dictionayr of every route
routes = {
    "/": "home.html",
    "/about": "about.html",
    "/contact": "contact.html"
}

def render(file_name, data):
    with open(file_name,"r",encoding="utf-8") as file:
        html = file.read()
    # Replace placeholders with actual data
    for key, value in data.items():
        placeholder = "{{ " + key + " }}"
        html = html.replace(placeholder, str(value))
    return html

while True:
    print("\nWaiting for a client...")

    client_socket, client_address = server.accept()

    print("Client Connected:", client_address)

    request = client_socket.recv(1024)

# Convert bytes to a Python string
    request_text = request.decode()
    #print(request_text)

# Split the request into lines
    lines = request_text.split("\r\n")

# The first line is the Request Line
    first_line = lines[0]

# Split the first line by spaces
    parts = first_line.split(" ")

# Extract individual pieces
    method = parts[0]
    path = parts[1]
    version = parts[2]

    print("\n===== REQUEST PARSED =====")
    print("Method :", method)
    print("Path   :", path)
    print("Version:", version)
    print("==========================")

    # this is if else routing which is not following the DRY principle. So we will use a dictionary to map the routes to their corresponding HTML files.
    # if path == "/home":
    #     with open("home.html", "r", encoding="utf-8") as file:
    #         html = file.read()
    # elif path == "/about":
    #     with open("about.html", "r", encoding = "utf-8") as file:
    #         html = file.read()
    # elif path == "/contact":
    #     with open("contact.html", "r", encoding = "utf-8") as file:
    #         html = file.read()
    # else:
    #     html = "<h1>404 Not Found</h1>"

    data = {
        "name": "Deepu",
        "age": 25,
        "city": "Pune"
    }

    file_name = routes.get(path)

    if file_name is not None:
        html = render(file_name,data)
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