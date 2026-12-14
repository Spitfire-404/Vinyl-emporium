#!/usr/bin/python3

import hashlib

import cgi, cgitb, os, sqlite3, hashlib
import productFuncs as funcs
cgitb.enable();

products = funcs.getProducts()

arg = cgi.FieldStorage().getfirst('product')
prod = [arg,arg,'NULL','NULL']
for p in products:
    if p[0] == arg:
        prod = p
        break

file = open('product.html', 'r').read()
file = file.replace('*descHere*', prod[2])
file = file.replace('*ProductHere*', prod[0])
file = file.replace('*ProductHereFULL*', prod[1])
file = file.replace('*imgPath*', prod[3])

print('Content-type: text/html')
print()

print(file)
