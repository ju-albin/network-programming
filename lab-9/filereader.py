import math
import random
import zlib

def textToByteArray(txt, encoding="ASCII"):
    try:
        converted = bytearray(txt, encoding)
    except Exception as e:
        print(e, "\n")
        return

    print(f"Före: {txt} (längd {len(txt)})")
    print(f"Efter ({encoding}): {converted} (längd {len(converted)} bytes)")
    print("Värden:", list(converted))
    print()



# 9.1 Teckenkodning
textToByteArray("ABC abc")
textToByteArray("ÅÄÖ")
textToByteArray("ÅÄÖ", "LATIN-1")
textToByteArray("ÅÄÖ", "utf-8")



# 9.2.1
with open("exempeltext.txt", "r", encoding="LATIN-1") as f:
    txt = f.read()

byteArr = bytearray(txt, "utf-8")
print(f"Antal tecken i txt: {len(txt)}")
print(f"Antal tecken i byteArr (UTF-8): {len(byteArr)}")