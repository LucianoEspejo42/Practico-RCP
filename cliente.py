import socket

DIRECCION_IP_SERVIDOR = '10.0.5.4'
PUERTO = 8000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect((DIRECCION_IP_SERVIDOR, PUERTO))

    numero = input("Introduce un número para el servidor: ")
    client_socket.send(numero.encode('utf-8'))

    respuesta = client_socket.recv(1024)
    print(f"El siguiente primo es: {respuesta.decode('utf-8')}")

except Exception as e:
    print(f"No se pudo conectar al servidor: {e}")
finally:
    client_socket.close()
