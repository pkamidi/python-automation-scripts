import ssl
import socket
from datetime import datetime

hostname = "google.com"
port = 443

context = ssl.create_default_context()

with socket.create_connection((hostname, port)) as sock:
    with context.wrap_socket(sock, server_hostname=hostname) as ssock:
        cert = ssock.getpeercert()

expiry_date = cert['notAfter']
expiry_datetime = datetime.strptime(expiry_date, "%b %d %H:%M:%S %Y %Z")

print("SSL Certificate Expiry Date:", expiry_datetime)
