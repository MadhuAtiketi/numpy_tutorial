# list1 = [[1,2,3,4,5],[6,7,8,9,10]]
# list2 = [1,2,3]
# import numpy as np
# arr1 = np.array(list1)
# arr2 = np.array(list2)
# print(arr1)
# print(arr1.size)
import numpy as np
# ones_arr = np.ones((2,3),str)
# zeros_arr = np.zeros((4,5),int)
# print(zeros_arr)
# print(np.linspace(1,9,4))

# list1 = [1,2,3,4,5,6]
# ar1 = np.array(list1)
# print(ar1[-3:])
#1,4

#filtering
# list1 = [35,38,13,14,80,81]
# ar1 = np.array(list1)
# print(np.where(ar1>=18,"Major","Minor"))

# list1 = [3,1,5,2,9,10]
# ar1 = np.array(list1)
# print(f'before : {ar1}')
# ar1.sort(axis=0)
# print(f'before : {ar1}')
# ar1_sorted = np.sort(ar1,axis=0)
# print(f'ar1 is {ar1}')
# print(f'ar1_sorted is {ar1_sorted}')

# list3 = [[1,5,9],[3,2,10]]
# ar3 = np.array(list3)
# ar3.sort(axis=1)
# print(ar3)

# l1 = [1,3,4,10,5]
# ar1 = np.array(l1)
# ar1_sorted_desc = np.sort(ar1,axis=0)[::-1]
# print(ar1_sorted_desc)



# list1 = [[1,2,3],[4,5,6],[7,8,9]]
# a1 = np.array(list1)
# # print(a1[0:1,])
# # print(a1[:,2:])
# print(a1[1:,1:])


# list1 = [1,2,3,4]
# ar1 = np.array(list1)
# print(f'before edit : {ar1}')
# ar1[2] = 9
# print(f'after edit : {ar1}')
#array aggregation

# list1 = [[1,2,3],[4,5,6],[7,8,9]]
# a1 = np.array(list1)
# print(a1)
# print(a1.max())
# print(f'Sum is ::::: {a1.sum(axis=0)}')
# print(f'Sum is ::::: {a1.sum(axis=1)}')
# print(a1[0:1,:])
# print(f'Sum is :: {a1[0:1,:].sum()}')

# list1 = [10,2,13,4]
# a1 = np.array(list1)
# # print(a1.sort())
# # print(a1)
# a1_ascend = np.sort(a1)
# print(a1)
# print(a1_ascend)

# list1 = [[4,2,9],[5,1,10]]
# ar1 = np.array(list1)
# # print(np.sort(ar1,axis=0))
# print(np.sort(ar1,axis=1))

#Array function
# list1 = [[4,2,9],[9,1,10]]
# ar1 = np.array(list1)
# print(ar1)
# print(np.unique(ar1))

#Array function
# list1 = [[4,2,9],[9,1,10]]
# ar1 = np.array(list1)
# list2 = [[1,2,3],[4,5,6]]
# ar2 = np.array(list2)
# print(ar1 * 2)

# list1 = [[1,2],[3,4],[5,6]]
# list2 = [[1,2,3],[7,8,9]]
# ar1 = np.array(list1)
# ar2 = np.array(list2)
# print(ar1+ar2)

# list1 =  [[1,2,3],[4,5,6]]
# list2 =  [[1,2,3]]
# ar1 = np.array(list1)
# ar2 = np.array(list2)
# print(ar1+ar2)
from datetime import datetime
list1 = [i for i in range(1,1000000)]
start_time = datetime.now()
ar1 = np.array(list1)
end_time = datetime.now()
print(f'time taken in array case is {end_time-start_time}')
print(ar1*2)


start_time1 = datetime.now()
final_list = []
for i in list1 :
    final_list.append(i*2)
end_time1 = datetime.now()
print(f"Time taken in list case is {end_time1 - start_time1}")
