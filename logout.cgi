#!/usr/bin/python3

import hashlib

import cgi, cgitb, os, sqlite3, hashlib
import databaseManFuncs as func
cgitb.enable();



infoReplace = ''
try:
    user = func.getCookies()['user']
    func.closeSession(user)
except:
    pass

print("Set-Cookie: sessionID=NULL; Max-Age=0")
print("Set-Cookie: user=NULL; Max-Age=0")
print("Set-Cookie: cart=NULL; Max-Age=0")


print('Content-Type: text/html')
print()
print('<script src="cartManager.js"></script>')
print('<script> localStorage.removeItem("cart");  </script>')
print('<title>Logout</title>')
print("<META HTTP-EQUIV=refresh CONTENT=\"1;URL=login.cgi\">\n")
