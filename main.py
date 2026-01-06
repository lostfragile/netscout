import os
import threading
import sys
import time
import random
import socket
import subprocess
import hashlib
import ssl
from datetime import datetime
import requests
import tkinter as tk
from datetime import datetime
from colorama import Fore, Style, init
REPORT = []
THEME = "cyan"
MENU_PAGE = 1
current_page = 1


init(autoreset=True)



def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input(Fore.YELLOW + "\n[ Press ENTER to return to menu ]")

def loading_screen():
    clear()
    ascii_art = r"""
 ________   _______  _________  ________  ________  ________  ___  ___  _________   
|\   ___  \|\  ___ \|\___   ___\\   ____\|\   ____\|\   __  \|\  \|\  \|\___   ___\ 
\ \  \\ \  \ \   __/\|___ \  \_\ \  \___|\ \  \___|\ \  \|\  \ \  \\\  \|___ \  \_| 
 \ \  \\ \  \ \  \_|/__  \ \  \ \ \_____  \ \  \    \ \  \\\  \ \  \\\  \   \ \  \  
  \ \  \\ \  \ \  \_|\ \  \ \  \ \|____|\  \ \  \____\ \  \\\  \ \  \\\  \   \ \  \ 
   \ \__\\ \__\ \_______\  \ \__\  ____\_\  \ \_______\ \_______\ \_______\   \ \__\
    \|__| \|__|\|_______|   \|__| |\_________\|_______|\|_______|\|_______|    \|__|
                                  \|_________|                                      
                                                                                    
                                                                                    
           🌐 NetScout — Cybersecurity Toolkit 
            Created by @chasedfragile <3
    """

    
    lines = ascii_art.split("\n")
    for line in lines:
        print(Fore.MAGENTA + line.center(os.get_terminal_size().columns))

    
    symbols = ["█", "▓", "▒", "░"]
    bar_len = 30
    progress = 0

    print("\n")  

    while progress < bar_len:
        step = random.randint(1, 2)
        progress += step
        if progress > bar_len:
            progress = bar_len

        bar = random.choice(symbols) * progress
        space = " " * (bar_len - progress)
        percent = int((progress / bar_len) * 100)

        
        bar_line = f"[{bar}{space}] {percent}%"
        print(Fore.GREEN + bar_line.center(os.get_terminal_size().columns), end="\r")
        time.sleep(random.uniform(0.08, 0.16))  # slower for nicer effect

    print("\n")
    time.sleep(0.5)



def banner():
    print(Fore.MAGENTA + r"""
⠀⠀⠀⢸⣦⡀⠀⠀⠀⠀⢀⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣏⠻⣶⣤⡶⢾⡿⠁⠀⢠⣄⡀⢀⣴⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⣀⣼⠷⠀⠀⠁⢀⣿⠃⠀⠀⢀⣿⣿⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠴⣾⣯⣅⣀⠀⠀⠀⠈⢻⣦⡀⠒⠻⠿⣿⡿⠿⠓⠂⠀⠀⢀⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠉⢻⡇⣤⣾⣿⣷⣿⣿⣤⠀⠀⣿⠁⠀⠀⠀⢀⣴⣿⣿⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠸⣿⡿⠏⠀⢀⠀⠀⠿⣶⣤⣤⣤⣄⣀⣴⣿⡿⢻⣿⡆⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠟⠁⠀⢀⣼⠀⠀⠀⠹⣿⣟⠿⠿⠿⡿⠋⠀⠘⣿⣇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢳⣶⣶⣿⣿⣇⣀⠀⠀⠙⣿⣆⠀⠀⠀⠀⠀⠀⠛⠿⣿⣦⣤⣀⠀⠀
⠀⠀⠀⠀⠀⠀⣹⣿⣿⣿⣿⠿⠋⠁⠀⣹⣿⠳⠀⠀⠀⠀⠀⠀⢀⣠⣽⣿⡿⠟⠃
⠀⠀⠀⠀⠀⢰⠿⠛⠻⢿⡇⠀⠀⠀⣰⣿⠏⠀⠀⢀⠀⠀⠀⣾⣿⠟⠋⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠋⠀⠀⣰⣿⣿⣾⣿⠿⢿⣷⣀⢀⣿⡇⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠋⠉⠁⠀⠀⠀⠀⠙⢿⣿⣿⠇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢿⠀⠀⠀⠀⠀⠀⠀
⠀⠀  🌐 NetScout — Cybersecurity Toolkit @chasedfragile
""")

