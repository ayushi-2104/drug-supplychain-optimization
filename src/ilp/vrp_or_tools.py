# src/ilp/vrp_or_tools.py
import math
from ortools.constraint_solver import pywrapcp, routing_enums_pb2

# sample coordinates (depot + customers)
locations = [
    (0,0),   # depot
    (2,3),
    (3,7),
    (6,2),
    (7,8),
    (8,3)
]

def euclidean_matrix(loc):
    n = len(loc)
    mat = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i==j: mat[i][j]=0
            else:
                mat[i][j] = int(math.hypot(loc[i][0]-loc[j][0], loc[i][1]-loc[j][1]) * 1000)
    return mat

def solve_vrp(distance_matrix, num_vehicles=2, depot=0):
    data = {}
    data['distance_matrix'] = distance_matrix
    data['num_vehicles'] = num_vehicles
    data['depot'] = depot

    manager = pywrapcp.RoutingIndexManager(len(data['distance_matrix']), data['num_vehicles'], data['depot'])
    routing = pywrapcp.RoutingModel(manager)

    def dist_callback(from_index, to_index):
        return data['distance_matrix'][manager.IndexToNode(from_index)][manager.IndexToNode(to_index)]
    transit = routing.RegisterTransitCallback(dist_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit)

    search_params = pywrapcp.DefaultRoutingSearchParameters()
    search_params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    solution = routing.SolveWithParameters(search_params)
    if solution:
        for v in range(data['num_vehicles']):
            index = routing.Start(v)
            route = []
            while not routing.IsEnd(index):
                node = manager.IndexToNode(index)
                route.append(node)
                index = solution.Value(routing.NextVar(index))
            route.append(manager.IndexToNode(index))
            print(f"Vehicle {v} route: {route}")
    else:
        print("No solution found")

if __name__ == "__main__":
    dist = euclidean_matrix(locations)
    solve_vrp(dist, num_vehicles=2)
