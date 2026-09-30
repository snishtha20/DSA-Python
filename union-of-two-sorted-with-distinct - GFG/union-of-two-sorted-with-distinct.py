class Solution:
    def findUnion(self,a,b):
        # code here 
        elements = [] 
        i = 0
        j = 0
        while i<len(a) and j<len(b):
            if a[i] == b[j]:
                elements.append(a[i])
                i+=1
                j+=1
            elif a[i]<b[j]:
                elements.append(a[i])
                i+=1
            else:
                elements.append(b[j])
                j+=1
        while i<len(a):
            elements.append(a[i])
            i+=1
        while j<len(b):
            elements.append(b[j])
            j+=1
        return elements        
        