# ------------------ NETWORK TOOLS ------------------

def website_uptime():
    clear(); banner()
    url = input("Enter website URL (https://example.com): ").strip()
    try:
        r = requests.get(url, timeout=6)
        print(Fore.GREEN + f"\nONLINE ({r.status_code})")
        print("Response time:", r.elapsed.total_seconds(), "seconds")
    except Exception as e:
        print(Fore.RED + "OFFLINE")
        print(e)
    pause()

def ip_lookup():
    clear(); banner()
    ip = input("Enter IP (blank = your IP): ").strip()
    try:
        data = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
        if data.get("status") == "success":
            for k, v in data.items():
                print(Fore.GREEN + f"{k:15}: {v}")
        else:
            print(Fore.RED + "Lookup failed.")
    except Exception as e:
        print(e)
    pause()

def dns_lookup():
    clear(); banner()
    domain = input("Enter domain: ").strip()
    domain = domain.replace("http://", "").replace("https://", "").split("/")[0]
    try:
        ip = socket.gethostbyname(domain)
        print(Fore.GREEN + f"Resolved IP: {ip}")
    except Exception as e:
        print(Fore.RED + "DNS failed:", e)
    pause()

def whois_lookup():
    clear(); banner()
    domain = input("Enter domain: ").strip()

    try:
        r = requests.get(
            "https://api.whois.vu/",
            params={"q": domain},
            timeout=6
        )

        if r.status_code == 200 and r.text.strip():
            print(Fore.GREEN + "\nWHOIS DATA:\n")
            print(r.text[:6000])
        else:
            print(Fore.RED + "WHOIS lookup failed.")

    except Exception as e:
        print(Fore.RED + "Error:", e)

    pause()

def port_scanner():
    clear(); banner()
    host = input("Enter host/domain: ").strip()
    host = host.replace("http://", "").replace("https://", "").split("/")[0]
    try:
        ip = socket.gethostbyname(host)
        ports = [21,22,23,25,53,80,110,143,443,445,3389]
        print(Fore.CYAN + f"\nScanning {ip}\n")
        for port in ports:
            sock = socket.socket()
            sock.settimeout(0.4)
            if sock.connect_ex((ip, port)) == 0:
                print(Fore.GREEN + f"Port {port}: OPEN")
            sock.close()
    except Exception as e:
        print(e)
    pause()

def ping_host():
    clear(); banner()
    host = input("Enter host: ").strip()

    if os.name == "nt":
        cmd = f"ping -n 4 {host}"
    else:
        cmd = f"ping -c 4 {host}"

    try:
        subprocess.call(cmd, shell=True)
    except Exception as e:
        print(Fore.RED + "Ping failed:", e)

    pause()


def traceroute():
    clear(); banner()
    host = input("Enter host: ").strip()
    cmd = "tracert" if os.name == "nt" else "traceroute"
    try:
        subprocess.call([cmd, host])
    except:
        print(Fore.RED + "Traceroute failed.")
    pause()

def headers_inspector():
    clear(); banner()
    url = input("Enter URL: ").strip()
    try:
        r = requests.get(url, timeout=5)
        for k, v in r.headers.items():
            print(f"{k}: {v}")
    except:
        print(Fore.RED + "Failed.")
    pause()

# ------------------ OSINT ------------------

def username_check():
    clear(); banner()
    user = input("Enter username: ").strip()
    sites = {
        "GitHub": f"https://github.com/{user}",
        "Twitter/X": f"https://x.com/{user}",
        "Instagram": f"https://instagram.com/{user}",
        "Reddit": f"https://reddit.com/user/{user}",
        "TikTok": f"https://www.tiktok.com/@{user}"
    }
    for name, url in sites.items():
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 404:
                print(Fore.GREEN + f"[AVAILABLE] {name}")
            else:
                print(Fore.RED + f"[TAKEN]     {name}")
        except:
            print(Fore.YELLOW + f"[UNKNOWN]   {name}")
    pause()

def email_mx_lookup():
    clear(); banner()
    domain = input("Enter email domain: ").strip()
    try:
        import dns.resolver
        answers = dns.resolver.resolve(domain, 'MX')
        for r in answers:
            print(Fore.GREEN + str(r.exchange))
    except:
        print(Fore.RED + "MX lookup failed.")
    pause()

