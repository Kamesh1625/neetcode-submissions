class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count_dict = {}
        t_count_dict = {}

        if len(s) != len(t):
            return False

        for s_char in s:
            s_count_dict[s_char] = s_count_dict.get(s_char, 0) + 1

        for t_char in t:
            t_count_dict[t_char] = t_count_dict.get(t_char, 0) + 1

        if s_count_dict == t_count_dict:
            return True
        else:
            return False