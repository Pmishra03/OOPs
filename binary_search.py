class Solution:
    def segregateElements(self, arr, n):

        Swap = 0
        for i in range(n):
            if arr[i] >=0:
                arr[Swap], arr[i]=arr[i+1], arr[Swap]
                Swap +=1
            return arr
            
                

arr = [2, -5, 3, -8, -6, 1, -9]
print("Array after swapping")
n = len(arr)
result = Solution.segregateElements(arr, n)
print(result)         