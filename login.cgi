#!/usr/bin/python3

import hashlib

import json
import cgi, cgitb, os, sqlite3, hashlib
import databaseManFuncs as func
cgitb.enable();


form = cgi.FieldStorage()


userName = form.getfirst('name', '')
passWord = form.getfirst('pass', '')

infoReplace = ''
scriptReplace = ''



ses = ''
def checkSignin():
    global infoReplace, ses, scriptReplace

    if(userName == '' or passWord == ''):
        pass
    else:
        users = func.getTable('main')
        found = False
        for u in users:
            if u[0] == userName:
                found = True



                hashed = hashlib.sha256(passWord.encode()).hexdigest()
                hashed = hashlib.sha256((hashed+u[2]).encode()).hexdigest()
                if hashed != u[1]:
                    infoReplace = 'wrong Password for: "' + userName + '"'
                else:

                    infoReplace = userName + " has been loged in"
                    func.closeSession(userName)
                    ses = func.createSession(userName)
                    print("Set-Cookie: sessionID="+ses)
                    print("Set-Cookie: user="+userName)

                    carts = func.getTable('carts')
                    for c in carts:
                        if c[0] == userName:
                            scriptReplace = f'''<script>
                            localStorage.removeItem("cart");
                            localStorage.setItem('cart', '{c[1]}');\
                            </script>
                            '''


                break

        if found == False:
            infoReplace = 'user "'+userName+'" not found!'

print('Content-type: text/html')
checkSignin()

print()

file = open('login.html', 'r').read()
file = file.replace('*infoText*', infoReplace)
file = file.replace('*script*', scriptReplace)
if (func.validateIsAdmin('admin', ses) or func.validateIsAdmin('admin', func.getSession())):
    file = file.replace('<a href="signup.cgi" class="nav" style="width: 100px">Sign up</a>','<a href="admin.cgi" class="nav" style="width: 100px">Admin</a>')
print(file)
