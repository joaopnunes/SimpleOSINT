import requests

SITES = {
    "GitHub": "https://github.com/{}",
    "Twitter": "https://twitter.com/{}",
    "Instagram": "https://www.instagram.com/{}/",
    "Reddit": "https://www.reddit.com/user/{}"
}

def username_check(username):
    print(f"\n[+] Verificando username: {username}\n")
    for site, url in SITES.items():
        try:
            r = requests.get(url.format(username), timeout=5)
            if r.status_code == 200:
                print(f"[✓] Encontrado em {site}: {url.format(username)}")
            else:
                print(f"[x] Não encontrado em {site}")
        except requests.exceptions.RequestException:
            print(f"[!] Erro ao conectar em {site}")