# ------------------ SECURITY ------------------

def password_strength():
    clear(); banner()
    pwd = input("Enter password: ")
    score = 0
    if len(pwd) >= 8: score += 1
    if any(c.isupper() for c in pwd): score += 1
    if any(c.islower() for c in pwd): score += 1
    if any(c.isdigit() for c in pwd): score += 1
    if any(c in "!@#$%^&*()" for c in pwd): score += 1
    print(Fore.GREEN + f"Strength score: {score}/5")
    pause()

def hash_identifier():
    clear(); banner()
    h = input("Enter hash: ").strip()
    length = len(h)
    if length == 32: print("Likely MD5")
    elif length == 40: print("Likely SHA1")
    elif length == 64: print("Likely SHA256")
    else: print("Unknown hash type")
    pause()

def random_password():
    clear(); banner()
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    pwd = "".join(random.choice(chars) for _ in range(16))
    print(Fore.GREEN + "Generated password:\n", pwd)
    pause()

# ------------------ CRYPTO ------------------

def crypto_prices():
    clear(); banner()
    coins = input("Coins (comma separated, ex: bitcoin,ethereum): ").strip()
    try:
        r = requests.get(
            "https://api.coingecko.com/api/v3/simple/price",
            params={
                "ids": coins,
                "vs_currencies": "usd,eur,cad,gbp"
            },
            timeout=6
        ).json()
        for coin, prices in r.items():
            print(Fore.GREEN + f"\n{coin.upper()}")
            for cur, val in prices.items():
                print(f" {cur.upper()}: {val}")
    except:
        print(Fore.RED + "Crypto fetch failed.")
    pause()


# ----------- SSL / TLS CERTIFICATE INSPECTOR ---------

def ssl_inspector():
    clear(); banner()
    host = input("Enter domain (no https://): ").strip()

    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=host) as s:
            s.settimeout(5)
            s.connect((host, 443))
            cert = s.getpeercert()

        print(Fore.GREEN + "\nSSL CERTIFICATE INFO\n")
        print("Issuer:", dict(x[0] for x in cert["issuer"]))
        print("Subject:", dict(x[0] for x in cert["subject"]))
        print("Valid From:", cert["notBefore"])
        print("Valid Until:", cert["notAfter"])

        expires = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
        days = (expires - datetime.utcnow()).days
        print("Days Remaining:", days)

    except Exception as e:
        print(Fore.RED + "SSL inspection failed.")
        print(e)

    pause()

def security_headers_check():
    clear(); banner()
    url = input("Enter URL (https://example.com): ").strip()

    try:
        r = requests.get(url, timeout=6)
        headers = r.headers

        checks = {
            "Content-Security-Policy": "CSP",
            "Strict-Transport-Security": "HSTS",
            "X-Frame-Options": "Clickjacking protection",
            "X-Content-Type-Options": "MIME sniffing protection",
            "Referrer-Policy": "Referrer policy"
        }

        print(Fore.CYAN + "\nSecurity Headers:\n")
        for h, desc in checks.items():
            if h in headers:
                print(Fore.GREEN + f"[✓] {h}")
            else:
                print(Fore.RED + f"[✗] {h}  ({desc})")

    except Exception as e:
        print(Fore.RED + "Failed to analyze headers.")
        print(e)

    pause()

def robots_and_sitemap():
    clear(); banner()
    domain = input("Enter domain (example.com): ").strip()

    for path in ["/robots.txt", "/sitemap.xml"]:
        url = f"https://{domain}{path}"
        print(Fore.CYAN + f"\nFetching {url}\n")
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                print(Fore.GREEN + r.text[:2000])
            else:
                print(Fore.RED + f"Not found ({r.status_code})")
        except:
            print(Fore.RED + "Request failed.")

    pause()
def subdomain_scan():
    clear(); banner()
    domain = input("Enter domain: ").strip()

    subs = ["www", "mail", "ftp", "api", "dev", "test", "admin"]
    print(Fore.CYAN + "\nChecking common subdomains:\n")

    for sub in subs:
        host = f"{sub}.{domain}"
        try:
            socket.gethostbyname(host)
            print(Fore.GREEN + f"[FOUND] {host}")
        except:
            print(Fore.RED + f"[NONE ] {host}")

    pause()
