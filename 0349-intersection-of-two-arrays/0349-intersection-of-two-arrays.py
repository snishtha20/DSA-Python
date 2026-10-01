class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        element = set()
        set_nums2 =set(nums2)
        for i in range(len(nums1)):
            if nums1[i] in set_nums2:
                element.add(nums1[i])
        return list(element)