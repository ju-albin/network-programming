import re

mtxt = "jox r.nohre@jth.hj.se, bjox@se, adam@example.com, jox@jox@jox.com."

# TASK 1
patternTask1 = r"\w+(?:\.\w+)*@\w+(?:\.\w+)+"
# \w+(?:\.\w+)*@ = Minst ett word character följt av 0-N .nohre liknande kombinationer och en @
# \w+(?:\.\w+)+ = Minst ett word character följt av minst en .com liknande kombination
print(re.findall(patternTask1, mtxt))


# TASK 2



# TASK 3