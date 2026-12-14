def calculate_string(st):
    allowed_symbols = "0123456789+-*/."

    return str(round(eval("".join(s for s in st if s in allowed_symbols))))


# print(calculate_string(";$%§fsdfsd235??df/sdfgf5gh.000kk0000"))
# print(calculate_string("sdfsd23454sdf*2342"))
# print(calculate_string("fsdfsd235???34.4554s4234df-sdfgf2g3h4j442"))
# print(calculate_string("fsdfsd234.4554s4234df+sf234442"))
# print(calculate_string("a1a2b3c.c0c/a1a0b.cc00c"))
