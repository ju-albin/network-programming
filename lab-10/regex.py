import re

mtxt = "jox r.nohre@jth.hj.se, bjox@se, adam@example.com, jox@jox@jox.com."

# TASK 1
patternTask1 = r"\w+(?:\.\w+)*@\w+(?:\.\w+)+"
# \w+(?:\.\w+)*@ = Minst ett word character följt av 0-N .nohre liknande kombinationer och en @
# \w+(?:\.\w+)+ = Minst ett word character följt av minst en .com liknande kombination
print(re.findall(patternTask1, mtxt))


# TASK 2
patternTask2 = r"(?<![@\w])(\w+(?:\.\w+)*@\w+(?:\.\w+)+)"
# (?<![@\w]) = Kolla att tecknet före inte är @ eller \w
# (...) = Fångande grupp runt hela e-posten
# \w+(?:\.\w+)* = word character följt av 0-N st .nohre liknande kombinationer
# @\w+(?:\.\w+)+ = @ följt av word character och minst en . och word character ( .com )
print(re.findall(patternTask2, mtxt))


# TASK 3
# Ska ge: 10.30, 11:00, 14:30, 15:00, 20.00, 03:40, 04:05
patternTask3 = (r'<td class="svtTablaTime">\s*(\d+\.\d+)\s*</td>'
                # <td class="svtTablaTime">\s* = matcha start taggen exakt följt av att hoppa över whitespaces
                # (\d+\.\d+)\s*</td> = Fångande grupp som fångar klockslag följt av att hoppa över whitespaces och closing tag
                r'.*?<h4[^>]*>\s*(.*?)\s*</h4>'
                # .*?<h4[^>]*> = Lat repetition av valfria tecken tills vi hittar starttag 
                # \s*(.*?)\s*</h4> = Lat fångande grupp omgiven av whitespaces tills vi hittar closing tag
                r'.*?<p[^>]*>\s*(.*?)\s*</p>')
                # .*?<p[^>]*> = Lat repetition av valfria tecken tills vi hittar starttag
                # \s*(.*?)\s*</p> = Lat fångande grupp omgiven av whitespaces tills vi hittar closing tag

with open("tabla.html", encoding="utf-8") as f:
  html = f.read()

for tid,titel,beskrivning in re.findall(patternTask3, html, re.DOTALL):
    if titel == "Simpsons":
        print(f"{tid} | {titel}")
        print(beskrivning)
        print(" - " * 40)
