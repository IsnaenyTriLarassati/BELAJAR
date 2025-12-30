from libs_welcome import welcome_message

welcome_message("BELAJAR FUNCTION PARAMETER")

# Inputan pada parameter
def angka(a, b):
    return a * b

print(f"Hasilnya = {angka(4, 5)}")

# Inputan Dari User
x = int(input("\nMasukkan angka untuk x: "))
y = int(input("Masukkan angka untuk y: "))

def input():
    return x + y

print(f"Hasil {x} + {y} = {input()}")