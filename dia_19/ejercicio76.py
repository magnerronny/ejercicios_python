'''
Question
Please write a program to compress and decompress the string "hello world!hello world!hello world!hello world!".

Hints
Use zlib.compress() and zlib.decompress() to compress and decompress a string.
'''
import zlib
text = "hello world!hello world!hello world!hello world!"
text = bytes(text, 'utf-8')
data = zlib.compress(text)
print(data)
print(zlib.decompress(data))