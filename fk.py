weights = [10,20,30,35]
values = [4,7,9,10]

capacity = 12
res = 0
for pair in sorted(zip(weights,values),key =lambda x:x[1]/x[0],reverse=True):
    if capacity<=0:
        break
    if capacity < pair[0]:
        res += int(capacity * (pair[1]/pair[0]))
        capacity = 0
    elif pair[0] <= capacity:
        res+=pair[1]
        capacity-=pair[0]
    
print(res)
