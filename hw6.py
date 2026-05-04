import numpy as np

edges = [
    (0,1),
    (0,2),
    (0,4),
    (1,2),
    (3,2),
    (4,3),
    (1,3),
    (1,4)
]

N = 5


# задание 2
def build_adj_list(edges):
    adj_list = {}
    for u, v in edges:
        adj_list.setdefault(u, []).append(v)
        if v not in adj_list:
            adj_list[v] = []
    return adj_list


def build_adj_matrix(edges, n=N):
    matrix = np.zeros((n, n), dtype=int)
    for u, v in edges:
        matrix[u][v] = 1
    return matrix


def build_inc_matrix(edges, n=N):
    m = len(edges)
    matrix = np.zeros((n, m), dtype=int)
    for idx, (u, v) in enumerate(edges):
        matrix[u][idx] = 1
        matrix[v][idx] = -1
    return matrix


# задание 3
def get_outgoing_edges(graph, representation, vertex):
    result = []

    if representation == "adj_list":
        for v in graph.get(vertex, []):
            result.append((vertex, v))

    elif representation == "edges":
        for u, v in graph:
            if u == vertex:
                result.append((u, v))

    elif representation == "adj_matrix":
        for j in range(len(graph)):
            if graph[vertex][j] == 1:
                result.append((vertex, j))

    elif representation == "inc_matrix":
        for e in range(graph.shape[1]):
            if graph[vertex][e] == 1:
                for v in range(graph.shape[0]):
                    if graph[v][e] == -1:
                        result.append((vertex, v))

    return result


# задание 4
def convert_graph(graph, from_type, to_type, n=N):
    edges = []

    if from_type == "edges":
        edges = graph

    elif from_type == "adj_list":
        for u in graph:
            for v in graph[u]:
                edges.append((u, v))

    elif from_type == "adj_matrix":
        for i in range(n):
            for j in range(n):
                if graph[i][j] == 1:
                    edges.append((i, j))

    elif from_type == "inc_matrix":
        for e in range(graph.shape[1]):
            u = v = None
            for i in range(graph.shape[0]):
                if graph[i][e] == 1:
                    u = i
                elif graph[i][e] == -1:
                    v = i
            if u is not None and v is not None:
                edges.append((u, v))

    if to_type == "edges":
        return edges

    elif to_type == "adj_list":
        return build_adj_list(edges)

    elif to_type == "adj_matrix":
        return build_adj_matrix(edges, n)

    elif to_type == "inc_matrix":
        return build_inc_matrix(edges, n)


def print_matrix(matrix):
    matrix = list(matrix)
    col_width = max(len(str(x)) for row in matrix for x in row)

    for row in matrix:
        formatted = " ".join(f"{str(x):>{col_width}}" for x in row)
        print(f"[{formatted}]")


if __name__ == "__main__":
    print("исходный граф (список дуг):")
    print(edges)

    adj_list = build_adj_list(edges)
    adj_matrix = build_adj_matrix(edges)
    inc_matrix = build_inc_matrix(edges)

    print("\nсписок смежности:")
    print(adj_list)

    print("\nматрица смежности:")
    print_matrix(adj_matrix)

    print("\nматрица инцидентности:")
    print_matrix(inc_matrix)

    print("\nисходящие дуги из вершины 1:")
    print("список смежности:", get_outgoing_edges(adj_list, "adj_list", 1))
    print("матрица смежности:", get_outgoing_edges(adj_matrix, "adj_matrix", 1))
    print("список дуг:", get_outgoing_edges(edges, "edges", 1))
    print("матрица инцидентности:", get_outgoing_edges(inc_matrix, "inc_matrix", 1))

    print("\nпреобразования:")

    print("\nсписок смежности → матрица инцидентности:")
    print_matrix(convert_graph(adj_list, "adj_list", "inc_matrix"))

    print("\nматрица инцидентности → матрица смежности:")
    print_matrix(convert_graph(inc_matrix, "inc_matrix", "adj_matrix"))

    print("\nматрица смежности → список дуг:")
    print(convert_graph(adj_matrix, "adj_matrix", "edges"))