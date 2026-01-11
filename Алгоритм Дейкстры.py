import heapq

def dijkstra(n, edges, start):
    """
    Алгоритм Дейкстры для поиска кратчайших путей
    n - количество вершин (0 до n-1)
    edges - список ребер в формате (u, v, w), где w - вес ребра (неотрицательный)
    start - начальная вершина
    """
    # Создаем список смежности
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        # Для неориентированного графа раскомментировать:
        # graph[v].append((u, w))
    
    # Инициализация расстояний
    dist = [float('inf')] * n
    dist[start] = 0
    parent = [-1] * n  # Для восстановления пути
    
    # Приоритетная очередь (куча)
    pq = [(0, start)]  # (расстояние, вершина)
    
    while pq:
        current_dist, u = heapq.heappop(pq)
        
        # Если расстояние в очереди больше текущего найденного - пропускаем
        if current_dist > dist[u]:
            continue
        
        # Обходим соседей
        for v, weight in graph[u]:
            distance = current_dist + weight
            
            # Если нашли более короткий путь
            if distance < dist[v]:
                dist[v] = distance
                parent[v] = u
                heapq.heappush(pq, (distance, v))
    
    return dist, parent

def reconstruct_path(parent, start, end):
    """Восстановление пути от start до end"""
    if parent[end] == -1 and end != start:
        return None  # Пути не существует
    
    path = []
    current = end
    
    while current != -1:
        path.append(current)
        current = parent[current]
    
    return path[::-1]

def main():
    print("Алгоритм Дейкстры")
    print("=" * 50)
    
    # Ввод данных
    n = int(input("введите количество вершин (от 0 до n-1): "))
    m = int(input("введите количество ребер: "))
    
    edges = []
    print(f"\nвведите {m} ребер (неотрицательные веса):")
    print("формат: u v w (ребро из u в v с весом w)")
    
    for i in range(m):
        u, v, w = map(int, input(f"ребро {i+1}: ").split())
        if w < 0:
            print("ошибка: вес ребра должен быть неотрицательным!")
            return
        edges.append((u, v, w))
    
    start = int(input("\nвведите стартовую вершину: "))
    
    # Запуск алгоритма
    dist, parent = dijkstra(n, edges, start)
    
    # Вывод результатов
    print("\n" + "=" * 50)
    print("результат:")
    print(f"кратчайшие расстояния от вершины {start}:")
    
    for i in range(n):
        if dist[i] == float('inf'):
            print(f"  до вершины {i}: недостижима")
        else:
            print(f"  до вершины {i}: {dist[i]}", end="")
            
            if i != start:
                path = reconstruct_path(parent, start, i)
                if path:
                    print(f"  путь: {' → '.join(map(str, path))}")
                else:
                    print(f"  путь: не существует")
            else:
                print(f"  (стартовая вершина)")
    
    # Дополнительная информация
    print(f"\nвсего вершин: {n}")
    print(f"всего ребер: {m}")
    print(f"стартовая вершина: {start}")

if __name__ == "__main__":
    main()