def http_status_check():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=5, allow_redirects=False)
        print(Fore.GREEN + f"\nStatus Code: {r.status_code}")
        if "Location" in r.headers:
            print("Redirects to:", r.headers["Location"])
    except:
        print(Fore.RED + "Request failed.")

    pause()

def dns_records():
    clear(); banner()
    domain = input("Enter domain: ").strip()

    records = ["A", "AAAA", "MX", "NS", "TXT"]
    print(Fore.CYAN + "\nDNS Records:\n")

    for rtype in records:
        try:
            answers = socket.getaddrinfo(domain, None)
            print(Fore.GREEN + f"{rtype}: FOUND")
            break
        except:
            print(Fore.RED + f"{rtype}: NOT FOUND")

    pause()

def redirect_chain():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=6, allow_redirects=True)
        print(Fore.CYAN + "\nRedirect Chain:\n")
        for resp in r.history:
            print(f"{resp.status_code} → {resp.url}")
        print(Fore.GREEN + f"\nFinal: {r.status_code} → {r.url}")
    except:
        print(Fore.RED + "Failed to fetch redirects.")

    pause()

def page_info():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=6)
        size = len(r.content)

        title = "N/A"
        if "<title>" in r.text.lower():
            title = r.text.split("<title>")[1].split("</title>")[0]

        print(Fore.GREEN + "\nPage Info:")
        print("Title:", title.strip())
        print("Response Size:", size, "bytes")
    except:
        print(Fore.RED + "Failed to fetch page.")

    pause()
def http_methods_test():
    clear(); banner()
    url = input("Enter URL: ").strip()

    methods = ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    print(Fore.CYAN + "\nHTTP Methods:\n")

    for m in methods:
        try:
            r = requests.request(m, url, timeout=5)
            print(Fore.GREEN + f"{m}: {r.status_code}")
        except:
            print(Fore.RED + f"{m}: BLOCKED")

    pause()
def compression_check():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=5)
        enc = r.headers.get("Content-Encoding", "None")
        print(Fore.GREEN + f"\nCompression: {enc}")
    except:
        print(Fore.RED + "Request failed.")

    pause()
def file_hash():
    clear(); banner()
    path = input("Enter file path: ").strip()

    try:
        with open(path, "rb") as f:
            data = f.read()

        print(Fore.GREEN + "\nHashes:")
        print("MD5:    ", hashlib.md5(data).hexdigest())
        print("SHA1:   ", hashlib.sha1(data).hexdigest())
        print("SHA256: ", hashlib.sha256(data).hexdigest())
    except:
        print(Fore.RED + "Failed to hash file.")

    pause()

import base64

def base64_tool():
    clear(); banner()
    choice = input("Encode or Decode? (e/d): ").lower()
    data = input("Enter text: ")

    try:
        if choice == "e":
            print(Fore.GREEN + base64.b64encode(data.encode()).decode())
        else:
            print(Fore.GREEN + base64.b64decode(data.encode()).decode())
    except:
        print(Fore.RED + "Invalid Base64 input.")

    pause()

