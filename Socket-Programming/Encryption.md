## Encryption 
Encryption is the process of converting readable information (plaintext)\
into an unreadable format (ciphertext) using an algorithm and a key.\
The purpose is to prevent unauthorized people from understanding your data.

## Types of Encryptions
There are two main types of encryption, they are
1. Symmetric
2. Asymmetric 

other types of encryption include Hashing and Hybrid encryption\
Technically, Hashing is not a type of encryption method but it \
is a cryptographic technique.

Where as Hybrid encryption is a technique that combines both \
symmetric and asymmetric encryption to provide more secure and\
efficient communication.

## 1. Symmetric Encryption
In this type of method we use the same secret key for both encryption \
and decryption. In simple terms it means we use the same key to lock \
and open a box.

### Working

1. Sender has plaintext.
2. Sender encrypts it using a secret key.
3. Ciphertext is transmitted.
4. Sender sends his secret key.
5. Receiver uses the same secret key.
6. Receiver decrypts the message.

### Types of Symmetric encryption

1. AES  - Advanced Encryption Standard
2. DES  - Data Encryption Standard
3. 3DES - Triple DES (Enhanced version of DES)
4. ChaCha20 - Modern method

## 2. Asymmetric encryption

Asymmetric encryption uses two mathematically related keys:
1. Public key: Can be shared with anyone.
2. Private key: Must be kept secret.

Everyone can get to access ones public key but not their private key

Think of it like a mail box, Anyone can drop a letter using the public\
opening but only the owner can open the box and read the letter.

### Working 
The main advantage of this method is that, when you encrypt using the\
the public key you can only decrypt using the private key making it\
much secure than Symmetric encryption 

### Types of Asymmetric encryption

1. RSA - Encryption and digital signatures
2. ECC - Public-key cryptography using elliptic curves


## Difference between Symmetric and Asymmetric Encryption

| Feature	| Symmetric Encryption	| Asymmetric Encryption |
| --- |---|---|
|Keys used | Uses a single key | Uses two keys|
|Key types | Same key for encryption and decryption	| Public key and private key|
|Speed | Faster| Slower|
|Security	| Key must be shared securely	| Private key is never shared|
|Key management | Difficult when many users are involved | Easier to manage public keys|
|Performance | Requires less computational power | Requires more computational power|
|Main purpose	|Encrypting large amounts of data	|Secure key exchange, authentication and digital signatures|
|Examples	| AES, DES, 3DES, ChaCha20 | RSA, ECC, ElGamal
