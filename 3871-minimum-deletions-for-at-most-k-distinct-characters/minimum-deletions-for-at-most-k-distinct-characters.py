from collections import Counter


class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freqs = sorted(Counter(s).values())
        extra = len(freqs) - k
        if extra <= 0:
            return 0
        return sum(freqs[:extra])