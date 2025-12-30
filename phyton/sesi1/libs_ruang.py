import random

def ruangan():
    posisi_rama = random.randint(1, 4)
    
    bentuk_ruang = "[---]"
    ruang_kosong = [bentuk_ruang] * 4 #INI TETAP KOSONG

    ruang_rama = ruang_kosong.copy() #INI RUANGAN RAMA
    ruang_rama[posisi_rama - 1] = "[>_<]" 

    ruang_kosong = ' '.join(ruang_kosong)
    ruang_rama = ' '.join(ruang_rama)
    
    return ruang_kosong, ruang_rama, posisi_rama