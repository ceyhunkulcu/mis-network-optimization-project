# References

## Academic & Technical References

---

### 1. Dijkstra's Algorithm — Original Paper

**Dijkstra, E. W. (1959).** A note on two problems in connexion with graphs.
*Numerische Mathematik*, 1(1), 269–271.
[https://doi.org/10.1007/BF01386390](https://doi.org/10.1007/BF01386390)

> The foundational paper introducing the shortest-path algorithm used in this project.
> Dijkstra's algorithm finds the minimum-weight path in a weighted graph with non-negative edge weights, which directly maps to our "minimum difficulty" attack path problem.

---

### 2. NetworkX — Official Documentation

**Hagberg, A., Schult, D., & Swart, P. (2008).** Exploring network structure, dynamics, and function using NetworkX.
In *Proceedings of the 7th Python in Science Conference (SciPy 2008)*, pp. 11–15.

Official Documentation: [https://networkx.org/documentation/stable/](https://networkx.org/documentation/stable/)

Dijkstra API Reference: [https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html](https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html)

> NetworkX is the open-source Python library used in this project to construct the directed weighted graph and execute Dijkstra's algorithm via `nx.dijkstra_path()` and `nx.dijkstra_path_length()`.

---

### 3. Graph-Based Cybersecurity Attack Modeling

**Ou, X., Boyer, W. F., & McQueen, M. A. (2006).** A scalable approach to attack graph generation.
In *Proceedings of the 13th ACM Conference on Computer and Communications Security (CCS '06)*, pp. 336–345.
[https://doi.org/10.1145/1180405.1180446](https://doi.org/10.1145/1180405.1180446)

> This paper establishes the academic foundation for using directed graphs to model multi-step cyberattacks within a network — the core methodology applied in this project. It demonstrates how graph traversal algorithms (such as Dijkstra's) can be used to identify the most exploitable attack paths in enterprise networks.

---

*Note: All references were accessed and verified as of 2025.*
