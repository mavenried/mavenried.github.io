<div align="center">
<p class="smol-heading"> AI CONCEPTS: MODULE 1 </p>
<p class="big-heading"><b> Introduction to AI </b></p>
</div>

---

<br>

## 1. Overview of Artificial Intelligence

**Artificial Intelligence (AI)** is the study and design of computer systems that perform tasks associated with intelligent behavior. These tasks include understanding language, learning from experience, solving problems, planning, recognizing patterns, and making decisions.

An AI system does not need to think exactly like a human. It needs to use available information to choose actions that help it meet its objective.

### 1.1 Common ways to describe AI

AI can be viewed from four perspectives:

| Perspective           | Main question                                       | Example                                       |
| --------------------- | --------------------------------------------------- | --------------------------------------------- |
| Thinking like a human | Does the system model human thought?                | A cognitive model of how people solve puzzles |
| Acting like a human   | Does the system behave in a human-like way?         | A conversational system                       |
| Thinking rationally   | Does it draw sound conclusions from what it knows?  | A logic-based diagnosis system                |
| Acting rationally     | Does it choose actions that best achieve its goals? | A robot choosing a safe route                 |

Modern AI often focuses on **rational agents**: systems that select actions expected to do well according to a performance measure.

### 1.2 Areas and applications

- **Search and planning:** finding a route, schedule, or sequence of actions.
- **Knowledge representation and reasoning:** storing facts and deriving conclusions.
- **Machine learning:** improving performance from examples or experience.
- **Natural language processing:** understanding or producing human language.
- **Computer vision:** interpreting images and video.
- **Robotics:** sensing and acting in the physical world.
- **Game playing:** selecting moves in competitive environments.

## 2. Problems, Problem Spaces, and Search

Many AI tasks can be expressed as finding a sequence of actions that takes a system from an initial situation to a desired situation.

### 2.1 Problem formulation

A search problem is commonly defined by:

1. **Initial state:** where the agent starts.
2. **Actions:** the choices available in each state.
3. **Transition model:** what state results from an action.
4. **Goal test:** whether a state satisfies the objective.
5. **Path cost:** the cost of a sequence of actions.

For a route-finding problem, cities are states, roads are actions, the destination is the goal, and distance or travel time is the path cost.

### 2.2 State space and problem space

The **state space** is the set of states that could be reached by applying actions. The **problem space** includes the states, actions, transition relationships, initial state, and goal condition used to describe the problem.

A search tree represents possible action sequences. A state can occur more than once in a tree if different paths reach it; graph-search algorithms track explored states to avoid repeatedly expanding them.

```mermaid
flowchart LR
    S[Initial state] -->|action a| A[State A]
    S -->|action b| B[State B]
    A -->|action c| C[State C]
    A -->|action d| G[Goal state]
    B -->|action e| G
```

The **solution** is a path from the initial state to a goal state. An **optimal solution** is a solution with the lowest path cost.

### 2.3 Search terminology

- **Node:** a record in the search tree, usually containing a state, parent, action, depth, and path cost.
- **Frontier:** generated nodes waiting to be explored.
- **Explored set:** states that have already been expanded in graph search.
- **Branching factor (`b`):** the average number of successors per state.
- **Depth (`d`):** the depth of the shallowest goal.
- **Maximum depth (`m`):** the deepest level considered.
- **Completeness:** whether the algorithm finds a solution when one exists.
- **Optimality:** whether it finds the least-cost solution.

## 3. Search Techniques

Search methods differ in how they select the next frontier node. **Uninformed search** uses no estimate of how close a state is to the goal. **Informed search** uses additional problem knowledge, often through a heuristic.

### 3.1 Breadth-first search (BFS)

BFS explores the shallowest unexpanded nodes first. It uses a **FIFO queue** (first in, first out).

**Algorithm**

1. Put the start node in the queue and mark it visited.
2. While the queue is not empty, remove its front node.
3. If that node is a goal, return the path to it.
4. Add each unvisited successor to the rear of the queue and mark it visited.
5. If the queue empties, no reachable goal was found.

