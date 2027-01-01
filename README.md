# Mini Servidor Web

Servidor web simples em Python, feito com o módulo `socket`, para estudar o protocolo HTTP.

## Como executar

Com o Python 3 instalado, na pasta do projeto:

```
python servidor.py
```

Depois abra http://localhost:8080 no navegador.

## Rotas

| Endereço | Resposta |
|---|---|
| `/` | página inicial (200) |
| `/sobre` | página sobre o projeto (200) |
| outro | página de erro (404) |

## O que o projeto pratica

Cliente e servidor, portas, sockets TCP, pedido e resposta HTTP.
