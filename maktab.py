import sqlite3 as sql

with sql.connect("maktab4.db") as con:
    cur = con.cursor()
    
    cur.execute("""CREATE TABLE IF NOT EXISTS  students(
        id INTEGER PRIMARY KEY, 
        first_name TEXT,
        last_name TEXT,
        middle_name TEXT,
        age INTEGER,
        street TEXT
    )""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (1, 'Muhlisa', 'Atanazarova', 'Hurshid qizi', 16, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (2, 'Umida', 'Azatova', 'Umid qizi', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (3, 'Sanjar', 'Berdiyev', 'Polat ogli', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (4, 'Muahmmadali', 'Baxtiyorov', 'Ali ogli', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (5, 'Otabek', 'Batiyorov', 'Otabek ogli', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (6, 'Shaxzod', 'Bogbekov', 'Umid ogli', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (7, 'Gulmira', 'Davletova', 'Umirbek qizi', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (8, 'Xursand', 'Dostchanov', 'Shermat ogli', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (9, 'Egamberdi', 'Egamberdiyev', 'Xojamurod ogli', 17, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (10, 'Asad', 'Ibragimov', 'Temur ogli', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (11, 'Bibijon', 'Iskandarov', 'Sobir qizi', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (12, 'Soliha', 'Ismoilova', 'Zokirjon qizi', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (13, 'Xudoybergan', 'Jangirov', 'Jalol ogli', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (14, 'Marjona', 'Juamanazarova', 'Yoldosh qizi', 15, 'Sahovat MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (15, 'Sirojiddin', 'Madrimov', 'Sanjar ogli', 15, 'Sahovat MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (16, 'Xumoyiddin', 'Mamasharipov', 'Dilmurod ogli', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (17, 'Asal', 'Mahmudova', 'Asad qizi', 15, 'Muhabbat MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (18, 'Muharram', 'Oktamboyeva', 'Shokir qizi', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (19, 'Botir', 'Orinboyev', 'Bobur ogli', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (20, 'Yulduz', 'Qurbonboyev', 'Kamol qizi', 15, 'Sahovat MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (21, 'Mirkamol', 'Rajabboyev', 'Davlat ogli', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (22, 'Shaxrizoda', 'Rajabova', 'Karim qizi', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (23, 'Inobat', 'Rozimboyeva', 'Alisher qizi', 15, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (24, 'Baxtbek', 'Rozmetov', 'Nemat ogli', 16, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (25, 'Marjona', 'Setmamatova', 'Axmed qizi', 16, 'Yoshlik MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (26, 'Dilafruz', 'Sultonova', 'Sherzod qizi', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (27, 'Amir', 'Turayev', 'Ravil ogli', 16, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (28, 'Shaxlo', 'Yoqubova', 'Shemat qizi', 15, 'Sahovat MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (29, 'Bunyod', 'Yolliyev', 'Botir ogli', 15, 'Navbahor MFY')""")
    
    cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, middle_name, age, street)
                VALUES (30, 'Boboxon', 'Yolliyev', 'Botir ogli', 16, 'Navbahor MFY')""")
    
    con.commit()