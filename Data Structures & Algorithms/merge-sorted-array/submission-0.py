class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        nums1[m:m+n]= nums2
        s= 0
        e= len(nums1)-1
        self.merge_sort(nums1, s, e)

    def merge_sort(self, arr, s, e):

        if e - s + 1 <= 1:
            return arr

        m= (s+e)//2
        self.merge_sort(arr, s, m)
        self.merge_sort(arr, m+1, e)
        self.merge_process(arr,s,m,e)


    def merge_process(self, arr,s,m,e):
        L= arr[s:m+1]
        R= arr[m+1: e+1]
        
        i=0
        j=0
        k=s

        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # One of the halfs will have elements remaining
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1



