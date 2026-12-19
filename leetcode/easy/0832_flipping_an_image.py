class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        m=[]
        for i in image:
            j=i[::-1]
            for k in range(len(j)):
                if j[k]==0:
                    j[k]=1
                else:
                    j[k]=0
            m.append(j)
        return m
# Time O(n^2) for an n x n image (every cell must be touched), space O(n^2) for the new image.
# Better: same time; shorter with 1 - x in a comprehension, or O(1) extra space with two pointers (in place).
