import random
import os
import time
import json
import sys

# ---------------- CONFIG ----------------
DB_FILE = "database.json"
LOG_FILE = "logs.txt"

# ---------------- CORES ----------------
GREEN = "\033[92m"
RESET = "\033[0m"

# ---------------- UTILS ----------------
def digitar(txt, delay=0.015):
    for c in txt:
        sys.stdout.write(GREEN + c + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

def log(msg):
    with open(LOG_FILE, "a") as f:
        f.write(f"{time.ctime()} - {msg}\n")

# ---------------- GERADORES ----------------
def rand_nome():
    nomes = ["Lucas","Ana","Carlos","Julia","Pedro","Marcos","Fernanda","Rafael"]
    sobrenomes = ["Silva","Souza","Oliveira","Costa","Rocha","Martins"]
    return f"{random.choice(nomes)} {random.choice(sobrenomes)}"

def rand_cpf():
    return f"{random.randint(100,999)}.{random.randint(100,999)}.{random.randint(100,999)}-{random.randint(10,99)}"

def rand_tel():
    return f"(+55) 9{random.randint(1000,9999)}-{random.randint(1000,9999)}"

def rand_cep():
    return f"{random.randint(10000,99999)}-{random.randint(100,999)}"

def rand_idade():
    return random.randint(18, 70)

# ---------------- BANCO ----------------
def gerar_db():
    data = []
    for _ in range(150):
        data.append({
            "nome": rand_nome(),
            "idade": rand_idade(),
            "cpf": rand_cpf(),
            "telefone": rand_tel(),
            "cep": rand_cep()
        })
    return data

def load_db():
    if os.path.exists(DB_FILE):
        return json.load(open(DB_FILE))
    else:
        db = gerar_db()
        save_db(db)
        return db

def save_db(db):
    json.dump(db, open(DB_FILE, "w"), indent=2)

# ---------------- INTERFACE ----------------
def banner():
    print(GREEN + """
███████╗███████╗ ██████╗ ██████╗██╗███████╗████████╗██╗   ██╗
██╔════╝██╔════╝██╔═══██╗██╔════╝██║██╔════╝╚══██╔══╝╚██╗ ██╔╝
█████╗  ███████╗██║   ██║██║     ██║█████╗     ██║    ╚████╔╝ 
██╔══╝  ╚════██║██║   ██║██║     ██║██╔══╝     ██║     ╚██╔╝  
██║     ███████║╚██████╔╝╚██████╗██║███████╗   ██║      ██║   
╚═╝     ╚══════╝ ╚═════╝  ╚═════╝╚═╝╚══════╝   ╚═╝      ╚═╝   

        we are fsociety
""" + RESET)

# ---------------- LOGIN ----------------
def login():
    limpar()
    banner()
    digitar("[SECURE TERMINAL]\n")

    user = input("login: ")
    senha = input("password: ")

    if user == "root" and senha == "fsociety":
        log("Login root bem-sucedido")
        return "admin"
    else:
        log("Login guest")
        return "guest"

# ---------------- COMANDOS ----------------
def show(p):
    print(GREEN + "-"*40 + RESET)
    print(GREEN + f"Nome: {p['nome']}" + RESET)
    print(GREEN + f"Idade: {p['idade']}" + RESET)
    print(GREEN + f"CPF: {p['cpf']}" + RESET)
    print(GREEN + f"Telefone: {p['telefone']}" + RESET)
    print(GREEN + f"CEP: {p['cep']}" + RESET)

def sistema(db, nivel):
    while True:
        cmd = input(GREEN + "\nfsociety@system >>> " + RESET).lower()

        if cmd == "help":
            print("""
help     list     search
scan     whoami   clear
dump     add      delete
exit
""")

        elif cmd == "whoami":
            print(nivel)

        elif cmd == "list":
            for p in db:
                print(p["nome"])

        elif cmd.startswith("search"):
            termo = cmd.replace("search", "").strip()
            res = [p for p in db if termo in p["nome"].lower()]
            for p in res:
                show(p)

        elif cmd == "scan":
            digitar("[SCANNING DATABASE...]")
            time.sleep(1)
            digitar(f"[{len(db)} REGISTROS ENCONTRADOS]")

        elif cmd == "dump":
            if nivel != "admin":
                print("Acesso negado.")
            else:
                save_db(db)
                print("Dump completo salvo.")

        elif cmd == "add":
            if nivel != "admin":
                print("Acesso negado.")
                continue
            nome = input("Nome: ")
            db.append({
                "nome": nome,
                "idade": rand_idade(),
                "cpf": rand_cpf(),
                "telefone": rand_tel(),
                "cep": rand_cep()
            })
            print("Adicionado.")
            log(f"Adicionou {nome}")

        elif cmd == "delete":
            if nivel != "admin":
                print("Acesso negado.")
                continue
            nome = input("Nome para deletar: ")
            db[:] = [p for p in db if nome.lower() not in p["nome"].lower()]
            print("Removido.")
            log(f"Removeu {nome}")

        elif cmd == "clear":
            limpar()
            banner()

        elif cmd == "exit":
            digitar("Encerrando sistema...")
            break

        else:
            print("Comando inválido.")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    db = load_db()
    nivel = login()
    sistema(db, nivel)