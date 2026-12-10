from collections import Counter
import re

def analyze_log():
    print("📊 LOG ANALYZER - Encryption Enchanter")
    print("=" * 45)
    print("Analizeaza loguri si gaseste atacuri.\n")

    # Log exemplu - ca sa testezi imediat
    print("Folosim un log exemplu. Poti pune logul tau in fisierul log.txt\n")
    
    sample_log = """192.168.1.10 - - [10/Dec/2026] "GET /login" 401
192.168.1.10 - - [10/Dec/2026] "GET /login" 401
192.168.1.10 - - [10/Dec/2026] "GET /login" 401
192.168.1.10 - - [10/Dec/2026] "GET /login" 401
192.168.1.10 - - [10/Dec/2026] "GET /login" 401
10.0.0.5 - - [10/Dec/2026] "GET /admin" 404
10.0.0.5 - - [10/Dec/2026] "GET /admin" 404
192.168.1.20 - - [10/Dec/2026] "GET /home" 200
192.168.1.20 - - [10/Dec/2026] "GET /profil" 200"""

    ips = re.findall(r"\d+\.\d+\.\d+\.\d+", sample_log)
    failed = sample_log.count("401")
    not_found = sample_log.count("404")
    success = sample_log.count("200")

    print("--- REZULTAT ---\n")
    print(f"Total linii analizate: {len(sample_log.splitlines())}")
    print(f"✅ Logari reusite (200): {success}")
    print(f"❌ Logari esuate (401): {failed}")
    print(f"🔍 Pagini inexistente (404): {not_found}\n")

    print("Top IP-uri care au accesat:")
    for ip, count in Counter(ips).most_common():
        print(f"  {ip} -> {count} incercari")

    print("\n--- ALERTA ---")
    for ip, count in Counter(ips).most_common():
        if count >= 4:
            print(f"🚨 ATAC BRUTE-FORCE detectat de la {ip}!")
            print(f"   {count} incercari esuate de login!")
            print(f"   RECOMANDARE: Blocheaza IP-ul {ip} in firewall!")
    
    print("\n✅ Analiza completa!")

if __name__ == "__main__":
    analyze_log()
