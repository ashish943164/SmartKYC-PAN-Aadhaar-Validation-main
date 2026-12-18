import bcrypt

hashed = "$2b$10$aTdvtkOadKHMNjT5brkqmeOLF8CKLdYinhmzHd.XN9omRNklr2hva"

print(bcrypt.checkpw(
    b"ADMIN",
    hashed.encode()
))