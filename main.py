entry = (
    "Sorry I'm late — my toddler hid my keys in his toy oven, "
    "then charged me one biscuit to reopen his restaurant."
)
print(entry.strip())
try:
    with open("/output/entry.txt", "w") as fh:
        fh.write(entry)
except OSError:
    pass
