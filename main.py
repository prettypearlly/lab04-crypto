from Crypto.Cipher import DES, DES3, AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def adjust_length(key: str, length: int) -> bytes: 
    key_bytes = key.encode('utf-8')
    key_length = len(key_bytes)
    
    if key_length < length:
        missing_bytes = length - key_length

        filling: str = get_random_bytes(missing_bytes)
        final_key = key_bytes + filling
    elif key_length > length:
        final_key = key_bytes[:length]
    else:
        final_key = key_bytes 

    print(f"Clave ajustada: {final_key}")
    print(f"Tamaño en bytes de clave ajustada: {len(final_key)}")

    return final_key


def encrypt_decrypt(cipher_class, mode, key_bytes, iv_bytes, text_str):
    text_bytes = text_str.encode('utf-8')
    block_size = cipher_class.block_size
    padded_text = pad(text_bytes, block_size)

    cipher = cipher_class.new(key_bytes, mode, iv_bytes)
    encrypted_bytes = cipher.encrypt(padded_text)
    print(f"Texto cifrado en hexadecimal: {encrypted_bytes.hex()}")

    decipher = cipher_class.new(key_bytes, mode, iv_bytes)
    decrypted_padded_bytes = decipher.decrypt(encrypted_bytes)
    decrypted_bytes = unpad(decrypted_padded_bytes, block_size)
    decrypted_text = decrypted_bytes.decode('utf-8')
    print(f"Texto descifrado: {decrypted_text}")


def des_algorithm(key: str, iv: str, text: str):
    adjusted_key = adjust_length(key, 8)
    adjusted_iv = adjust_length(iv, 8) 
    
    encrypt_decrypt(DES, DES.MODE_CBC, adjusted_key, adjusted_iv, text)


def des3_algorithm(key: str, iv: str, text: str):
    adjusted_key = adjust_length(key, 16)
    adjusted_iv = adjust_length(iv, 8) 
    
    encrypt_decrypt(DES3, DES3.MODE_CBC, adjusted_key, adjusted_iv, text)


def aes256_algorithm(key: str, iv: str, text: str):
    adjusted_key = adjust_length(key, 32)
    adjusted_iv = adjust_length(iv, 16)
    
    encrypt_decrypt(AES, AES.MODE_CBC, adjusted_key, adjusted_iv, text)

          

if __name__ == '__main__': 
    print("1: DES")
    print("2: 3DES")
    print("3: AES-256")
    print("4: Salir")
    
    option = input("Seleccione el algoritmo: ")
    
    
    while True: 
        if option == '1':
            key: str = input('Seleccione la llave de cifrado para DES: ')
            iv: str = input('Seleccione el vector de inicializacion para DES: ')
            text: str = input('Seleccione el texto a cifrar para DES: ')
            des_algorithm(key, iv, text)
            break
        elif option == '2':
            key: str = input('Seleccione la llave de cifrado para 3DES: ')
            iv: str = input('Seleccione el vector de inicializacion para 3DES: ')
            text: str = input('Seleccione el texto a cifrar para 3DES: ')
            des3_algorithm(key, iv, text)
            break
        elif option == '3':
            key: str = input('Seleccione la llave de cifrado para AES: ')
            iv: str = input('Seleccione el vector de inicializacion para AES: ')
            text: str = input('Seleccione el texto a cifrar para AES: ')
            aes256_algorithm(key, iv, text)
            break
        elif option == '4':
            break
        else: 
            print("Opcion invalida")