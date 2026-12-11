import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.playfair import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_create_matrix.clicked.connect(self.call_api_create_matrix)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def _post_api(self, url, payload, on_success):
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                on_success(response.json())
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def _show_info(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def call_api_create_matrix(self):
        def handle(data):
            matrix_text = "\n".join(" ".join(row) for row in data["playfair_matrix"])
            self.ui.txt_matrix.setText(matrix_text)
            self._show_info("Matrix Created Successfully")

        self._post_api(
            "http://127.0.0.1:5000/api/playfair/creatematrix",
            {"key": self.ui.txt_key.text()},
            handle,
        )

    def call_api_encrypt(self):
        def handle(data):
            self.ui.txt_cipher_text.setText(data["encrypted_text"])
            self._show_info("Encrypted Successfully")

        self._post_api(
            "http://127.0.0.1:5000/api/playfair/encrypt",
            {
                "plain_text": self.ui.txt_plain_text.toPlainText(),
                "key": self.ui.txt_key.text(),
            },
            handle,
        )

    def call_api_decrypt(self):
        def handle(data):
            self.ui.txt_plain_text.setText(data["decrypted_text"])
            self._show_info("Decrypted Successfully")

        self._post_api(
            "http://127.0.0.1:5000/api/playfair/decrypt",
            {
                "cipher_text": self.ui.txt_cipher_text.toPlainText(),
                "key": self.ui.txt_key.text(),
            },
            handle,
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
