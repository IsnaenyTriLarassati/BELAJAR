import random

def ruangan():
    posisi_lara = random.randint(1, 4)
    
    bentuk_ruang = "[---]"
    ruang_kosong = [bentuk_ruang] * 4 #INI TETAP KOSONG

    ruang_lara = ruang_kosong.copy() #INI RUANGAN lara
    ruang_lara[posisi_lara - 1] = "[ 🦥 ]" 

    ruang_kosong = ' '.join(ruang_kosong)
    ruang_lara = ' '.join(ruang_lara)
    
    return ruang_kosong, ruang_lara, posisi_lara