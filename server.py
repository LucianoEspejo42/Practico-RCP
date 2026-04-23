import socket


def es_primo(n):
    if n < 2: return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0: return False
    return True


def CalcularSigPrimo(numero):
    proximo = numero + 1
    while not es_primo(proximo):
        proximo += 1
    return proximo


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(('0.0.0.0', 8000))
server_socket.listen(5)
print("Servidor de Primos escuchando en el puerto 8000...")

try:
    while True:  # Bucle infinito para atender a tu amigo varias veces
        print("\nEsperando una nueva conexión...")
        connection, client_address = server_socket.accept()

        try:
            print(f"Conectado con: {client_address}")

            data = connection.recv(1024)
            if data:
                num_recibido = int(data.decode('utf-8'))
                print(f"Tu amigo envió el número: {num_recibido}")

                resultado = CalcularSigPrimo(num_recibido)

                # Enviamos la respuesta de vuelta
                connection.send(str(resultado).encode('utf-8'))
                print(f"Resultado enviado: {resultado}")

        except Exception as e:
            print(f"Error durante la comunicación: {e}")
        finally:
            connection.close()
except KeyboardInterrupt:
    print("\nApagando servidor...")
finally:
    server_socket.close()
