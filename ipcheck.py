import socket
import pyfiglet
import termcolor

# Set banner
banner = termcolor.colored(pyfiglet.figlet_format("IP CHECK"), "blue")
print(banner)

# Domain to IP Convert

domain_name = input("Enter your target Domain: ")
ip = socket.gethostbyname(domain_name)
print(ip)