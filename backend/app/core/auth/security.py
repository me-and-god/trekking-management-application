
from pwdlib import PasswordHash
Hasher = PasswordHash.recommended()


# hash password
def hash_password(password: str) -> str:
    return Hasher.hash(password=password)


# verify password
def verify_password(plain_pass: str, hashed_pass:str) -> bool:
    return Hasher.verify(password=plain_pass, hash=hashed_pass)


