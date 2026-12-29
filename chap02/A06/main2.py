# 累積和
def get_cumulative_sum_list(_list: list[int]):
    result: list[int] = []
    total = 0
    for elem in _list:
        total += elem
        result.append(total)
    return result


class CumulativeSum:
    def __init__(self, _list: list[int]):
        self.length = len(_list)
        self.cumulative_sum_list = get_cumulative_sum_list(_list)

    def sum(self, index: int):
        if index == -1:
            return 0
        return self.cumulative_sum_list[index]

    def range_sum(self, left_index: int, right_index: int):
        if left_index < 0 or self.length <= right_index or right_index < left_index:
            raise
        return self.sum(right_index) - self.sum(left_index - 1)


N, Q = map(int, input().split())
A = list(map(int, input().split()))

cumulative_sum = CumulativeSum(A)
for _ in range(Q):
    l, r = map(int, input().split())
    l -= 1
    r -= 1
    print(cumulative_sum.range_sum(l, r))
