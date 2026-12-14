#!/usr/bin/python3

import cgi, cgitb, os, sqlite3, hashlib, sys
from uu import decode
import productFuncs as funcs
import databaseManFuncs as dataFuncs

cgitb.enable();

#just in case
try:
    valid = dataFuncs.validateIsAdmin(dataFuncs.getCookies()['user'], dataFuncs.getSession())
except:
    valid = False

print('Content-type: text/html')

if not valid:
    print('Status: 404 NOT FOUND')
    print()
    sys.exit()

print()


form = cgi.FieldStorage()

infoReplace = ''


if os.environ.get('REQUEST_METHOD') == 'POST':
    keys = form.keys()
    if 'delete' in keys:
        name = form.getfirst('delName')
        if(name == None):
            infoReplace = 'name error'
        else:
            funcs.deleteProduct(name)
            infoReplace = name+' has been deleted'


    elif 'make' in keys:

        image = form["makeImg"]
        desc = form['makeDesc']

        file = open('productImages/'+image.filename, 'wb')
        file.write(image.file.read())

        funcs.writeProduct(form.getfirst('makeName'),form.getfirst('makeFullName'),desc.file.read().decode("utf-8"), 'productImages/'+image.filename)

    elif 'deleteUser' in keys:
        name = form.getfirst('delName')
        if(name == None):
            infoReplace = 'name error'
        else:
            dataFuncs.deleteUser(name)
            infoReplace = 'user: '+name+' has been deleted'



file = open('admin.html', 'r').read()
file = file.replace('*infoText*', infoReplace)
print(file)
