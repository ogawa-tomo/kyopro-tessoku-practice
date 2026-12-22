import sys
from collections import defaultdict

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.to_nodes: list[Node] = []
        self.is_holiday = False

    def __repr__(self) -> str:
        return str(self.i)


# サイクル検出
class CycleDetection:
    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes
        self.history: list[Node] = []
        self.visited: defaultdict[Node, bool] = defaultdict(bool)
        self.finished: defaultdict[Node, bool] = defaultdict(bool)

    def dfs(self, node: Node) -> Node | None:
        self.visited[node] = True
        self.history.append(node)
        for to_node in node.to_nodes:
            if self.finished[to_node]:
                continue
            if self.visited[to_node]:
                # サイクル検出
                self.finished[node] = True
                return to_node

            cycle_start_node = self.dfs(to_node)
            if cycle_start_node is not None:
                self.finished[node] = True
                return cycle_start_node

        self.finished[node] = True
        self.history.pop()

    def get_cycle_starts_with(self, node: Node):
        if self.visited[node] or self.finished[node]:
            return None
        cycle_start_node = self.dfs(node)
        if cycle_start_node is None:
            return None
        cycle: list[Node] = []
        while self.history:
            node = self.history.pop()
            cycle.append(node)
            if node == cycle_start_node:
                break
        self.history.clear()
        cycle.reverse()
        return cycle

    def get_cycle(self):
        for node in self.nodes:
            cycle = self.get_cycle_starts_with(node)
            if cycle is not None:
                return cycle
        return None

    def get_cycles(self):
        cycles: list[list[Node]] = []
        for node in self.nodes:
            cycle = self.get_cycle_starts_with(node)
            if cycle is not None:
                cycles.append(cycle)
        return cycles


# 1つサイクルが見つかったら即座に返す
def get_cycle(nodes: list[Node]):
    cd = CycleDetection(nodes)
    return cd.get_cycle()


# 連結成分ごとにサイクルがあれば返す（1つの連結成分に複数のサイクルがあるとき、すべてを返す保証はない）
def get_cycles(nodes: list[Node]):
    cd = CycleDetection(nodes)
    return cd.get_cycles()


T = int(input())

for _ in range(T):
    N, M = map(int, input().split())

    uv_list: list[tuple[int, int]] = []
    for _ in range(M):
        u, v = map(int, input().split())
        uv_list.append((u, v))
    W = int(input())
    S: list[str] = []
    for _ in range(N):
        s = input()
        S.append(s)

    all_cities = [Node(i) for i in range(N * W)]

    cities_by_num: defaultdict[int, list[Node]] = defaultdict(list)
    for i in range(N * W):
        city = all_cities[i]
        city_num = i // W
        cities_by_num[city_num].append(city)
        day = i % W
        if S[city_num][day] == "o":
            city.is_holiday = True

    # 今日と明日が休日ならパスがある
    for i in range(N):
        cities = cities_by_num[i]
        for day in range(W):
            city = cities[day]
            next_day_city = cities[(day + 1) % W]
            if city.is_holiday and next_day_city.is_holiday:
                city.to_nodes.append(next_day_city)

    # 今いる都市の今日と道の繋がった都市の明日が休日ならパスがある
    for u, v in uv_list:
        u -= 1
        v -= 1
        cities_u = cities_by_num[u]
        cities_v = cities_by_num[v]
        for today in range(W):
            tomorrow = (today + 1) % W
            city_u_today = cities_u[today]
            city_u_tomorrow = cities_u[tomorrow]
            city_v_today = cities_v[today]
            city_v_tomorrow = cities_v[tomorrow]

            if city_u_today.is_holiday and city_v_tomorrow.is_holiday:
                city_u_today.to_nodes.append(city_v_tomorrow)
            if city_v_today.is_holiday and city_u_tomorrow.is_holiday:
                city_v_today.to_nodes.append(city_u_tomorrow)

    cycle = get_cycle(all_cities)
    if cycle is not None:
        print("Yes")
    else:
        print("No")
