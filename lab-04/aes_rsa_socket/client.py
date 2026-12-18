from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad
import socket
import threading


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv + ciphertext


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[:AES.block_size]
    ciphertext = encrypted_message[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_message = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted_message.decode()


def receive_messages(client_socket, aes_key):
    while True:
        try:
            encrypted_message = client_socket.recv(1024)
            if not encrypted_message:
                break
            print("Received:", decrypt_message(aes_key, encrypted_message))
        except OSError:
            break


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 12345))

    client_key = RSA.generate(2048)
    _server_public_key = RSA.import_key(client_socket.recv(2048))
    client_socket.send(client_key.publickey().export_key(format='PEM'))

    encrypted_aes_key = client_socket.recv(2048)
    aes_key = PKCS1_OAEP.new(client_key).decrypt(encrypted_aes_key)

    receive_thread = threading.Thread(
        target=receive_messages,
        args=(client_socket, aes_key),
        daemon=True,
    )
    receive_thread.start()

    while True:
        message = input("Enter message ('exit' to quit): ")
        client_socket.send(encrypt_message(aes_key, message))
        if message == "exit":
            break

    client_socket.close()


if __name__ == "__main__":
    main()
