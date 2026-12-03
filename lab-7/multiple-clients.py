import socket
import select

HOST = "localhost"
PORT = 12345

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

sockets = [server_socket]

print(f"Server listening on {HOST}:{PORT}")

while True:
    ready, _, _ = select.select(
        sockets,
        [],
        []
    )

    ready_socket = ready[0]

    if ready_socket == server_socket:
        client_socket, addr = server_socket.accept()
        sockets.append(client_socket)
        print(f"Connection from {addr} established.")

        ip, port = addr
        message = f"[{ip}:{port}] (connected)"
        for s in sockets:
            if s != server_socket and s != client_socket:
                s.sendall(message.encode())

    else:
        data = ready_socket.recv(2048)
        if not data:
            ip, port = ready_socket.getpeername()
            message = f"[{ip}:{port}] (disconnected)"
            for s in sockets:
                if s != server_socket and s != ready_socket:
                    s.sendall(message.encode())
            print(f"Connection from {ready_socket.getpeername()} closed.")
            sockets.remove(ready_socket)
            ready_socket.close()
        else:
            ip, port = ready_socket.getpeername()

            message = f"[{ip}:{port}] {data.decode('UTF-8')}"
            for s in sockets:
                if s != server_socket:
                    s.sendall(message.encode())