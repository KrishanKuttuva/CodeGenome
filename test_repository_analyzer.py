
import asyncio
from app.services.repository_analyzer import RepositoryAnalyzer


async def main():

    analyzer = RepositoryAnalyzer()

    repository_url = "https://github.com/tiangolo/fastapi"

    print("\nStarting CodeGenome repository analysis...")

    result = await analyzer.analyze_repository(repository_url)

    print("\nREPOSITORY")
    print("==========")
    print(result["repository"])

    print("\nFILE STATISTICS")
    print("===============")
    print("Total repository files:", result["total_repository_files"])
    print("Python files downloaded:", result["total_python_files"])

    print("\nSAMPLE CODE ANALYSIS")
    print("====================")

    for file in result["analyzed_files"][:5]:

        print("\nFile:", file["file"])
        print("Classes:", len(file["classes"]))
        print("Functions:", len(file["functions"]))
        print("Imports:", file["imports"][:10])

    
    print("\nKNOWLEDGE GRAPH STATISTICS")
    print("==========================")
    
    print(result["graph_statistics"])

    print("\nCLASSES AND THEIR METHODS")
    print("=========================")

    for file in result["analyzed_files"]:
        for class_data in file["classes"]:
            print(
                class_data["name"],
                "->",
                [method["name"] for method in class_data["methods"]]
            )


asyncio.run(main())
