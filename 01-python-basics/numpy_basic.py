import numpy as np

# 创建数组
arr = np.array([10, 20, 30, 40, 50])
'''
arr2 = np.array([[1,2],
                 [3,4]])
arr3 = np.zeros((2,3))
print(arr3 )

arr4 = np.ones((4,8))
print(arr4)

arr5 = np.arange(1,11)
print(arr5)

arr6 = np.arange(1,11,0.5)
print(arr6)

# 输出数组
print("数组：", arr)

# 计算平均值
print("平均值：", np.mean(arr))

# 计算标准差
print("标准差：", np.std(arr))

arr1 = np.array([[1,2,3]
                ,[4,5,6]
                ,[7,8,9]])
print(arr1.shape)
'''
# 练习一
arr1 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
'''
print("数组：\n", arr1)
print("形状：", arr1.shape)  # (3, 3)
print("维度：", arr1.ndim)   # 2

# 练习二
scores = np.array([78, 85, 92, 66, 89])
print("平均成绩：", np.mean(scores))
print("最高成绩：", np.max(scores))
print("最低成绩：", np.min(scores))
print("中位数：", np.median(scores))
print("标准差：", np.std(scores))

print(arr1[0,0])
print(arr1[1,:])
print(arr1[:,1])
'''
print(arr1[1:2,0:3])