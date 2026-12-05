data = open("marvell-9230-v24j.bin","rb").read()
off = 0x5A9D4 + (0x30054EB0 - 0x30054E64)   # 0x5AA20
print(hex(off), data[off:off+32].hex())
print("end region:", data[off+0x3B0-16:off+0x3B0].hex())

lit = bytes.fromhex("b04e0530")
i = data.find(lit)
while i != -1:
    print("literal at", hex(i)); i = data.find(lit, i+1)
