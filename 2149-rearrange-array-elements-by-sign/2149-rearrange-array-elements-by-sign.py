class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        positive=[]
        negative=[]
        for i in range(len(nums)):
            if nums[i]>=0:
                positive.append(nums[i])
            else:
                negative.append(nums[i])
        j = 0
        k =0
        for i in range(len(nums)):
            if i%2==0:
                nums[i] = positive[j]
                j+=1
            else:
                nums[i] = negative[k]
                k+=1
        return nums
        