BFS is complete when the branching factor is finite. It is optimal when every action has the same cost. Its main drawback is memory: it may store a large number of frontier nodes.

```text
BFS(start, goal):
    queue ← FIFO queue containing start
    visited ← {start}
    parent[start] ← NONE
    while queue is not empty:
        node ← queue.remove_front()
        if goal_test(node):
            return reconstruct_path(parent, node)
        for each successor of node:
            if successor not in visited:
                visited.add(successor)       // mark when enqueued
                parent[successor] ← node
                queue.add_rear(successor)
    return FAILURE
```

Marking states when they are enqueued prevents duplicate frontier entries. Parent links allow the solution path to be reconstructed.

```mermaid
flowchart LR
    A((A)) --- B((B))
    A --- C((C))
    B --- D((D))
    B --- E((E))
    C --- F((F))
```

Starting at A and visiting B before C, BFS visits **A, B, C, D, E, F**. After expanding A, the queue is `[B, C]`; after expanding B, it is `[C, D, E]`.

### 3.2 Depth-first search (DFS)

DFS explores one branch as far as possible before backtracking. It uses a **LIFO stack** (last in, first out), or recursion.

**Algorithm:** put the start node on the stack; repeatedly pop a node, test it for the goal, and push its unvisited successors. Successor ordering affects which branch is explored first.

```text
DFS(start, goal):
    stack ← LIFO stack containing start
    visited ← {start}
    parent[start] ← NONE
    while stack is not empty:
        node ← stack.pop()
        if goal_test(node):
            return reconstruct_path(parent, node)
        for each successor of node in reverse desired visit order:
            if successor not in visited:
                visited.add(successor)
                parent[successor] ← node
                stack.push(successor)
    return FAILURE
```

Successors are pushed in reverse order when a particular left-to-right visit order is desired. A depth-limited search does not expand nodes at the limit; iterative deepening reruns it with limits `0, 1, 2, ...`.

DFS usually needs less memory than BFS. However, it can follow a very deep or infinite branch and miss a shallow solution. Basic DFS is not optimal and is not complete in infinite-depth spaces. A depth-limited search prevents unbounded descent; iterative deepening repeats depth-limited search with increasing limits.

### 3.3 Uniform-cost search (UCS)

UCS expands the frontier node with the **lowest path cost so far**, usually maintained in a priority queue. It is useful when actions have different costs. With positive step costs, UCS is complete and finds a least-cost solution. It can use substantial time and memory when many low-cost paths exist.

```text
UNIFORM_COST_SEARCH(start, goal):
    frontier ← priority queue containing (cost=0, start)
    best_cost[start] ← 0
    parent[start] ← NONE
    while frontier is not empty:
        (cost, node) ← frontier.remove_min()
        if cost > best_cost[node]:
            continue                    // ignore outdated entry
        if goal_test(node):
            return reconstruct_path(parent, node), cost
        for each (successor, step_cost) from node:
            new_cost ← cost + step_cost
            if successor not in best_cost or new_cost < best_cost[successor]:
                best_cost[successor] ← new_cost
                parent[successor] ← node
                frontier.add(new_cost, successor)
    return FAILURE
```

Test for the goal when removing the minimum-cost node. Testing a goal as soon as it is generated may return a more expensive path before a cheaper one is found.

### 3.4 Comparing common uninformed searches

| Method              | Frontier order                  | Complete?                     | Optimal?                  | Main limitation                      |
| ------------------- | ------------------------------- | ----------------------------- | ------------------------- | ------------------------------------ |
| BFS                 | Shallowest first (FIFO queue)   | Yes, for finite branching     | Yes, for equal step costs | High memory use                      |
| DFS                 | Deepest first (LIFO stack)      | Not in infinite-depth spaces  | No                        | Can follow a poor or infinite branch |
| Uniform-cost        | Lowest path cost first          | Yes, with positive step costs | Yes                       | Can expand many low-cost paths       |
| Iterative deepening | DFS with increasing depth limit | Yes, for finite branching     | Yes, for equal step costs | Repeats work near the top            |

Let `b` be the branching factor, `d` the shallowest goal depth, and `m` the maximum depth. Usual worst-case bounds for tree search are:

