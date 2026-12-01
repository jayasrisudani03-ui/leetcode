class Solution(object):

  def findMedianSortedArrays(self, nums1, nums2):
    """

    :type nums1: List[int]
    :type nums2: List[int]
    :rtype: float
    """
    # Ensure nums1 is the smaller array to keep binary search time complexity to O(log(min(m, n)))
    if len(nums1) > len(nums2):
      nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    low, high = 0, m
    total_half = (m + n + 1) // 2

    while low <= high:
      i = (low + high) // 2  # Partition size in nums1
      j = total_half - i  # Partition size in nums2


      nums1_left = nums1[i - 1] if i > 0 else float("-inf")
      nums1_right = nums1[i] if i < m else float("inf")

      nums2_left = nums2[j - 1] if j > 0 else float("-inf")
      nums2_right = nums2[j] if j < n else float("inf")

      if nums1_left <= nums2_right and nums2_left <= nums1_right:
        if (m + n) % 2 == 1:
          return float(max(nums1_left, nums2_left))
        else:
          return (
              max(nums1_left, nums2_left) + min(nums1_right, nums2_right)
          ) / 2.0


      elif nums1_left > nums2_right:
        high = i - 1
 
      else:
        low = i + 1