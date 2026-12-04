import socket
import pyfiglet

# Set banner
banner = pyfiglet.figlet_format("IP CHECK")
print(banner)

# Domain to IP Convert

domain_name = input("Enter your target Domain: ")
ip = socket.gethostbyname(domain_name)
print(ip)