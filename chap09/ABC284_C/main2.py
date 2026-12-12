import sys

# 再帰呼び出しの深さの上限を深くする
sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self) -> None:
        self.to_nodes: list[Node] = []
        self.visited = False


class DFS:
    def __init__(self) -> None:
        self.nodes: list[Node] = []

    def dfs(self, node: Node):
        self.nodes.append(node)
        node.visited = True
        for to_node in node.to_nodes:
            if not to_node.visited:
                self.dfs(to_node)

    def get_connected_nodes(self, node: Node):
        self.dfs(node)
        return self.nodes


def get_connected_nodes(node: Node):
    dfs = DFS()
    return dfs.get_connected_nodes(node)


# dfsにより連結成分を求める
def get_connected_nodes_list(nodes: list[Node]):
    connected_nodes_list: list[list[Node]] = []
    for node in nodes:
        if node.visited:
            continue
        connected_nodes = get_connected_nodes(node)
        connected_nodes_list.append(connected_nodes)

    return connected_nodes_list


N, M = map(int, input().split())

nodes = [Node() for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    node_u = nodes[u]
    node_v = nodes[v]
    node_u.to_nodes.append(node_v)
    node_v.to_nodes.append(node_u)

connected_nodes_list = get_connected_nodes_list(nodes)
print(len(connected_nodes_list))
