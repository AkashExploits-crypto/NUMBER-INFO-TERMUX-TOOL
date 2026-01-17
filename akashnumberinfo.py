import requests
import sys
import os

API_URL = "https://akash-number-info-api.vercel.app/api/number"
SELLER = "@AkashExploits1"

def clear():
    os.system("clear")

def banner():
    print("""
╔══════════════════════════════════════════════╗
║   ███╗   ██╗██╗   ██╗███╗   ███╗ ██████╗     ║
║   ████╗  ██║██║   ██║████╗ ████║██╔═══██╗    ║
║   ██╔██╗ ██║██║   ██║██╔████╔██║██║   ██║    ║
║   ██║╚██╗██║██║   ██║██║╚██╔╝██║██║   ██║    ║
║   ██║ ╚████║╚██████╔╝██║ ╚═╝ ██║╚██████╔╝    ║
║   ╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝ ╚═════╝     ║
╠══════════════════════════════════════════════╣
║        NUMBER INFO API TOOL (PAID)            ║
║        Developer : AKASH                      ║
║        Buy API   : @AkashExploits1             ║
╚══════════════════════════════════════════════╝
""")

def price_list():
    print("""
╔════════════ 💰 API PRICE LIST 💰 ════════════╗
║  1 Day Access   : ₹10                        ║
║  7 Days Access  : ₹50                        ║
║  30 Days Access : ₹200                       ║
╚══════════════════════════════════════════════╝
""")

clear()
banner()
price_list()

number = input("Enter Target Number : ").strip()
api_key = input("Enter API Key       : ").strip()

print("\n[*] Fetching data... Please wait\n")

params = {
    "num": number,
    "key": api_key
}

try:
    response = requests.get(API_URL, params=params, timeout=15)
    data = response.json()
except:
    print("❌ API CONNECTION ERROR")
    sys.exit()

# ---------- BASIC CHECK ----------
if data.get("success") is not True:
    print(f"""
❌ INVALID API KEY
━━━━━━━━━━━━━━━━━━
Contact Seller : {SELLER}
""")
    sys.exit()

# ---------- KEY DETAILS ----------
key_details = data.get("key_details")

if not key_details:
    print(f"""
❌ KEY DETAILS NOT FOUND
━━━━━━━━━━━━━━━━━━
Contact Seller : {SELLER}
""")
    sys.exit()

status = key_details.get("status", "").lower()

if status != "active":
    print(f"""
❌ API KEY EXPIRED
━━━━━━━━━━━━━━━━━━
Contact Seller : {SELLER}
""")
    sys.exit()

# ---------- USER DATA ----------
user = data["result"][0]

expiry_date = key_details.get("expiry_date", "N/A")
days_left = key_details.get("days_remaining", "N/A")

address = user.get("address", "").replace("!", " ")

print(f"""
╔════════════ 📡 TARGET INFORMATION 📡 ════════════╗
║ Name        : {user.get("name","N/A")}
║ Father      : {user.get("father_name","N/A")}
║ Mobile      : {user.get("mobile","N/A")}
║ Alt Mobile  : {user.get("alt_mobile","N/A")}
║ Circle      : {user.get("circle","N/A")}
║ ID Number   : {user.get("id_number","N/A")}
║ Email       : {user.get("email","N/A")}
║ Address     : {address}
║ Key Expiry  : {days_left} ({expiry_date})
╚══════════════════════════════════════════════╝

API Support : {SELLER}
""")