| Method              |         Time |        Space |
| ------------------- | -----------: | -----------: |
| BFS                 | `O(b^(d+1))` | `O(b^(d+1))` |
| DFS                 |     `O(b^m)` |      `O(bm)` |
| Iterative deepening |     `O(b^d)` |      `O(bd)` |

These bounds are for tree search. Graph-search costs can also depend on the number of distinct states and edges. UCS depends on path costs and the smallest positive step cost, not depth alone.

## 4. Heuristic Search Techniques

A **heuristic** is an estimate that helps guide search. It is usually written `h(n)`, the estimated cost from node `n` to a goal. A useful heuristic directs search toward promising states while remaining inexpensive to compute.

### 4.1 Greedy best-first search

Greedy best-first search expands the node with the smallest estimated remaining cost:

`f(n) = h(n)`

It can reach a goal quickly when the heuristic is good, but it ignores the cost already paid. It is not generally optimal and can be incomplete in some search spaces.

```text
GREEDY_BEST_FIRST(start, goal):
    frontier ← priority queue ordered by h(node), containing start
    explored ← empty set
    while frontier is not empty:
        node ← frontier.remove_min()
        if goal_test(node):
            return reconstruct_path(node)
        if node not in explored:
            explored.add(node)
            add each unexplored successor to frontier, prioritized by h(successor)
    return FAILURE
```

### 4.2 A* search

A* balances the cost already paid with the estimated cost remaining:

`f(n) = g(n) + h(n)`

Here, `g(n)` is the path cost from the start to `n`, and `h(n)` estimates the cost from `n` to a goal. A* expands the node with the lowest `f(n)`.

For tree search, A* is optimal when `h(n)` is **admissible**: it never overestimates the true remaining cost. For graph search, a **consistent** heuristic (one satisfying the triangle inequality across every action) supports optimality without reopening expanded nodes. If `h(n) = 0` for every node, A* behaves like uniform-cost search.

```text
A_STAR(start, goal):
    g[start] ← 0
    parent[start] ← NONE
    frontier ← priority queue ordered by g(node) + h(node)
    frontier.add(start)
    explored ← empty set
    while frontier is not empty:
        node ← frontier.remove_min()
        if goal_test(node):
            return reconstruct_path(parent, node), g[node]
        explored.add(node)
        for each (successor, step_cost) from node:
            tentative_g ← g[node] + step_cost
            if successor in explored and tentative_g >= g[successor]:
                continue
            if successor not in g or tentative_g < g[successor]:
                parent[successor] ← node
                g[successor] ← tentative_g
                frontier.add_or_update(successor, priority=g[successor] + h(successor))
    return FAILURE
```

With an admissible but inconsistent heuristic, graph-search A* must reopen a state when it finds a better path. The pseudocode above shows the common consistent-heuristic case.

### 4.3 Designing heuristics

- Use knowledge of the problem to estimate remaining work or distance.
- A heuristic that never overestimates is safe for optimal A* search.
- A more informative admissible heuristic can reduce the number of expanded nodes.
- The heuristic must be fast enough that computing it does not outweigh the search savings.

For a route map, straight-line distance to the destination is an admissible heuristic when road distance cannot be shorter than straight-line distance.

## 5. Production Systems

A **production system** represents knowledge as condition–action rules and applies them to a current state.

`IF condition THEN action`

Its main parts are:

1. **Rule base:** production rules that describe possible actions or conclusions.
2. **Working memory:** facts describing the current state.
3. **Control system (inference engine):** selects and applies rules.

```mermaid
flowchart LR
    R[Rule base] --> M[Match rules against current facts]
    W[Working memory] --> M
    M --> C[Conflict resolution]
    C --> A[Apply selected rule]
    A --> W
```

The match–select–act cycle continues until a goal is reached, no rule applies, or a stopping condition is met.

```text
PRODUCTION_SYSTEM(initial_facts, rules, stop_condition):
    working_memory ← initial_facts
    repeat:
        conflict_set ← rules whose conditions match working_memory
        if conflict_set is empty:
            return NO_MORE_RULES
        rule ← conflict_resolution(conflict_set)
        working_memory ← apply(rule, working_memory)
    until stop_condition(working_memory)
    return working_memory
```

