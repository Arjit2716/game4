# Game 4 - NetworkX Documentation Dive

## Objective

Model walking routes between major ghats in Varanasi using NetworkX and find the shortest path between Assi Ghat and Manikarnika Ghat.

---

## Approach

I used NetworkX, a Python library for creating and analyzing graphs.

The ghats were modeled as graph nodes and the walking distances were represented as weighted edges.

Nodes:

* Assi Ghat
* Tulsi Ghat
* Dashashwamedh Ghat
* Manikarnika Ghat

Edges:

* Assi Ghat ↔ Tulsi Ghat (500m)
* Tulsi Ghat ↔ Dashashwamedh Ghat (1500m)
* Dashashwamedh Ghat ↔ Manikarnika Ghat (800m)
* Assi Ghat ↔ Manikarnika Ghat (3000m)

To find the optimal route, I used:

* `networkx.shortest_path()`
* `networkx.shortest_path_length()`

with the `weight` parameter.

---

## Documentation Used

Official Documentation:

https://networkx.org/documentation/stable/

Tutorial:

https://networkx.org/documentation/stable/tutorial.html

Useful sections:

* Creating Graphs
* Adding Nodes
* Adding Edges
* Weighted Shortest Paths

---

## Challenges Faced

As I had not used NetworkX before, the main challenge was understanding how weighted edges are represented.

After reviewing the documentation, I learned that edge weights can be stored using the `weight` attribute and used directly in shortest-path algorithms.

---

## Debugging Process

While learning the library, I verified:

* Node creation
* Edge creation
* Weight assignment
* Correct shortest path calculation

I also compared the computed route distance against manual calculations.

---

## What I Learned

* How to model real-world locations as graph nodes.
* How to represent distances using weighted edges.
* How NetworkX simplifies shortest-path calculations.
* How graph-based modeling can be applied to route optimization problems.

---

## Output

Shortest Route:

Assi Ghat → Tulsi Ghat → Dashashwamedh Ghat → Manikarnika Ghat

Total Distance:

2800 metres
"# game4" 
"# game4" 
