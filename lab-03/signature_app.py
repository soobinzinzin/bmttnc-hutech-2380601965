import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.signature import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_rsa_gen_keys.clicked.connect(lambda: self.call_api_gen_keys("rsa"))
        self.ui.btn_rsa_sign.clicked.connect(
            lambda: self.call_api_sign("rsa", self.ui.txt_rsa_sign)
        )
        self.ui.btn_rsa_verify.clicked.connect(
            lambda: self.call_api_verify("rsa", self.ui.txt_rsa_sign)
        )
        self.ui.btn_ecc_gen_keys.clicked.connect(lambda: self.call_api_gen_keys("ecc"))
        self.ui.btn_ecc_sign.clicked.connect(
            lambda: self.call_api_sign("ecc", self.ui.txt_ecc_sign)
        )
        self.ui.btn_ecc_verify.clicked.connect(
            lambda: self.call_api_verify("ecc", self.ui.txt_ecc_sign)
        )

    def _show_info(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def call_api_gen_keys(self, algo):
        url = f"http://127.0.0.1:5000/api/{algo}/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                self._show_info(data["message"])
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_sign(self, algo, signature_widget):
        url = f"http://127.0.0.1:5000/api/{algo}/sign"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                signature_widget.setText(data["signature"])
                self._show_info("Signed Successfully")
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_verify(self, algo, signature_widget):
        url = f"http://127.0.0.1:5000/api/{algo}/verify"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": signature_widget.toPlainText(),
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                if data["is_verified"]:
                    self._show_info("Verified Successfully")
                else:
                    self._show_info("Verified Fail")
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
