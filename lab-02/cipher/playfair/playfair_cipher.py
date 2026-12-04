class PlayFairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        key = key.upper().replace("J", "I")
        # Preserve character order while deduplicating valid letters
        matrix = list(dict.fromkeys(ch for ch in key if ch in alphabet))
        remaining_letters = [letter for letter in alphabet if letter not in matrix]

        for letter in remaining_letters:
            matrix.append(letter)
            if len(matrix) == 25:
                break

        playfair_matrix = [matrix[i:i + 5] for i in range(0, len(matrix), 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        return None

    def playfair_encrypt(self, plain_text, matrix):
        plain_text = "".join(
            ch for ch in plain_text.upper().replace("J", "I") if ch.isalpha()
        )
        pairs = []
        i = 0
        while i < len(plain_text):
            if i + 1 == len(plain_text):
                pairs.append(plain_text[i] + "X")
                i += 1
            elif plain_text[i] == plain_text[i + 1]:
                pairs.append(plain_text[i] + "X")
                i += 1
            else:
                pairs.append(plain_text[i:i + 2])
                i += 2

        encrypted_text = ""
        for pair in pairs:
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            if row1 == row2:
                encrypted_text += matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:
                encrypted_text += matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
            else:
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        cipher_text = "".join(
            ch for ch in cipher_text.upper().replace("J", "I") if ch.isalpha()
        )
        if not cipher_text:
            return ""

        decrypted_text = ""
        for i in range(0, len(cipher_text), 2):
            pair = cipher_text[i:i + 2]
            if len(pair) == 1:
                pair += "X"
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                decrypted_text += matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:
                decrypted_text += matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
            else:
                decrypted_text += matrix[row1][col2] + matrix[row2][col1]

        if len(decrypted_text) < 2:
            return decrypted_text

        banro = ""
        for i in range(0, len(decrypted_text) - 2, 2):
            if decrypted_text[i + 1] == "X" and decrypted_text[i] == decrypted_text[i + 2]:
                banro += decrypted_text[i]
            else:
                banro += decrypted_text[i] + decrypted_text[i + 1]

        if decrypted_text[-1] == "X":
            banro += decrypted_text[-2]
        else:
            banro += decrypted_text[-2]
            banro += decrypted_text[-1]
        return banro
