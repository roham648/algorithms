def uniq_check(a=None):
    if a == None:
        a = []

    uniq_list = []
    seen = {}

    for i in a:
        if i not in seen:
            uniq_list.append(i)
            seen[i] = True
    return uniq_list

print(uniq_check(a=[102, 305, 102, 404, 501, 305, 600, 404]))