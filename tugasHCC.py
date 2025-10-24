import json

data = [{
    "nama":"Iwan",
    "hobi":"makan",
    "asal daerah":"Parepare",
    "tanggal lahir":"7/12/2005",
    "motto hidup":"Dunia harus seimbang"
}]

changed = None
deleted = None
# create
def create():
    while True:
        nama = input("Masukkan nama : ")
        hobi = input("Masukkan hobi : ")
        asal = input("Masukkan asal daerah : ")
        TLahir = input("Masukkan tanggal lahir : ")
        motto = input("Masukkan motto hidup : ")

        if(nama!="" and hobi!="" and asal!="" and TLahir!="" and motto!=""):
           break
        else:
            print("Masukkan data yang dibutuhkan \n") 
    data.append({
        "nama": nama,
        "hobi": hobi,
        "asal": asal,
        "tanggal lahir": TLahir,
        "motto":motto
    })

# update
def update(nama):
        global changed
        changed = False

        for d in data:
            if d["nama"] == nama: 
                namaNew = input("Masukkan nama baru : ")
                hobiNew = input("Masukkan hobi baru : ")
                asalNew = input("Masukkan asal daerah baru : ")
                TLahirNew = input("Masukkan tanggal lahir baru : ")
                mottoNew = input("Masukkan motto hidup baru : ")

                def change(d, bio,new):
                    d.update({bio : new}) 

                if(namaNew!=""): change(d,"nama",namaNew)
                elif(hobiNew!=""): change(d,"hobi",hobiNew)
                elif(asalNew!=""): change(d,"asal",asalNew)
                elif(TLahirNew!=""): change(d,"tanggal lahir",TLahirNew)
                elif(mottoNew!=""): change(d,"motto",mottoNew)
                print("data berhasil diubah \n")
                changed=True

# delete
def delete(nama):
    global deleted
    deleted = False
    for d in data:
        d["nama"] == nama
        data.remove(d)
    deleted = True

while True:
    print("Pilihan : create|read|update|delete|exit \n")
    pilihan = input("Masukkan pilihan anda : ")

    if(pilihan == "create" or pilihan == "1"):
        print("")
        create()
    
    elif(pilihan == "read" or pilihan == "2"):
        print("")
        # styling data
        database = json.dumps(data,indent=5)
        print(database,"\n")
    
    elif(pilihan =="update" or pilihan == "3"):
            while True:
                nama = input("Masukkan nama dari data yang ingin diubah : ")
                for d in data:
                    if d["nama"] != nama:
                        print("Masukkan nama yang benar")
                    else:
                        update(nama)
                if(changed == True):
                    break
    
    elif(pilihan == "delete" or pilihan =="4"):
        while True:
            nama = input("Masukkan nama dari data yang ingin dihapus : ")
            for d in data:
                if d["nama"] != nama:
                    print("Masukkan nama yang benar")
                else:
                    delete(nama)
            if deleted == True:
                break

    elif(pilihan =="exit" or pilihan =="5"):
        break