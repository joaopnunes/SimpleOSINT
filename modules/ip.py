import requests

def ip_lookup(ip):
    print(f"\n[+] Informações do IP: {ip}")
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        data = r.json()

        if data.get("status") == "success":
            print(f"País: {data['country']}")
            print(f"Cidade: {data['city']}")
            print(f"ISP: {data['isp']}")
            print(f"ASN: {data['as']}")
        else:
            print("[x] IP não encontrado")
    except requests.exceptions.RequestException:
        print("[!] Erro ao consultar API")
