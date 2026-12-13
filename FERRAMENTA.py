from multiprocessing.dummy.connection import Connection
import requests
import json
import socket
import ssl
from urllib.parse import urlparse


#proxy + curl = site on/off 

print (" ")

print (" The proxy will make the request to test your IP ")
proxy_ip = input(" { Use a ip proxy to call a cURL = proxys ip } : ")
proxy_port = input(" { Use a port proxy to call a cURL = proxys port } : ")
print ( "Confirming proxy: " + proxy_ip + ":" + proxy_port)

#YES OR NO

proxy_start = input(" { Confirm the proxy+port? (y/n) } : ").lower()

if proxy_start == "y":
    proxy = f"socks5h://{proxy_ip}:{proxy_port}"

    proxies = {

         "https": proxy
    }

    response = None

    try:
        response = requests.get(
           "https://api.ipify.org?format=json",
            proxies=proxies,
            timeout=20,
            stream=True
        )
        response.raise_for_status()
        print("IP: " + response.json()["ip"])
        
    except requests.exceptions.RequestException as error:
        print("Unable to test the proxy: " + str(error))

#HTTPS FORCE :)

print(" HTTPS FORCER !!")

if proxy_start == "y":
    connection = getattr(response.raw, "_connection", None)
    tls_socket = getattr(connection, "sock", None)

    if tls_socket:
        print("TLS Version:", tls_socket.version())
        print("Cipher Suite:", tls_socket.cipher())

        certificate = tls_socket.getpeercert()

        print("\n========== SSL CERTIFICATE ==========")
        print("Subject:", certificate.get("subject"))
        print("Issuer:", certificate.get("issuer"))
        print("Valid from:", certificate.get("notBefore"))
        print("Valid until:", certificate.get("notAfter"))
    else:
        print("TLS socket information unavailable.")

#HEADERS


        print("\n========== RESPONSE HEADERS ==========")

        for name, value in response.headers.items():
            print(name + ": " + value)

        # REQUEST HEADERS

        print("\n========== REQUEST HEADERS ==========")

        for name, value in response.request.headers.items():
            print(name + ": " + value)

        print("\n========== HTTP STATUS ==========")

        print("Status:", response.status_code)
        print("URL:", response.url)

        response.close()

elif proxy_start == "n":
    print("Proxy cancelled.")

else:
    print("Invalid option.")


# 62.210.91.185 1080 :  .IP TEST.
