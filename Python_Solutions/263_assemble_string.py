def assemble(arr):
    result = []

    if arr:
        for i in range(len(arr[0])):
            for j in range(len(arr)):
                if arr[j][i] != "*":
                    result.append(arr[j][i])
                    break
            if len(result) < i + 1:
                result.append("#")

    return "".join(result)


# print(assemble(['H*llo, W*rld!', 'Hel*o, *or*d!', '*ello* World*']))
# print(assemble(['.** . ." ."" ! ! .', '. . . ." **" ! * .', '* . .*.* ."" * ! .', '. . .*." .**** ! .', '**. * .* .*" ! ! .']))
# print(assemble(['. . . .', '. . . .', '. . . .', '. . . .', '. . . .']))
# print(assemble(['12***6789', '**3456789', '12345**8*', '***456**9', '1*3*5*7*9', '*2*456789']))
# print(assemble(['******', '******', '******', '******']))
# print(assemble(['*#*#*#*#*#*#*#*', '*#*#*#*#*#*#*#*', '*#*#*#*#*#*#*#*', '*#*#*#*#*#*#*#*']))
# print(assemble([]))
