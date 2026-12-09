def str_to_hash(st):
    return {key: int(value) for key, value in [part.split("=") for part in st.split(", ")]} if st else {}


# print(str_to_hash("a=1, b=2, c=3, d=4"))
# print(str_to_hash(""))
