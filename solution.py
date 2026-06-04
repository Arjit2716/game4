import networkx as nx

def find_shortest_route():
    # Create graph
    graph = nx.Graph()

    # Add nodes
    graph.add_nodes_from([
        "Assi Ghat",
        "Tulsi Ghat",
        "Dashashwamedh Ghat",
        "Manikarnika Ghat"
    ])

    # Add weighted edges
    graph.add_edge(
        "Assi Ghat",
        "Tulsi Ghat",
        weight=500
    )

    graph.add_edge(
        "Tulsi Ghat",
        "Dashashwamedh Ghat",
        weight=1500
    )

    graph.add_edge(
        "Dashashwamedh Ghat",
        "Manikarnika Ghat",
        weight=800
    )

    graph.add_edge(
        "Assi Ghat",
        "Manikarnika Ghat",
        weight=3000
    )

    shortest_path = nx.shortest_path(
        graph,
        source="Assi Ghat",
        target="Manikarnika Ghat",
        weight="weight"
    )

    total_distance = nx.shortest_path_length(
        graph,
        source="Assi Ghat",
        target="Manikarnika Ghat",
        weight="weight"
    )

    print("Shortest Route:")
    print(" -> ".join(shortest_path))

    print("\nTotal Distance:")
    print(f"{total_distance} metres")


if __name__ == "__main__":
    find_shortest_route()
