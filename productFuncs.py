#!/usr/bin/python3

from hashlib import sha224
from random import randint

import cgi, cgitb, os, sqlite3
cgitb.enable();


def getProducts():
    con = sqlite3.connect('products.dat')
    cur = con.cursor();
    res = cur.execute('select * from main').fetchall()
    con.close()
    return(res)


def writeProduct(name: str, fullName: str, desc: str, imgPath: str):
    con = sqlite3.connect('products.dat')
    cur = con.cursor();
    arg = 'insert into main values("'+name+'","'+fullName+'",'+"'"+desc+"'"+',"'+imgPath+  '")'
    cur.execute(arg)
    con.commit()
    con.close()



def deleteProduct(name: str):
    con = sqlite3.connect('products.dat')
    cur = con.cursor();
    cur.execute('delete from main where name = ?', (name,))
    con.commit()
    con.close()
