#!/usr/bin/python3

from hashlib import sha224
from operator import contains
from random import randint

import cgi, cgitb, os, sqlite3, json
import productFuncs as product
cgitb.enable();


def getTable(table: str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    res = cur.execute('select * from '+table).fetchall()
    con.close()
    return(res)


def writeUser(name: str, hash: str, salt: str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    cur.execute('insert into main values("'+name+'","'+hash+'","'+salt+  '")')
    con.commit()
    con.close()


def deleteUser(name: str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    cur.execute('delete from main where username="'+name+'"')
    con.commit()
    con.close()
    deleteCart(name)
    closeSession(name)


def createSession(name: str) -> str:
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();

    sesID = sha224(str(randint(0,999999)).encode()).hexdigest()
    cur.execute('insert into sessions values("'+name+'","'+sesID+'")')
    con.commit()
    con.close()

    return sesID

def validateSession(name: str, sesID: str) -> bool:
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    res = cur.execute('select * from sessions').fetchall()
    con.close()


    for ses in res:
        if ses[0] == name and ses[1] == sesID:
            return True
    return False

def validateIsAdmin(name: str, sesID: str) -> bool:
    if not validateSession(name, sesID):
        return False

    admins = getTable('admins')
    for a in admins:
        if a[0] == name:
            return True

    return False


def getSession() -> str:
    try:
        ses = getCookies()['sessionID']
    except:
        ses = 'NULL'

    return ses



def closeSession(name: str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    cur.execute('delete from sessions where user="'+ name +'"')
    con.commit()
    con.close()

def getCookies():
    cookies = {}
    if 'HTTP_COOKIE' in os.environ:
        cookie_string = os.environ['HTTP_COOKIE']
        for cookie in cookie_string.split(';'):
            cookie = cookie.strip()
            if '=' in cookie:
                key, value = cookie.split('=', 1)
                cookies[key] = value
    return cookies


#cart as json
def makeCart(user: str, cart:str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    cur.execute('insert into carts values('+"'"+user+"'"+','+"'"+cart+"'"+');')
    con.commit()
    con.close()

def updateCart(user: str, cart:str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    if cart == "{}":
        cur.execute("delete from carts where user='"+user+"'")
        con.commit()
        con.close()
        return

    prod = product.getProducts()
    cart_data = json.loads(cart)
    newcart = {}
    for p in prod:
        if p[0] in cart_data and cart_data[p[0]] is not None:
            newcart[p[0]] = cart_data[p[0]]
    cart = json.dumps(newcart)




    res = cur.execute('select * from carts where user='+"'"+ user +"';").fetchall()
    if res == []:
        makeCart(user,cart)
        return

    cur.execute('update carts set cart='+"'"+cart+"'"+' where user='+"'"+user+"'"+';')
    con.commit()
    con.close()

def deleteCart(user: str):
    con = sqlite3.connect('userAuth.dat')
    cur = con.cursor();
    cur.execute('delete from carts where user="'+ user +'"')
    con.commit()
    con.close()
