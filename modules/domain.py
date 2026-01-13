import socket
import whois

def domain_lookup(domain):
    print(f"\n[+] Informações do domínio: {domain}")
    try:
        ip = socket.gethostbyname(domain)
        print(f"[✓] IP: {ip}")

        w = whois.whois(domain)
        print(f"[✓] Organização: {w.org}")
        print(f"[✓] País: {w.country}")
    except Exception as e:
        print(f"[!] Erro: {e}")
