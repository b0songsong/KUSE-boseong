from pwn import *

context.log_level = 'debug'
context.arch = 'amd64'

r = remote("127.0.0.1", 8080)

r.sendline(b'Hi')

r.interactive()
