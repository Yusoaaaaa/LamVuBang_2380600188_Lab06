from flask import Flask, request, jsonify

from cipher.RailFence import RailFence_cipher

app = Flask(__name__)

 
railFence_cipher = RailFence_cipher()

@app.route('/railfence/encrypt', methods=['POST'])
def railfence_encrypt():
    # Attempt to get data from form or json
    plain_text = request.form.get('inputPlainText')
    key_str = request.form.get('inputKeyPlain')
    
    if plain_text is None or key_str is None:
        return "Error: Missing inputPlainText or inputKeyPlain", 400
        
    key = int(key_str)
    encrypted_text = railFence_cipher.RailFence_encrypt(plain_text, key)
    # The UI expects a response containing "encrypted text: "
    return f"text: {plain_text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"

@app.route('/railfence/decrypt', methods=['POST'])
def railfence_decrypt():
    # Attempt to get data from form or json
    cipher_text = request.form.get('inputCipherText')
    key_str = request.form.get('inputKeyCipher')
    
    if cipher_text is None or key_str is None:
        return "Error: Missing inputCipherText or inputKeyCipher", 400
        
    key = int(key_str)
    decrypted_text = railFence_cipher.RailFence_decrypt(cipher_text, key)
    # The UI expects a response containing "decrypted text: "
    return f"text: {cipher_text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"

if __name__ == '__main__':
    app.run(debug=True)
