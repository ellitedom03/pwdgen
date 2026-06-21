#!/usr/bin/env python3
"""PwdGen — Secure password & passphrase generator. Author: HamdenTwins Digital. MIT. v1.0.0"""
import sys, secrets, string, argparse
V="1.0.0"

WORDS = ["alpha","bravo","charlie","delta","echo","foxtrot","golf","hotel","india","juliet","kilo","lima","mike","november","oscar","papa","quebec","romeo","sierra","tango","uniform","victor","whiskey","xray","yankee","zulu","amber","bronze","cobalt","diamond","emerald","frost","granite","haven","ivory","jade","krypton","laser","magnet","nebula","onyx","photon","quartz","radium","silver","topaz"]

def gen_password(length=16, upper=True, digits=True, symbols=True):
    chars = string.ascii_lowercase
    if upper: chars += string.ascii_uppercase
    if digits: chars += string.digits
    if symbols: chars += "!@#$%^&*"
    pwd = [secrets.choice(string.ascii_lowercase), secrets.choice(string.ascii_uppercase) if upper else "", secrets.choice(string.digits) if digits else "", secrets.choice("!@#$%^&*") if symbols else ""]
    pwd = [c for c in pwd if c] + [secrets.choice(chars) for _ in range(length - len([c for c in pwd if c]))]
    secrets.SystemRandom().shuffle(pwd)
    return "".join(pwd)

def gen_passphrase(count=4, sep="-", capitalize=True):
    words = [secrets.choice(WORDS) for _ in range(count)]
    if capitalize: words = [w.capitalize() for w in words]
    return sep.join(words) + sep + str(secrets.randbelow(100))

def main():
    p = argparse.ArgumentParser(description=f"PwdGen v{V}")
    p.add_argument("--length","-l",type=int,default=16,help="Password length")
    p.add_argument("--count","-n",type=int,default=5,help="Number of passwords")
    p.add_argument("--passphrase","-p",action="store_true",help="Generate passphrase")
    p.add_argument("--words","-w",type=int,default=4,help="Words in passphrase")
    p.add_argument("--no-symbols",action="store_true"); p.add_argument("--no-digits",action="store_true")
    a = p.parse_args()
    
    for _ in range(a.count):
        if a.passphrase: print(gen_passphrase(a.words))
        else: print(gen_password(a.length, not a.no_symbols, not a.no_digits))

if __name__=="__main__": main()
