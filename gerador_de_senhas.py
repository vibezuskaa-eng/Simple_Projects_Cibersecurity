import secrets
import string 
senha = ()
n1 =  int(input("Quantas algarismos vc quer na senha?:      "))
key = (string.ascii_lowercase+  string.ascii_uppercase+ string.digits+ string.punctuation)
pin = "".join(secrets.choice(key)for _ in range(1, n1 + 1, 1))
print(pin)


