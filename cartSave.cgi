#!/usr/bin/python3
def respond(status, reason):
    print(f"Status: {status} {reason}")
    print("Content-Type: application/x-www-form-urlencoded")
    print()
    sys.exit()

import json, os, sys, cgi, cgitb, sqlite3
cgitb.enable()

import databaseManFuncs as database
import productFuncs



user = database.getCookies().get('user', '')
cart = database.getCookies().get('cart', '')
ses = database.getSession()
valid = database.validateSession(user, ses)


if valid:
    try:
        database.updateCart(user, cart)
    except sqlite3.OperationalError:
        err = sys.exc_info()
        respond(400,sys.exc_info())


    respond(200, 'OK')
else:
    respond(403, 'INVALID SESSION')
