import socket
import termcolor
import pyfiglet


banner = termcolor.colored(pyfiglet.figlet_format("RECON-X"), "blue")
print(banner)

def domain_lookup():
    try:
        domain = input("Enter your domain: ")
        ip = socket.gethostbyname(domain)
    except socket.gaierror as error:
        print("Could not resolve domain!", error)
    else:
        print(ip)
    finally:
        print("Domain lookup finished.")
def dns_lookup():
    print("DNS lookup function started")
def port_checker():
    print("Port checker function started")



while True:
    print("""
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