# Mini servidor web: atende o navegador usando o protocolo HTTP
import socket

HOST = "127.0.0.1"  # somente o proprio computador consegue acessar
PORTA = 8080


def pagina(titulo, texto):
    return (
        '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">'
        f"<title>{titulo}</title></head>"
        f"<body><h1>{titulo}</h1><p>{texto}</p></body></html>"
    )


def escolher_resposta(caminho):
    if caminho == "/":
        return "200 OK", pagina(
            "Meu mini servidor",
            'Esta pagina foi enviada por um programa em Python. <a href="/sobre">Sobre</a>',
        )
    if caminho == "/sobre":
        return "200 OK", pagina(
            "Sobre", 'Projeto de estudo de redes e HTTP. <a href="/">Voltar</a>'
        )
    return "404 Not Found", pagina(
        "Erro 404", 'Pagina nao encontrada. <a href="/">Voltar</a>'
    )


def atender(cliente):
    cliente.settimeout(3)  # nao fica esperando para sempre

    # Le o pedido ate a linha em branco que encerra o cabecalho
    pedido = b""
    while b"\r\n\r\n" not in pedido and len(pedido) < 8192:
        parte = cliente.recv(1024)
        if not parte:
            break
        pedido += parte

    if not pedido:
        return

    # Primeira linha do pedido, ex: GET /sobre HTTP/1.1
    linha = pedido.decode("utf-8", errors="replace").split("\r\n")[0]
    print("Pedido:", linha)

    partes = linha.split(" ")
    caminho = partes[1] if len(partes) > 1 else "/"
    status, corpo = escolher_resposta(caminho)

    # Resposta HTTP: status, cabecalhos, linha em branco e corpo
    conteudo = corpo.encode("utf-8")
    cabecalho = (
        f"HTTP/1.1 {status}\r\n"
        "Content-Type: text/html; charset=UTF-8\r\n"
        f"Content-Length: {len(conteudo)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )
    cliente.sendall(cabecalho.encode("ascii") + conteudo)


def main():
    # AF_INET = IPv4, SOCK_STREAM = TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.bind((HOST, PORTA))
        servidor.listen()
        servidor.settimeout(1)  # permite parar com Ctrl+C no Windows
        print(f"Servidor ligado em http://localhost:{PORTA}")
        print("Para parar, aperte Ctrl+C ou o botao Stop.")

        try:
            while True:
                try:
                    cliente, _ = servidor.accept()
                except socket.timeout:
                    continue
                with cliente:
                    try:
                        atender(cliente)
                    except OSError as erro:
                        print("Falha ao atender:", erro)
        except KeyboardInterrupt:
            print("\nServidor desligado.")


if __name__ == "__main__":
    main()
