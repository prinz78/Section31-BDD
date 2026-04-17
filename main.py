import psycopg2


try:
    # se connecter a la base de donnee
    conn = psycopg2.connect(
        database="sigma",
        user="postgres",
        password="Meshuggah-78",
        host="localhost",
        port='5432'
    )
    # cree un curseur pour executer les taches
    cursor = conn.cursor()

    # cree une table
    cursor.execute('''create table  if not exists President(
                        ID SERIAL primary key,
                        LastName text not null,
                        FirstName text,
                        Age int,
                        Level bool 
                        )
                        ''')

    # cree des utilisateurs
    #cursor.execute('''insert into President
                            #(LastName,FirstName,Age,Level)
                            #values('Gerald', 'Ford', 50 ,False)''')

    #cursor.execute('''insert into President
                            #(LastName,FirstName,Age,Level)
                            #values('James','Clinton',78,True) ''')

    #cursor.execute('''insert into President
                            #(LastName,FirstName,Age,Level)
                            #values('Donald','Reagan',79,True) ''')



    #conn.commit()

    # executer une tache de type read
    #cursor.execute("select * from taches where etat=1 order by nom_personne ASC")

    # Afficher les donnes
    #data=cursor.fetchall()

    #for d in data:
     #   print(d)

# pour modifier des donnees
    #cursor.execute("""update president set lastname='Bill' where firstname='Clinton' """)

    #conn.commit()

    #cursor.execute("""select * from president """)

    #data = cursor.fetchall()

    #for d in data :
        #print(d)

#pour efface des donnees

    #cursor.execute("""delete from president where level = false""")

    #conn.commit()

    #cursor.execute("""select * from president""")

    #data = cursor.fetchall()

    #for d in data :
        #print(d)






except Exception as e :
    print(e)

finally:
    conn.close()