#!/usr/bin/python3
import cgi, cgitb, os, sqlite3, random, hashlib
import databaseManFuncs as func
cgitb.enable();

form = cgi.FieldStorage()
userName = form.getfirst('name', '')
passWord = form.getfirst('pass', '')


infoReplace = ''
print('Content-type: text/html')
print()

def checkSignup():
    if(userName == '' or passWord == ''):
        pass
    else:

        users = func.getTable('main')
        for u in users:
            if u[0] == userName:
                global infoReplace
                infoReplace = 'user: "'+userName+'" already exists'
                return

        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        salt = ''
        for i in range(200):
            salt = salt + chars[random.randint(0,61)]


        hashed = hashlib.sha256(passWord.encode()).hexdigest()
        hashed = hashlib.sha256((hashed + salt).encode()).hexdigest()
        func.writeUser(userName,hashed,salt)
        infoReplace = 'user: "'+userName+'" created'

checkSignup()




file = open('signup.html', 'r').read()
file = file.replace('*infoText*', infoReplace)
print(file)
