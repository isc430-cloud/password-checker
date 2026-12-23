import hashlib
import urllib.request

def hash_password(password):
    password = password.encode()
    store = hashlib.sha1(password).hexdigest()
    store  = store.upper()
    return store  


def check_breach(password):
    full_hash = hash_password(password)
    prefix = full_hash[:5]
    suffix = full_hash[5:]
    url = "https://api.pwnedpasswords.com/range/" + prefix
    response = urllib.request.urlopen(url)
    text = response.read().decode()
    for line in text.splitlines():

        name, number = line.split(":")
        if name == suffix:

            return number 
    return 0 

# print (check_breach("password"))
# print(check_breach("cat"))
# print(check_breach("make up something long and random here"))