def threaded_port_scanner():
    clear(); banner()
    host = input("Enter host/domain: ").strip()
    host = host.replace("http://", "").replace("https://", "").split("/")[0]

    try:
        ip = socket.gethostbyname(host)
    except:
        print(Fore.RED + "Invalid host.")
        pause(); return

    ports = [21,22,23,25,53,80,110,143,443,445,3389,8080]
    open_ports = []

    def scan(port):
        s = socket.socket()
        s.settimeout(0.4)
        if s.connect_ex((ip, port)) == 0:
            open_ports.append(port)
        s.close()

    threads = []
    for p in ports:
        t = threading.Thread(target=scan, args=(p,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print(Fore.GREEN + f"\nOpen ports on {ip}:")
    for p in open_ports:
        print(f"Port {p} OPEN")

    pause()

def tech_fingerprint():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=6)
        headers = r.headers

        print(Fore.CYAN + "\nDetected Technologies:\n")

        if "server" in headers:
            print("Server:", headers["server"])
        if "x-powered-by" in headers:
            print("X-Powered-By:", headers["x-powered-by"])
        if "set-cookie" in headers:
            print("Cookies present → likely backend framework")

        if "wp-content" in r.text.lower():
            print("WordPress detected")
        if "cloudflare" in headers.get("server","").lower():
            print("Cloudflare detected")

    except:
        print(Fore.RED + "Fingerprinting failed.")

    pause()

def save_report():
    clear(); banner()
    filename = f"netscout_report_{int(time.time())}.txt"
    try:
        with open(filename, "w") as f:
            for line in REPORT:
                f.write(line + "\n")
        print(Fore.GREEN + f"Saved to {filename}")
    except:
        print(Fore.RED + "Failed to save report.")
    pause()

def theme_switcher():
    global THEME
    clear(); banner()
    print("[1] Blue\n[2] Red\n[3] Matrix")
    c = input("Choose theme: ")

    if c == "1": THEME = "cyan"
    elif c == "2": THEME = "red"
    elif c == "3": THEME = "green"

    pause()

def plugin_loader():
    clear(); banner()
    print("plugins folder: ./plugins/")
    if not os.path.isdir("plugins"):
        os.mkdir("plugins")
        print("created plugins folder.")
    else:
        print("drop .py plugins inside and restart netscout.")
    pause()

def vulnerability_hints():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=6)
        headers = r.headers

        print(Fore.CYAN + "\nPotential Security Issues:\n")

        if "X-Frame-Options" not in headers:
            print(Fore.YELLOW + "- Missing X-Frame-Options (clickjacking risk)")
        if "Content-Security-Policy" not in headers:
            print(Fore.YELLOW + "- Missing CSP")
        if url.startswith("http://"):
            print(Fore.YELLOW + "- Site not using HTTPS")

    except:
        print(Fore.RED + "Scan failed.")

    pause()

def vulnerability_hints():
    clear(); banner()
    url = input("Enter URL: ").strip()

    try:
        r = requests.get(url, timeout=6)
        headers = r.headers

        print(Fore.CYAN + "\nPotential Security Issues:\n")

        if "X-Frame-Options" not in headers:
            print(Fore.YELLOW + "- Missing X-Frame-Options (clickjacking risk)")
        if "Content-Security-Policy" not in headers:
            print(Fore.YELLOW + "- Missing CSP")
        if url.startswith("http://"):
            print(Fore.YELLOW + "- Site not using HTTPS")

    except:
        print(Fore.RED + "Scan failed.")

    pause()


# ------------------ MENU ------------------

def main_menu():
    global current_page
    while True:
        if current_page == 1:
            page_one()
        elif current_page == 2:
            page_two()
def page_one():
    global current_page
    clear()
    banner()
    print(Fore.CYAN + """
[1]  Website Uptime
[2]  IP / Geo Lookup
[3]  DNS Lookup
[4]  WHOIS Lookup
[5]  Port Scanner
[6]  Ping Host
[7]  Traceroute
[8]  HTTP Headers
[9]  Username Check
[10] HTTP Status Checker
[11] Redirect Chain Viewer
[12] Page Title & Size
[13] HTTP Methods Tester
[14] Compression Check
[15] Robots.txt & Sitemap Fetcher
[16] DNS Records Lookup
[17] Subdomain Scanner
[18] SSL Certificate Inspector

[N] Next Page →
[0] Exit
""")

    choice = input(Fore.YELLOW + "netscout@page1 > ").lower().strip()

    if choice == "1": website_uptime()
    elif choice == "2": ip_lookup()
    elif choice == "3": dns_lookup()
    elif choice == "4": whois_lookup()
    elif choice == "5": port_scanner()
    elif choice == "6": ping_host()
    elif choice == "7": traceroute()
    elif choice == "8": headers_inspector()
    elif choice == "9": username_check()
    elif choice == "10": http_status_check()
    elif choice == "11": redirect_chain()
    elif choice == "12": page_info()
    elif choice == "13": http_methods_test()
    elif choice == "14": compression_check()
    elif choice == "15": robots_and_sitemap()
    elif choice == "16": dns_lookup()
    elif choice == "17": subdomain_scan()
    elif choice == "18": ssl_inspector()
    elif choice == "n":
        current_page = 2
    elif choice == "0":
        sys.exit()
