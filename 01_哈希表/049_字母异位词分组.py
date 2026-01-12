# -*- coding: utf-8 -*-
"""
LeetCode 049. 字母异位词分组

题目链接: https://leetcode.cn/problems/group-anagrams/

难度: 中等
标签: 数组, 哈希表, 字符串, 排序

题目描述:
给你一个字符串数组，请你将 字母异位词 组合在一起。可以按任意顺序返回结果列表。

字母异位词 是由重新排列源单词的字母得到的一个新单词，所有源单词中的字母通常恰好只用一次。

示例 1:
输入: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
输出: [["bat"],["nat","tan"],["ate","eat","tea"]]

示例 2:
输入: strs = [""]
输出: [[""]]

示例 3:
输入: strs = ["a"]
输出: [["a"]]

提示:
- 1 <= strs.length <= 10^4
- 0 <= strs[i].length <= 100
- strs[i] 仅包含小写字母

核心思想:
1. 将每个字符串排序后作为key，相同key的字符串归为一组
2. 或者使用字符计数作为key
时间复杂度: O(n*k*log(k))，n是字符串数量，k是字符串最大长度
空间复杂度: O(n*k)
"""


class Solution:
    def groupAnagrams(self, strs):
        """
        排序作为key的方法
        """
        from collections import defaultdict
        # groups = defaultdict(list)
        
        # for s in strs:
        #     # 将字符串排序后作为key
        #     key = ''.join(sorted(s))
        #     groups[key].append(s)
        
        # return list(groups.values())
        mp = defaultdict(list)

        for str in strs:
            key = "".join(sorted(str))
            mp[key].append(str)
        return list(mp.values())
    
    def groupAnagrams2(self, strs):
        """
        字符计数作为key的方法
        """
        from collections import defaultdict
        groups = defaultdict(list)
        
        for s in strs:
            # 使用字符计数作为key
            count = [0] * 26
            for char in s:
                count[ord(char) - ord('a')] += 1
            key = tuple(count)
            groups[key].append(s)
        
        return list(groups.values())


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(f"输入: {strs1}")
    result1 = solution.groupAnagrams(strs1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    strs2 = [""]
    print(f"\n输入: {strs2}")
    result2 = solution.groupAnagrams(strs2)
    print(f"输出: {result2}")
    
    # 测试用例 3
    strs3 = ["a"]
    print(f"\n输入: {strs3}")
    result3 = solution.groupAnagrams(strs3)
    print(f"输出: {result3}")
