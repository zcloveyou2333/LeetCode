# -*- coding: utf-8 -*-
"""
LeetCode 207. 课程表

题目链接: https://leetcode.cn/problems/course-schedule/

难度: 中等
标签: 深度优先搜索, 广度优先搜索, 图, 拓扑排序

题目描述:
你这个学期必须选修 numCourses 门课程，记为 0 到 numCourses - 1 。

在选修某些课程之前需要一些先修课程。 先修课程按数组 prerequisites 给出，其中 prerequisites[i] = [ai, bi] ，表示如果要学习课程 ai 则 必须 先学习课程 bi 。

例如，先修课程对 [0, 1] 表示：想要学习课程 0 ，你需要先完成课程 1 。
请你判断是否可能完成所有课程的学习？如果可以，返回 true ；否则，返回 false 。

示例 1:
输入: numCourses = 2, prerequisites = [[1,0]]
输出: true
解释: 总共有 2 门课程。学习课程 1 之前，你需要完成课程 0 。这是可能的。

示例 2:
输入: numCourses = 2, prerequisites = [[1,0],[0,1]]
输出: false
解释: 总共有 2 门课程。学习课程 1 之前，你需要完成课程 0 ；并且学习课程 0 之前，你还应先完成课程 1 。这是不可能的。

提示:
- 1 <= numCourses <= 10^5
- 0 <= prerequisites.length <= 5000
- prerequisites[i].length == 2
- 0 <= ai, bi < numCourses
- prerequisites[i] 中的所有课程对 互不相同

核心思想:
拓扑排序：判断有向图是否有环。
方法1: BFS - 计算入度，从入度为0的节点开始
方法2: DFS - 检测是否有环（三种状态：未访问、访问中、已访问）
时间复杂度: O(V + E)
空间复杂度: O(V + E)
"""


class Solution:
    def canFinish(self, numCourses, prerequisites):
        """
        BFS拓扑排序
        """
        from collections import deque, defaultdict
        
        # 构建邻接表和入度数组
        graph = defaultdict(list)
        indegree = [0] * numCourses
        
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1
        
        # 将所有入度为0的节点加入队列
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        count = 0
        
        while queue:
            node = queue.popleft()
            count += 1
            
            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        
        return count == numCourses
    
    def canFinishDFS(self, numCourses, prerequisites):
        """
        DFS检测环
        """
        from collections import defaultdict
        
        graph = defaultdict(list)
        for course, prereq in prerequisites:
            graph[prereq].append(course)
        
        # 0: 未访问, 1: 访问中, 2: 已访问
        state = [0] * numCourses
        
        def has_cycle(node):
            if state[node] == 1:  # 访问中，说明有环
                return True
            if state[node] == 2:  # 已访问，无环
                return False
            
            state[node] = 1  # 标记为访问中
            for neighbor in graph[node]:
                if has_cycle(neighbor):
                    return True
            state[node] = 2  # 标记为已访问
            return False
        
        for i in range(numCourses):
            if state[i] == 0 and has_cycle(i):
                return False
        
        return True


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    numCourses1, prerequisites1 = 2, [[1, 0]]
    print(f"输入: numCourses = {numCourses1}, prerequisites = {prerequisites1}")
    result1 = solution.canFinish(numCourses1, prerequisites1)
    print(f"输出: {result1}")  # True
    
    # 测试用例 2
    numCourses2, prerequisites2 = 2, [[1, 0], [0, 1]]
    print(f"\n输入: numCourses = {numCourses2}, prerequisites = {prerequisites2}")
    result2 = solution.canFinish(numCourses2, prerequisites2)
    print(f"输出: {result2}")  # False
