import os
import sys
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64

def derive_key(password: str, salt: bytes) -> bytes:
    """Deriva uma chave a partir de uma senha usando PBKDF2."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt_file(file_path: str, password: str):
    """Criptografa um arquivo usando uma senha."""
    salt = os.urandom(16)
    key = derive_key(password, salt)
    fernet = Fernet(key)
    
    with open(file_path, 'rb') as file:
        data = file.read()
    
    encrypted_data = fernet.encrypt(data)
    
    # Salva o salt no início do arquivo criptografado
    encrypted_file_path = file_path + '.enc'
    with open(encrypted_file_path, 'wb') as file:
        file.write(salt + encrypted_data)
    
    print(f"Arquivo criptografado salvo como: {encrypted_file_path}")

def decrypt_file(encrypted_file_path: str, password: str):
    """Descriptografa um arquivo usando uma senha."""
    with open(encrypted_file_path, 'rb') as file:
        data = file.read()
    
    salt = data[:16]
    encrypted_data = data[16:]
    
    key = derive_key(password, salt)
    fernet = Fernet(key)
    
    try:
        decrypted_data = fernet.decrypt(encrypted_data)
        original_file_path = encrypted_file_path[:-4]  # Remove .enc
        with open(original_file_path, 'wb') as file:
            file.write(decrypted_data)
        print(f"Arquivo descriptografado salvo como: {original_file_path}")
    except Exception as e:
        print(f"Erro ao descriptografar: {e}. Verifique a senha.")

def main():
    if len(sys.argv) < 4:
        print("Uso: python main.py <encrypt|decrypt> <caminho_do_arquivo> <senha>")
        sys.exit(1)
    
    operation = sys.argv[1].lower()
    file_path = sys.argv[2]
    password = sys.argv[3]
    
    if operation == 'encrypt':
        encrypt_file(file_path, password)
    elif operation == 'decrypt':
        decrypt_file(file_path, password)
    else:
        print("Operação inválida. Use 'encrypt' ou 'decrypt'.")

if __name__ == "__main__":
    main()