def page_two():
    global current_page
    clear()
    banner()
    print(Fore.MAGENTA + """
          ⣿⠛⠛⠛⠛⠻⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠛⢛⣿⠋⢀⡾⠃⠀⠀⠀⠀⢀⣤⣤⠤⠤⣤⣤⣀⣀⣀⣠⠶⡶⣤⣀⣠⠾⡷⣦⣀⣤⣤⡤⠤⠦⢤⣤⣄⡀⠀⢠⡶⢶⡄⠀⠀
⢠⡟⠁⣴⣿⢤⡄⣴⢶⠶⡆⠈⢷⡀⠀⠀⠀⠀⢀⣭⣫⠵⠥⠽⣄⣝⠵⢍⣘⣄⠳⣤⣀⠀⠀⢀⡤⠊⣽⠁⠀⠸⣇⠀⢿⠀⠀
⠸⢷⣴⣤⡤⠾⠇⣽⠋⠼⣷⠀⠈⢷⡄⢀⣤⡶⠋⠀⣀⡄⠤⠀⡲⡆⠀⠀⠈⠙⡄⠘⢮⢳⡴⠯⣀⢠⡏⠀⠀⠀⢻⠀⢸⠇⠀
⠀⠀⠀⠀⠀⠀⠀⠙⠛⠋⠉⢀⣴⠟⠉⢯⡞⡠⢲⠉⣼⠀⠀⡰⠁⡇⢀⢷⠀⣄⢵⠀⠈⡟⢄⠀⠀⠙⢷⣤⣤⣤⡿⢢⡿⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠟⠑⠊⠁⡼⣌⢠⢿⢸⢸⡀⢰⠁⡸⡇⡸⣸⢰⢈⠘⡄⠀⢸⠀⢣⡀⠀⠈⢮⢢⣏⣤⡾⠃⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣯⣴⠞⡠⣼⠁⡘⣾⠏⣿⢇⣳⣸⣞⣀⢱⣧⣋⣞⡜⢳⡇⠀⢸⠀⢆⢧⠀⠰⣄⢏⢧⣾⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢹⡏⢰⠁⡻⠀⡟⡏⠉⠀⣀⠀⠀⠀⠀⣀⠁⠀⠉⠛⢽⠇⠀⣼⡆⠈⡆⠃⠀⡏⠻⣾⣽⣇⡀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠁⡇⠀⡇⡄⣿⠷⠿⠿⠛⠀⠀⠀⠀⠛⠻⠿⠿⠿⡜⢀⡴⡟⢸⣸⡼⠀⠀⡇⠀⡞⡆⢻⠙⢦⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡶⢀⣼⣿⣬⣽⠧⠬⠇⠀⠀⠀⠀⠀⠀⢞⣯⣭⢺⣔⣪⣾⣤⠺⡇⢳⠀⢠⣧⡾⠛⠛⠻⠶⠞⠁
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠷⢿⠟⠉⡀⠈⢦⡀⠀⠀⣠⠖⠒⠒⢤⡀⠀⢀⡼⠿⢇⡣⢬⣶⠷⢿⣤⡾⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠷⠾⠷⠖⠛⠛⠲⠶⠿⠤⣤⠤⠤⢷⣶⠋⠀⠀⠀⣱⠞⠁⠀⠈⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠓⠒⠚⠋⠀⠀
⠀⠀⠀⠀⠀⠀⠀
[19] Password Strength Checker
[20] Hash Identifier
[21] Random Password Generator
[22] File Hash Generator
[23] Base64 Encode / Decode                             
[24] Crypto Prices
[25] Security Headers Analyzer
[26] Threaded Port Scanner
[27] Tech Stack Fingerprinting
[28] Vulnerability Hints
[29] Save Report
[30] Theme Switcher
[31] Plugin Loader
[32] Launch GUI
        
[B] Back to Page 1
[0] Exit
""")

    choice = input(Fore.YELLOW + "netscout@page2 > ").lower().strip()

    if choice == "19": password_strength()
    elif choice == "20": hash_identifier()
    elif choice == "21": random_password()
    elif choice == "22": file_hash()
    elif choice == "23": base64_tool()
    elif choice == "24": crypto_prices()
    elif choice == "25": security_headers_check()
    elif choice == "26": threaded_port_scanner()
    elif choice == "27": tech_fingerprint()
    elif choice == "28": vulnerability_hints()
    elif choice == "29": save_report()
    elif choice == "30": theme_switcher()
    elif choice == "31": plugin_loader()
    elif choice == "32": launch_gui()
    elif choice == "b":
        current_page = 1
    elif choice == "0":
        sys.exit()

# ------------------ START ------------------

if __name__ == "__main__":
    loading_screen()
    main_menu()
