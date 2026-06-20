# Install pyfiglet first if not already installed:
# pip install pyfiglet

import pyfiglet

def create_banner(text):
    banner = pyfiglet.figlet_format(text, font="banner")
    print(banner)

if __name__ == "__main__":
    create_banner("I LOVE JESUS")


