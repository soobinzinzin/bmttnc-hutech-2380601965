import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.transposition import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def _call_api(self, url, payload, output_widget, response_key, success_text):
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                output_widget.setText(data[response_key])

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText(success_text)
                msg.exec_()
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_encrypt(self):
        self._call_api(
            "http://127.0.0.1:5000/api/transposition/encrypt",
            {
                "plain_text": self.ui.txt_plain_text.toPlainText(),
                "key": self.ui.txt_key.text(),
            },
            self.ui.txt_cipher_text,
            "encrypted_text",
            "Encrypted Successfully",
        )

    def call_api_decrypt(self):
        self._call_api(
            "http://127.0.0.1:5000/api/transposition/decrypt",
            {
                "cipher_text": self.ui.txt_cipher_text.toPlainText(),
                "key": self.ui.txt_key.text(),
            },
            self.ui.txt_plain_text,
            "decrypted_text",
            "Decrypted Successfully",
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
