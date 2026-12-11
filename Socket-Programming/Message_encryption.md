## Encryption in Python

In Socket programming, Server and clients can communicate using \
TCP and UDP protocols. But without encryption the sent message \
can be seen in the unprotected channel.

So to avoid this problem we need to use Encryption, For that i \
have used the Fernet library in Python which is an Symmetric \
encryption method. 

I have first created a key using the function **Fernet.generate_key()**\
Then i have copied and saved it for future use then i came back \
the main code and started initialising the Fernet object using the\
generated key with the command **Fernet(key)** and this is the start.

```
from cryptography.fernet import Fernet

key=b"Q7mX2pL9vR4kT8nW3cY6aB1dF5hJ0sGzE2uI9oPqVxA="

fnt =Fernet(key)
```

The above code will make the encryption and decryption to work\
also i have used two important functions here to make it happen\
that is `.encrypt(data)` ,`.decrypt(data)` here data mean the\
message you want to send, but here you need to remember one point\
before using the `.encrypt()` we need to convert the data into\
bytes from strings by using the function `.encode()` which \
convert the strings to bytes which the system can process.
```
from cryptography.fernet import Fernet

key=b"Q7mX2pL9vR4kT8nW3cY6aB1dF5hJ0sGzE2uI9oPqVxA="

fnt =Fernet(key)

ori_message = "Hello how are you"

enc_message = fnt.encrypt(ori_message.encode())

print(enc_message)
```

Output:

```
b'gAAAAABrHEcVGU0IxWA-0rCraYnVJ3xbpQf9CJo-6jj0s0FzaZI1h9hKCn-qHUQEMjGiD2odF07qOmpyqRRfKXla__aMqo9n8U2gLObSHc_1o9ZIHkFc1sk='
```
 here the **b''** mean that still the data is in the form of bytes.

 Now for Decryption we need to use the function `.decrypt(data)`\
 and after using this function we get the outcome as bytes we can\
 convert this bytes to strings using `.decode()`

The final code can be
```
from cryptography.fernet import Fernet

key=b"Q7mX2pL9vR4kT8nW3cY6aB1dF5hJ0sGzE2uI9oPqVxA="

fnt =Fernet(key)

ori_message = "Hello how are you"

enc_message = fnt.encrypt(ori_message.encode())

print(enc_message)

dyp_message = fnt.decrypt(enc_message)

print(dyp_message.decode())
```
Output:

```
b'gAAAAABrHEkbxQWSfB58jwU4kEXGtbhGjAkvDxget9HtuaBPny3A7APgxjr8_9EaZYdaIK7vQJueqhl-QU4Ku5vnsd5nA2OzAsfQJl9nTMc-UJZOmYxlxCc='
Hello how are you
```



















