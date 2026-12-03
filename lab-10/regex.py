import re

mtxt = "jox r.nohre@jth.hj.se, bjox@se, adam@example.com, jox@jox@jox.com."

# TASK 1
patternTask1 = r"[\w]+@\w+(?:\.\w)+"
# [\w]+@ = Minst ett word character följt av ett @
# \w(?:\.\w)+ = Minst 2 delar separerade med punkt
print(re.findall(patternTask1, mtxt))


# TASK 2



# TASK 3