### 5.1 Example

Rules:

- IF the road is wet THEN the road may be slippery.
- IF the road may be slippery THEN drive cautiously.

If working memory contains `road is wet`, the system can apply the first rule, add `road may be slippery`, and then apply the second rule.

### 5.2 Conflict resolution

Several rules can match at once. A **conflict resolution strategy** chooses which one to fire. Common choices include:

- Prefer the most specific rule.
- Prefer a rule whose facts were added most recently.
- Use a fixed rule priority.
- Prefer a rule that makes greater progress toward the goal.

The choice affects the order of reasoning and may affect efficiency or the result.

## 6. Control Strategies

A **control strategy** determines the order in which rules, states, or alternatives are explored. It should guide the search toward a solution and avoid unnecessary repetition.

### 6.1 Forward and backward chaining

- **Forward chaining (data-driven):** start with known facts and repeatedly apply rules to derive new facts until the goal is found or no rule applies.
- **Backward chaining (goal-driven):** start with a goal and work backward, finding rules that could establish it and checking their conditions.

Forward chaining is useful when many conclusions may be needed from incoming facts. Backward chaining is useful when answering a specific query.

**Forward chaining:** begin with known facts; match rules; choose a rule; add its conclusion; repeat until the query is proved, a goal is reached, or no new fact can be derived.

**Backward chaining:** begin with a query as a goal; find a rule whose conclusion matches it; make that rule's conditions subgoals; prove each subgoal from facts or other rules; backtrack to another rule if a subgoal fails.

### 6.2 Reversible and irreversible actions

- **Reversible action:** can be undone, allowing the system to backtrack and try another choice.
- **Irreversible action:** cannot easily be undone; committing too early can prevent a solution.

When choices are reversible, backtracking can explore alternatives systematically. For irreversible choices, the system should gather enough information before committing.

### 6.3 Avoiding repeated work

Control strategies can track visited states, prevent repeated rule firing, set depth or time limits, and use priorities or heuristics to choose promising alternatives. The appropriate strategy depends on the problem’s size, costs, and whether actions can be undone.

## 7. Game Playing: Minimax Search

In a two-player, zero-sum, turn-taking game, one player’s gain is the other player’s loss. **Minimax** chooses a move assuming both players play optimally:

- **MAX** tries to maximize the final score.
- **MIN** tries to minimize the final score.
- Terminal states receive utility values; values are backed up through the game tree.

At a MAX node, choose the largest child value. At a MIN node, choose the smallest.

```mermaid
flowchart TD
    R[ MAX: max of 3 and 2 = 3 ]
    L[ MIN: min of 3 and 5 = 3 ]
    Q[ MIN: min of 2 and 9 = 2 ]
    R --> L
    R --> Q
    L --> A[3]
    L --> B[5]
    Q --> C[2]
    Q --> D[9]
```

The left move has value 3; the right move has value 2. MAX therefore chooses the left move. A full game tree can be too large to search, so practical systems use depth limits and an evaluation function to estimate nonterminal positions.

### 7.1 Minimax procedure

1. Generate the game tree from the current position to terminal states or a chosen depth limit.
2. Assign utility values to terminal positions; use an evaluation function at depth-limited positions.
3. Back up values: take the maximum at MAX levels and minimum at MIN levels.
4. Choose the move from the root with the best backed-up value.

```text
MINIMAX(node, maximizing):
    if node is terminal or depth_limit_reached(node):
        return utility(node)              // evaluation(node) at a cutoff
    if maximizing:
        value ← -INFINITY
        for each child of node:
            value ← max(value, MINIMAX(child, false))
        return value
    else:
        value ← +INFINITY
        for each child of node:
            value ← min(value, MINIMAX(child, true))
        return value
```

At the root, evaluate each legal move with `MINIMAX(child, false)` and choose the child with the largest value. Depth-limited play requires an evaluation function for nonterminal positions.

## 8. Alpha–Beta Pruning

