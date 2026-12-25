line = "Sorry I'm late — my toddler hid my keys in his toy oven, then charged me one biscuit to reopen his restaurant."
print(line)
try:
    open("/output/entry.txt", "w").write(line)
except OSError:
    pass
