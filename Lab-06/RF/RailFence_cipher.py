import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.RaFe import Ui_MainWindow
import requests

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.Btn_Encrypt.clicked.connect(self.encrypt)
        self.ui.Btn_Decrypt.clicked.connect(self.decrypt)
    def call_api_encrypt(self, plaintext, key):
        url = "http://127.0.0.1:5000/railfence/encrypt"
        data = {"inputPlainText": plaintext, "inputKeyPlain": str(key)}
        response = requests.post(url, data=data)
        if response.status_code == 200:
            # Parse the response: "text: ...<br/>key: ...<br/>encrypted text: ..."
            text = response.text
            start = text.find("encrypted text: ")
            if start != -1:
                return text[start + len("encrypted text: "):]
            else:
                return "Error: Unexpected response format"
        else:
            return "Error: " + response.text    

    def call_api_decrypt(self, ciphertext, key):
        url = "http://127.0.0.1:5000/railfence/decrypt"
        data = {"inputCipherText": ciphertext, "inputKeyCipher": str(key)}
        response = requests.post(url, data=data)
        if response.status_code == 200:
            # Parse the response: "text: ...<br/>key: ...<br/>decrypted text: ..."
            text = response.text
            start = text.find("decrypted text: ")
            if start != -1:
                return text[start + len("decrypted text: "):]
            else:
                return "Error: Unexpected response format"
        else:
            return "Error: " + response.text
        
    def encrypt(self):
        try:
            plain_text = self.ui.txt_plain.toPlainText()
            key = int(self.ui.txt_keyP.toPlainText())
            encrypted = self.call_api_encrypt(plain_text, key)
            self.ui.txt_cipher.setPlainText(encrypted)
        except ValueError:
            self.ui.txt_cipher.setPlainText("Error: Key must be an integer")
        
    def decrypt(self):
        try:
            cipher_text = self.ui.txt_cipher.toPlainText()
            key = int(self.ui.txt_keyC.toPlainText())
            decrypted = self.call_api_decrypt(cipher_text, key)
            self.ui.txt_plain.setPlainText(decrypted)
        except ValueError:
            self.ui.txt_plain.setPlainText("Error: Key must be an integer")
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())