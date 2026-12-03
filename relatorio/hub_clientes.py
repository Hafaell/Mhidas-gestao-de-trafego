"""Lista os clientes ativos do Hub de tráfego (somente leitura).

Uso:  python relatorio/hub_clientes.py
Login no .env (fora do git): HUB_URL, HUB_EMAIL, HUB_PASSWORD.
"""
import json
import re
import sys
import urllib.parse
import urllib.request

from midas.config import RAIZ

ESQUEMA = "agencia"
# Saíram da agência, mas o Hub ainda mostra como ativos (confirmado pelo gestor).
SAIRAM = {"DRA. PATRÍCIA CANELAS"}


def ler_env():
    env = {}
    for linha in (RAIZ / ".env").read_text(encoding="utf-8-sig").splitlines():
        if "=" in linha and not linha.lstrip().startswith("#"):
            chave, valor = linha.split("=", 1)
            env[chave.strip()] = valor.strip().strip('"').strip("'")
    faltam = [c for c in ("HUB_URL", "HUB_EMAIL", "HUB_PASSWORD") if not env.get(c)]
    if faltam:
        sys.exit("Falta no .env: " + ", ".join(faltam))
    return env


def baixar(url, cabecalhos=None, corpo=None):
    pedido = urllib.request.Request(url, data=corpo, headers={"User-Agent": "midas", **(cabecalhos or {})})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return resposta.read().decode("utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    env = ler_env()
    partes = urllib.parse.urlsplit(env["HUB_URL"])
    pagina = baixar(f"{partes.scheme}://{partes.netloc}/")
    # A página do Hub publica o endereço do banco e a chave pública do app.
    achado = re.search(r"APP_CONFIG\s*=\s*(\{.*?\})", pagina, re.S)
    if not achado:
        sys.exit("O Hub mudou: APP_CONFIG não encontrado na página.")
    config = json.loads(achado.group(1))
    base, chave = config["SUPABASE_URL"], config["SUPABASE_ANON_KEY"]

    login = json.dumps({"email": env["HUB_EMAIL"], "password": env["HUB_PASSWORD"]}).encode()
    token = json.loads(baixar(f"{base}/auth/v1/token?grant_type=password",
                              {"apikey": chave, "Content-Type": "application/json"}, login))["access_token"]
    cabecalhos = {"apikey": chave, "Authorization": f"Bearer {token}", "Accept-Profile": ESQUEMA}

    def consultar(caminho):
        return json.loads(baixar(f"{base}/rest/v1/{caminho}", cabecalhos))

    # Mesmo filtro da tela Clínicas do Hub.
    clientes = consultar("clientes?select=id,nome_fantasia,razao_social,instagram&status=eq.ativo")
    # Só as colunas necessárias: a tabela tem colunas com token, que não são lidas.
    contas = consultar("contas_anuncio?select=cliente_id,plataforma,account_id,ativa")

    nome = lambda c: " ".join((c["nome_fantasia"] or c["razao_social"] or "").split())
    clientes = [c for c in clientes if nome(c).upper() not in SAIRAM]
    print(f"{len(clientes)} clientes ativos no Hub\n")
    print("| # | Nome no Hub | Instagram | Contas de anúncio ativas |")
    print("|---|---|---|---|")
    for n, c in enumerate(sorted(clientes, key=nome), 1):
        arroba = (c["instagram"] or "").strip().rstrip("/").split("/")[-1].lstrip("@")
        lista = ", ".join(sorted(f"{a['plataforma']} {a['account_id']}" for a in contas
                                 if a["cliente_id"] == c["id"] and a["ativa"]))
        print(f"| {n} | {nome(c)} | {'@' + arroba if arroba else '–'} | {lista or '–'} |")


if __name__ == "__main__":
    main()
