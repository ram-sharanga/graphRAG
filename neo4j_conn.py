from neo4j import GraphDatabase

URI      = "bolt://localhost:7687"
USER     = "neo4j"
PASSWORD = "testpassword123"

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
driver.verify_connectivity()
print("connected to Neo4j")

CONSTRAINTS = [
    "CREATE CONSTRAINT doc_id      IF NOT EXISTS FOR (d:Document) REQUIRE d.id IS UNIQUE",
    "CREATE CONSTRAINT section_id  IF NOT EXISTS FOR (s:Section)  REQUIRE s.id IS UNIQUE",
    "CREATE CONSTRAINT chunk_id    IF NOT EXISTS FOR (c:Chunk)    REQUIRE c.id IS UNIQUE",
    "CREATE CONSTRAINT page_num    IF NOT EXISTS FOR (p:Page)     REQUIRE p.number IS UNIQUE",
    "CREATE CONSTRAINT entity_key  IF NOT EXISTS FOR (e:Entity)   REQUIRE e.canonical IS UNIQUE",
]

with driver.session() as s:
    for c in CONSTRAINTS:
        s.run(c)
    n = s.run("SHOW CONSTRAINTS YIELD name RETURN count(name) AS n").single()["n"]
print(f"constraints in place: {n}")