# -*- coding: utf-8 -*-
"""
LeetCode 039. 组合总和

题目链接: https://leetcode.cn/problems/combination-sum/

难度: 中等
标签: 数组, 回溯

题目描述:
给你一个 无重复元素 的整数数组 candidates 和一个目标整数 target ，找出 candidates 中可以使数字和为目标数 target 的 所有 不同组合 ，并以列表形式返回。你可以按 任意顺序 返回这些组合。

candidates 中的 同一个 数字可以 无限制重复被选取 。如果至少一个数字的被选数量不同，则两种组合是不同的。

对于给定的输入，保证和为 target 的不同组合数少于 150 个。

示例 1:
输入: candidates = [2,3,6,7], target = 7
输出: [[2,2,3],[7]]
解释:
2 和 3 可以形成一组候选，2 + 2 + 3 = 7 。注意 2 可以使用多次。
7 也是一个候选， 7 = 7 。
仅有这两种组合。

示例 2:
输入: candidates = [2,3,5], target = 8
输出: [[2,2,2,2],[2,3,3],[3,5]]

示例 3:
输入: candidates = [2], target = 1
输出: []

提示:
- 1 <= candidates.length <= 30
- 2 <= candidates[i] <= 40
- candidates 的所有元素 互不相同
- 1 <= target <= 40

核心思想:
回溯 + 剪枝：可以重复选择，所以从当前位置开始继续选择（而不是从下一个位置）。
剪枝：如果当前和已经大于target，直接返回。
时间复杂度: O(2^n)
空间复杂度: O(target)
"""


class Solution:
    def combinationSum(self, candidates, target):
        """
        回溯算法
        """
        result = []
        
        def backtrack(start, path, current_sum):
            # 终止条件
            if current_sum == target:
                result.append(path[:])
                return
            
            if current_sum > target:
                return
            
            for i in range(start, len(candidates)):
                # 选择
                path.append(candidates[i])
                # 递归：从i开始（可以重复选择）
                backtrack(i, path, current_sum + candidates[i])
                # 撤销
                path.pop()
        
        backtrack(0, [], 0)
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    candidates1 = [2, 3, 6, 7]
    target1 = 7
    print(f"输入: candidates = {candidates1}, target = {target1}")
    result1 = solution.combinationSum(candidates1, target1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    candidates2 = [2, 3, 5]
    target2 = 8
    print(f"\n输入: candidates = {candidates2}, target = {target2}")
    result2 = solution.combinationSum(candidates2, target2)
    print(f"输出: {result2}")
