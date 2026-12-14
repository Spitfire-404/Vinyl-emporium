#!/usr/bin/python3

import json
import cgi, cgitb, os, sqlite3, hashlib
from uu import decode
import productFuncs as funcs

products = funcs.getProducts();


print('Content-type: text/html')
print()



file = open('cart.html', 'r').read()


paths = {}
for prod in products:
    paths[prod[0]] = prod[3]

file = file.replace('*pathsHere*', json.dumps(paths))

print(file)
