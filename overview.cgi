#!/usr/bin/python3

import hashlib

from operator import contains
import cgi, cgitb, os, sqlite3, hashlib
import productFuncs as funcs
cgitb.enable();



print('Content-type: text/html')
print()

allListings = ''
products = funcs.getProducts()
search = cgi.FieldStorage().getfirst('search')

for prod in products:

    if search == None or search == '*' or str(prod[0]).capitalize().__contains__(str(search).capitalize()) or str(prod[1]).capitalize().__contains__(str(search).capitalize()):
        listing = open('productListing.html', 'r').read()
        listing = listing.replace('*nameHere*', prod[0])
        listing = listing.replace('*nameHereFull*', prod[1])
        listing = listing.replace('*descHere*', prod[2])
        listing = listing.replace('*imgPath*', prod[3])

        allListings = allListings + listing


file = open('overview.html', 'r').read()
file = file.replace('*listHere*', allListings)
print(file)
