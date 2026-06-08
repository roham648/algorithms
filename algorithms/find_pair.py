def find_pair(target, prices=None):
    if prices == None:
        prices = []
    
    answer_list = []
    seen = {}

    for i in range(len(prices)):
        n = prices[i]
        if n < target:
            if (target-n) not in seen:
                answer_list.append(i)
                seen[i] = True
    
    return answer_list


print(find_pair(target=9, prices = [2, 7, 11, 15]))