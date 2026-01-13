import argparse
from modules.username import username_check
from modules.domain import domain_lookup
from modules.ip import ip_lookup

parser = argparse.ArgumentParser(description="SimpleOSINT - OSINT Tool")
parser.add_argument("-u", "--username", help="Buscar username")
parser.add_argument("-d", "--domain", help="Buscar domínio")
parser.add_argument("-i", "--ip", help="Buscar IP")

args = parser.parse_args()

if args.username:
    username_check(args.username)

if args.domain:
    domain_lookup(args.domain)

if args.ip:
    ip_lookup(args.ip)