**Alpha–beta pruning** speeds up minimax by skipping branches that cannot change the final choice. It returns the same move as minimax when the same tree and evaluation values are used.

- `α` (alpha) is the best value MAX can guarantee so far.
- `β` (beta) is the best value MIN can guarantee so far.
- When `α ≥ β`, the remaining branch can be pruned.

In the tree below, the left MIN branch gives MAX a value of 3, so `α = 3`. In the right MIN branch, the first examined leaf has value 2, so `β = 2`. Since `β ≤ α`, the remaining leaf cannot make that branch better for MAX and can be skipped.

```mermaid
flowchart TD
    R[MAX]
    L[MIN: value 3]
    Q[MIN: beta becomes 2; prune remaining child]
    R --> L
    R --> Q
    L --> A[3]
    L --> B[5]
    Q --> C[2]
    Q -. pruned .-> D[9 not evaluated]
```

Pruning is most effective when good moves are examined early. In the best case, it allows minimax to search roughly twice as deep with the same amount of work; in the worst case, it may not reduce the search much.

```text
ALPHA_BETA(node, alpha, beta, maximizing):
    if node is terminal or depth_limit_reached(node):
        return utility_or_evaluation(node)
    if maximizing:
        value ← -INFINITY
        for each child of node:
            value ← max(value, ALPHA_BETA(child, alpha, beta, false))
            alpha ← max(alpha, value)
            if alpha >= beta:
                break                       // prune remaining children
        return value
    else:
        value ← +INFINITY
        for each child of node:
            value ← min(value, ALPHA_BETA(child, alpha, beta, true))
            beta ← min(beta, value)
            if beta <= alpha:
                break                       // prune remaining children
        return value
```

Start at the root with `alpha = -INFINITY` and `beta = +INFINITY`. Alpha and beta are bounds passed along the current path; they are not values assigned to positions.

## 9. Intelligent Agents

An **agent** perceives its environment through sensors and acts on the environment through actuators. A software agent may receive keyboard input or network data and produce a recommendation or command. A robot may use cameras and distance sensors, then act through wheels or a gripper.

```mermaid
flowchart LR
    E[Environment] -->|Percepts| S[Sensors]
    S --> A[Agent]
    A -->|Actions| U[Actuators]
    U --> E
```

### 9.1 Agent function and agent program

The **agent function** maps a percept history to an action:

`f: percept history → action`

The **agent program** implements that function on a particular architecture. The architecture provides the hardware or software platform, including sensors and actuators. A **percept** is the information received at one moment; a percept history is the sequence received so far.

### 9.2 Rational agents

A rational agent chooses the action expected to maximize its performance measure, given its percept history, available knowledge, and possible actions. Rationality does not mean the agent knows everything or always succeeds; it means it chooses appropriately with the information and resources available.

### 9.3 PEAS task description

PEAS describes an agent’s task environment:

- **P — Performance measure:** how success is judged.
- **E — Environment:** the world in which the agent operates.
- **A — Actuators:** how it can act.
- **S — Sensors:** how it receives information.

| Agent                 | Performance                            | Environment              | Actuators                      | Sensors                          |
| --------------------- | -------------------------------------- | ------------------------ | ------------------------------ | -------------------------------- |
| Route-planning system | Safe, short, timely route              | Road network and traffic | Display route, send directions | Map, location, traffic data      |
| Vacuum robot          | Clean floor, avoid damage, save energy | Rooms, furniture, dirt   | Wheels, brushes, suction       | Bump, dirt, and location sensors |

### 9.4 Types of environments

Environment properties influence agent design:

- **Fully observable / partially observable:** whether sensors reveal the complete relevant state.
- **Deterministic / stochastic:** whether an action’s result is predictable.
- **Episodic / sequential:** whether each decision is independent or affects future decisions.
- **Static / dynamic:** whether the environment changes while the agent is deciding.
- **Discrete / continuous:** whether states, time, or actions have distinct values or vary smoothly.
- **Single-agent / multi-agent:** whether other agents also act in the environment.

## 10. Types of Agents

### 10.1 Simple reflex agents

