#Modules
import socket



def domain_lookup():
    try:
        domain = input("Enter your domain: ")
        ip = socket.gethostbyname(domain)
        print(ip)
    except socket.gaierror:
        print("Could not resolve domain!")
def dns_lookup():
    print("DNS lookup function started")
def port_checker():
    print("Port checker function started")



while True:
    print("""
==================================================================
                            RECON-X                               
                       Network Recon Tool                         
==================================================================


[1] Domain to IP Lookup
[2] Reverse DNS Lookup
[3] Port Checker
[4] Exit
""")
    num = input("Enter your choice: ")
    if num == "1":
        domain_lookup()
    elif num == "2":
        dns_lookup()
    elif num == "3":
        port_checker()
    elif num == "4":
        print("Exiting RECON-X...")
        break
    else:
        print("Invalid Choice!")