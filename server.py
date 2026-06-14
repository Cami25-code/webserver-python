import socket

PORT = 8081

# Nos pages
pages = {
    '/': '<h1>Accueil<h1><p>Bienvenue sur mon serveur Python !</p>',
    '/about': '<h1>About</h1><p>Serveur Python construit from scratch par Ibrahim.</p>',
    '/projets': '<h1>Projets</h1><p>Web Server JS + Python + Database en cours...</p>'
}

def handle_request(connection):
    # On reçoit requete
    request = connection.recv(1024).decode('utf-8')
    print(f'Requete reçue :\n{request}')
    route = request.split(' ')[1]
    print(f'Route demandée : {route}')

    # On cherche la page
    if route in pages:
        body = pages[route]
        status = 'HTTP/1.1 200 OK'
    else:
        body = '<h1>404 - Page non trouvée</h1>'
        status = 'HTTP/1;1 404 Not Found'

    # On construit la réponse
    response = f'{status}\r\nContent-Type: text/html\r\nContent-Length: {len(body)}\r\n\r\n{body}'

    connection.sendall(response.encode('utf-8'))
    connection.close()

# On crée le serveur
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(('localhost', PORT))
server.listen(5)

print(f'Serveur Python démarré sur http://localhost:{PORT}')

# Boucle infinie - on attend les connexions
while True:
    connection, address = server.accept()
    handle_request(connection)