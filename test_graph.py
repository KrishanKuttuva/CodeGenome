
from app.services.graph_service import CodeKnowledgeGraph


sample_analysis = [
    {
        "file": "main.py",
        "classes": [
            {
                "name": "RepositoryAnalyzer",
                "line": 5,
                "methods": [
                    {
                        "name": "analyze",
                        "line": 8,
                        "parameters": ["self", "url"]
                    }
                ]
            }
        ],
        "functions": [
            {
                "name": "main",
                "line": 15,
                "parameters": []
            }
        ],
        "imports": ["os", "networkx"]
    }
]


graph_builder = CodeKnowledgeGraph()

graph = graph_builder.build_graph(sample_analysis)

print("\nKNOWLEDGE GRAPH STATISTICS")
print("==========================")

print(graph_builder.get_graph_statistics())

print("\nGRAPH RELATIONSHIPS")
print("===================")

for source, target, data in graph.edges(data=True):

    print(
        source,
        "--",
        data["relation"],
        "-->",
        target
    )
