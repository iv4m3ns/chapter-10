import sys

shift = int(sys.argv[1])

message = sys.stdin.read()

clean = ""
for c in message.upper():
    if 'A' <= c <= 'Z':
        clean += c

encrypted = ""
for c in clean:
    encrypted += chr((ord(c) - ord('A') + shift) % 26 + ord('A'))

blocks = []
for i in range(0, len(encrypted), 5):
    blocks.append(encrypted[i:i+5])

for i in range(0, len(blocks), 10):
    print(" ".join(blocks[i:i+10]))
