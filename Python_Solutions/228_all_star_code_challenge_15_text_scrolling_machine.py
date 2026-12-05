def rotate(str_):
    return [str_[i+1:] + str_[0:i+1] for i in range(len(str_))]


# print(rotate("Hello"))
# print(rotate(" "))
# print(rotate(""))
# print(rotate("123"))