A **simple reflex agent** selects an action using only the current percept, typically through condition–action rules. For example: “IF dirt is detected, THEN vacuum.” It works well when the environment is fully observable and the correct action depends only on the current situation. It can fail when history matters or the current percept is incomplete.

### 10.2 Model-based reflex agents

A **model-based agent** maintains an internal state that represents aspects of the world not visible in the current percept. It updates that state using a model of how the world changes and how actions affect it. This allows it to operate in partially observable environments.

### 10.3 Goal-based agents

A **goal-based agent** chooses actions by considering whether they help reach a goal. It may use search and planning to compare possible action sequences. Goal information provides more flexibility than fixed reflex rules, but planning can require significant computation.

### 10.4 Utility-based agents

A **utility-based agent** uses a utility function to assign a value to outcomes. It can compare alternatives when there are several possible goals, trade-offs, or uncertain outcomes. A rational choice aims to maximize expected utility.

For example, a route planner may balance travel time, tolls, and safety instead of optimizing distance alone.

### 10.5 Learning agents

A **learning agent** improves its behavior through experience. A common design has four components:

1. **Performance element:** chooses actions.
2. **Learning element:** changes the performance element to improve future behavior.
3. **Critic:** evaluates behavior against a performance standard and provides feedback.
4. **Problem generator:** suggests informative actions that can produce useful experience.

```mermaid
flowchart LR
    E[Environment] -->|Percepts| P[Performance element]
    P -->|Actions| E
    P --> L[Learning element]
    C[Critic] -->|Feedback| L
    E -->|Outcome| C
    L -->|Improvements| P
    L --> G[Problem generator]
    G -->|Exploratory actions| P
```

The critic tells the system how well it is doing; the learning element uses that feedback to improve. The problem generator encourages useful exploration instead of repeating only familiar actions.

### 10.6 Knowledge-based agents

A **knowledge-based agent** stores explicit facts and rules in a **knowledge base (KB)** and uses an inference procedure to derive new information or choose actions.

- **TELL:** add a percept or other fact to the knowledge base.
- **ASK:** query the knowledge base to determine what follows or what action to take.

```mermaid
flowchart LR
    P[Percept] --> T[TELL: add facts]
    T --> K[Knowledge base]
    K --> I[Inference procedure]
    I --> Q[ASK: choose action]
    Q --> A[Action]
    A --> E[Environment]
```

For example, a medical expert system may store symptoms and medical rules, then infer possible diagnoses. The quality of its conclusions depends on the accuracy and completeness of its knowledge and inference rules.

### 10.7 Comparing agent types

| Agent type      | Main basis for action               | Useful when                                      | Main limitation                                     |
| --------------- | ----------------------------------- | ------------------------------------------------ | --------------------------------------------------- |
| Simple reflex   | Current percept and rules           | State is visible and decisions are immediate     | Cannot reason about hidden state or long-term goals |
| Model-based     | Current percept plus internal state | The environment is partially observable          | Needs a useful world model                          |
| Goal-based      | Progress toward a goal              | Planning among action sequences is needed        | Search can be expensive                             |
| Utility-based   | Expected utility of outcomes        | Goals or outcomes involve trade-offs             | Utility values can be difficult to define           |
| Learning        | Experience and feedback             | The right behavior is not fully known in advance | Needs suitable experience and feedback              |
| Knowledge-based | Facts, rules, and inference         | Explicit reasoning or explanations are useful    | Knowledge must be represented and maintained        |

## 11. Key Points

- AI problems can often be modeled as states, actions, transitions, goals, and costs.
- Uninformed search chooses nodes without estimating distance to the goal; informed search uses heuristics.
- BFS uses a FIFO queue; DFS uses a LIFO stack; UCS uses path cost; A* combines path cost and heuristic estimate.
- Production systems apply condition–action rules to working memory under a control strategy.
- Minimax selects moves against an optimal opponent; alpha–beta pruning skips branches without changing the result.
- Agents perceive through sensors and act through actuators; PEAS describes their task environment.
- Reflex, model-based, goal-based, utility-based, learning, and knowledge-based agents differ in the information and reasoning they use.
