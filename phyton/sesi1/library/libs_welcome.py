import socket
from time import sleep

# Ambil nama pc
PC_NAME = socket.gethostname()

def pc_name():
    print(f"=== PC KAMU {PC_NAME} ===")

def welcome_message(title):
    style = "*" * (len(title) + 7 )
    
    print(style)
    print(f"** {title} **")
    print(style)
    
def exit_program():
    print('Program akan dihentikan')
    sleep(1)
    print('3...')
    sleep(1)
    print('2...')
    sleep(1)
    print('1...')
    sleep(1)
    print('program berhenti')
    exit()
    
if __name__ == "__main__":
    pc_name()
    exit_program()
    

