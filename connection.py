import sqlite3 as sql 
con=sql.connect('store.db')
cur=con.cursor()
cur.execute(''' create table if not exists users(
            id integer primary key autoincrement,
            name varchar(100) not null,
            email varchar(100) unique not null,
            username varchar(100) unique not null,
            password varchar(100)  not null )
''')
cur.execute(''' create table if not exists sales(
id integer primary key autoincrement,
productname varchar(100) not null,
productprice varchar(50) not null,
productdecription varchar(225) not null,
productsize varchar(50) not null,
productcolor varchar(50) not null) 
''')