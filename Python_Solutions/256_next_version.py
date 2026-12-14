def next_version(version):
    nums = [int(num) for num in version.split(".")]

    nums[-1] += 1
    
    for i in range(len(nums) - 1, -0, -1):
        if nums[i] > 9:
            nums[i] = 0
            nums[i-1] += 1
        else:
            break

    return ".".join(str(num) for num in nums)


# print(next_version("1.2.3"))
# print(next_version("0.9.9"))
# print(next_version("1"))
# print(next_version("1.2.3.4.5.6.7.8"))
# print(next_version("9.9"))
