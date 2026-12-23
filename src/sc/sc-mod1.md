<div align="center">
<p class="smol-heading"> SOFT COMPUTING: MODULE 1 </p>
<p class="big-heading"><b> Introduction to Soft Computing <br> and <br> Artificial Neural Networks </b></p>
</div>

---

## 1. Soft computing

### 1.1 Meaning and motivation

**Hard computing** solves problems using precise inputs, explicitly specified models, and deterministic algorithms. It is appropriate when the system is well understood and an exact answer is practical. A conventional program that follows a fixed sequence of arithmetic and comparison instructions is a simple example.

**Soft computing** combines methods that can work with uncertainty, imprecision, incomplete information, approximation, and partial truth. It aims for useful, robust, and often low-cost answers to problems whose exact models are unavailable or too complex. A system can adapt its parameters from data or experience instead of requiring every decision rule to be written in advance.

| Aspect          | Hard computing                                               | Soft computing                                                                           |
| --------------- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| Information     | Precise, complete                                            | May be noisy, uncertain, incomplete, or linguistic                                       |
| Model           | Exact mathematical model is normally expected                | Approximate model or data-driven representation is acceptable                            |
| Result          | Exact or tightly specified result                            | Approximate, robust, acceptable result                                                   |
| Adaptation      | Usually follows fixed rules unless explicitly redesigned     | Learning or optimization can adapt the solution                                          |
| Typical methods | Classical algorithms, Boolean logic, exact numerical methods | Neural networks, fuzzy logic, evolutionary computation, probabilistic reasoning, hybrids |
| Best fit        | Well-defined tasks with clear inputs and outputs             | Complex tasks with ambiguity, nonlinearity, or uncertain observations                    |

The distinction is a matter of emphasis rather than a strict boundary: a practical system can combine hard and soft methods. Soft computing does not mean careless computation; the method must still be designed, evaluated, and constrained for the task.

### 1.2 Main paradigms and components

- **Artificial neural networks (ANNs):** interconnected computational units whose weights are adjusted to learn patterns, mappings, or structure from examples.
- **Fuzzy logic:** represents degrees of membership and reasons with graded concepts such as “warm” or “high”, rather than requiring every statement to be simply true or false.
- **Evolutionary computation:** searches a space of candidate solutions using population-based selection and variation. A **genetic algorithm (GA)** is a common example.
- **Probabilistic reasoning:** represents uncertainty using probabilities. Bayesian networks are one example; they encode variables and conditional dependencies in a graph.
- **Hybrid systems:** combine two or more paradigms so that one method can provide a capability another lacks.

### 1.3 Applications

Soft computing is useful in handwriting, speech, image, and vision recognition; image processing and compression; medical diagnosis; decision support; weather prediction; data mining; air-traffic control; scheduling; property valuation; automotive and manufacturing systems; power systems; and control systems such as appliances, antiskid braking, and subway control. The common theme is that the input-to-answer relationship may be noisy, nonlinear, uncertain, or difficult to specify exactly.

### 1.4 Fuzzy logic

A **crisp set** gives an item membership 0 or 1. A **fuzzy set** assigns a membership degree \\(\mu_A(x)\in[0,1]\\), expressing how strongly \\(x\\) belongs to concept \\(A\\). For example, a temperature can be “warm” to degree 0.7 and “hot” to degree 0.3 at the same time. These are degrees of membership, not probabilities.

A fuzzy controller commonly has four stages: fuzzify numerical inputs into membership degrees; evaluate linguistic IF–THEN rules; combine the rule outputs; and defuzzify the combined fuzzy result into a numerical action. Example rule: “IF temperature is high THEN fan speed is fast.” Fuzzy rules can make a controller understandable and useful even when a precise plant equation is unavailable. Fuzzy logic is often robust to approximate or noisy measurements and can be extended by adding rules, though poor membership functions or conflicting rules can still produce poor behavior.

Applications listed in the module include data acquisition, facial pattern recognition, air conditioners, washing machines, vacuum cleaners, antiskid braking, transmission systems, subway systems, and unmanned helicopters.

### 1.5 Genetic algorithms

A GA is a probabilistic, population-based optimization procedure inspired by natural selection. A **chromosome** encodes a candidate solution; a **fitness function** scores its quality. A standard cycle is:

1. Encode the problem and create an initial population.
2. Evaluate every candidate using the fitness function.
3. Select candidates for reproduction, favoring (but not necessarily guaranteeing) fitter candidates.
4. Apply **crossover** to combine parts of parent encodings.
5. Apply **mutation** to introduce occasional changes and preserve exploration.
6. Form the next population and repeat until a stopping condition is met.

GAs do not need derivatives, can explore discontinuous or complicated spaces, and can reduce dependence on a single local search path. They do not guarantee a global optimum; results depend on encoding, fitness design, population, and parameter choices. They can be combined with neural networks and fuzzy systems. Example application areas include bioinformatics, electronic circuit design, code breaking, game theory, signal processing, hardware bug discovery, groundwater monitoring, diagnosis, and computational creativity.

### 1.6 Hybrid soft-computing systems

- **Neuro-fuzzy:** a fuzzy inference system uses a learning procedure inspired by neural networks to tune parameters such as membership functions or rule strengths. It combines fuzzy rules’ interpretability with data-driven adaptation.
- **Genetic-neural:** a GA searches for useful neural-network structures, weights, features, or hyperparameters; the neural network learns mappings from examples.
- **Fuzzy-genetic:** a GA searches for fuzzy rules and/or membership functions to improve a fuzzy inference system.

## 2. Artificial neural networks

### 2.1 Definition and properties

An **artificial neural network** is a computational model made of interconnected processing elements called **neurons** or **nodes**. Each directed connection carries a weight. The network computes outputs from inputs, and learning changes weights (and often biases) so the network performs a task. An ANN is inspired by biological nervous systems; it is not a literal simulation of every detail of a brain.

ANNs can learn from examples, recall learned responses, and generalize to inputs not seen during training. Their computation is distributed across connections and units. Parallel computation can make inference fast, while distributed representations can provide some tolerance to individual noisy units or damaged connections. This tolerance is not automatic or absolute: it depends on architecture, training, and how much redundancy the network has.

The lecture highlights adaptive learning, self-organization, fast operation after training, and fault tolerance through distributed information. Example ANN applications include air-traffic control, property appraisal, data mining, handwriting recognition, medical diagnosis, music composition, weather prediction, scheduling, and decision support.

### 2.2 Biological neuron and analogy

| Biological part  | Role                                             | ANN analogy                                   |
| ---------------- | ------------------------------------------------ | --------------------------------------------- |
| Dendrites        | Receive signals from other cells                 | Input values and incoming connections         |
| Synapse          | Junction whose efficacy affects signal transfer  | Weighted connection \\(w_i\\)                |
| Soma (cell body) | Integrates incoming activity                     | Weighted sum plus bias                        |
| Axon             | Carries the cell’s output onward                 | Neuron output sent along outgoing connections |
| Firing threshold | Determines when an action potential is generated | Threshold/activation function                 |

In the lecture’s biological account, dendrites receive signals; the cell body integrates them; if activity reaches a firing threshold, an action potential travels along the axon; and transmission to the next neuron occurs at synapses. Chemical processes at synapses affect the electrical state of the receiving neuron. Some influences are excitatory and make firing more likely; others are inhibitory and make it less likely. Biological neurons also have a refractory period after firing. A common rough scale cited in introductory material is around \\(10^{11}\\) neurons in the human brain and many thousands of synapses per neuron; these are approximate biological estimates, not assumptions needed by ANN equations.

The analogy is useful but limited. ANN units usually operate using simplified numerical functions, while real neurons communicate through complex electrochemical dynamics over time. The slides compare ANNs as fast simple computations with biological networks as slower individual signal events, and contrast explicit computer memory/control with distributed synaptic storage. Such comparisons are broad teaching generalizations, not universal hardware or neuroscience laws.

### 2.3 Mathematical model of a neuron

For inputs \\(x_1,\ldots,x_n\\), corresponding weights \\(w_1,\ldots,w_n\\), and bias \\(b\\), the neuron first calculates its **net input**:

<div class='formulabox'>

$$
z = \sum_{i=1}^{n} w_i x_i + b = \mathbf{w}^T\mathbf{x}+b.
$$

</div>
It then applies an activation function \\(f\\):

<div class='formulabox'>

$$
y=f(z).
$$

</div>

The weight indicates the strength and sign of an input’s influence. A positive weight tends to increase net input; a negative weight tends to decrease it. This is the computational analogue of excitatory and inhibitory influence, respectively, but should not be read as a full biological equivalence. A **bias** shifts the activation boundary. A threshold \\(\theta\\) is often written equivalently as bias \\(b=-\theta\\), so \\(z=\sum_iw_ix_i-\theta\\). State which convention is being used before calculating.

**Example (lecture’s decision illustration).** With \\(\mathbf{x}=[6,8,5]\\), \\(\mathbf{w}=[0.2,0.6,0.4]\\), and threshold \\(5\\), the weighted sum is \\(6(0.2)+8(0.6)+5(0.4)=8\\). A binary threshold unit outputs 1 because \\(8\ge5\\); otherwise it outputs 0. The values represent weighted features (e.g. color, smell, softness) and an “eat” decision only as an illustration.

### 2.4 ANN versus biological neural network

| Feature          | Typical ANN description                                   | Biological network description                               |
| ---------------- | --------------------------------------------------------- | ------------------------------------------------------------ |
| Basic unit       | Mathematical processing element                           | Living neuron                                                |
| Signal           | Numerical value passed through a model                    | Electrochemical activity with rich timing and dynamics       |
| Learning/storage | Explicit numerical weights and parameters                 | Changes in synaptic efficacy and other biological mechanisms |
| Organization     | Designed for a chosen task and architecture               | Large, highly interconnected nervous system                  |
| Computation      | Often efficient numerical operations; may run in parallel | Distributed processing with biological time scales           |
| Fault tolerance  | Can be robust when knowledge is distributed, but can fail | Often resilient through redundancy and adaptation            |

## 3. ANN models: connections, learning, activation

The basic model of an ANN is specified by (1) its **synaptic interconnections** or architecture, (2) its **learning rule** for adjusting weights, and (3) its **activation functions**. A layer consists of processing elements at the same stage. An input layer presents data; hidden layers transform it; an output layer produces the response. A layer’s neurons can have different weighted incoming connections, so each neuron may produce its own output.

### 3.1 Feed-forward and recurrent connections

```mermaid
flowchart LR
  I[Input layer] --> H[Hidden layers]
  H --> O[Output layer]
  O -. feedback .-> H
  H -. recurrent connection .-> H
```

- **Single-layer feed-forward network:** input units connect to output units; there is no hidden layer and signals flow forward. It is often called a perceptron in introductory usage. A single threshold layer can classify only linearly separable patterns.
- **Multilayer feed-forward network:** one or more hidden layers lie between input and output. There are no cycles; signals flow forward. With nonlinear activations, it can represent nonlinear relationships (for example XOR).
- **Single node with self-feedback:** a neuron’s previous output is fed back as an input at a later time. This gives a simple form of state or memory, useful conceptually for time-dependent processing and signal smoothing.
- **Single-layer recurrent network:** feedback connections form loops among units. The state can depend on prior activity, making it suitable for sequence, control, and dynamic-pattern tasks.
- **Multilayer recurrent network:** feedback can connect units within a layer, to a previous layer, or to the same unit across time. It can represent more complex temporal dependencies, at the cost of more involved training and stability considerations.

“Single-layer” commonly counts trainable computational layers and excludes the input layer; a source may use a different convention, so interpret diagrams and terminology in context.

### 3.2 Learning and training cycle

**Learning** is the process of adapting network parameters from data or feedback. A typical cycle is: initialize weights and biases; present an input; compute the network output; evaluate it according to the learning method; update parameters; and repeat over patterns/epochs. An **epoch** is one pass through the complete training set. Weight change is commonly written:

<div class='formulabox'>

$$w_{ij}^{new}=w_{ij}^{old}+\Delta w_{ij}.$$

</div>

Not every learning method compares output with a target or calculates an error. The learning signal depends on whether the method is supervised, unsupervised, or reinforcement-based.

#### Supervised learning

Each training example has an input and desired target, \\((\mathbf{x},\mathbf{t})\\). The network produces \\(\mathbf{y}\\); a difference between \\(\mathbf{t}\\) and \\(\mathbf{y}\\) provides an error signal used to adjust weights. Training aims to reduce this error. Example: labeled images paired with the correct animal class.

#### Unsupervised learning

Only inputs are supplied. The network finds regularities, representations, or clusters without a teacher indicating the correct output for each case. Similar patterns may be grouped; a sufficiently different input can lead to a new cluster, depending on the method. Example: organizing unlabeled objects by visual similarity.

#### Reinforcement learning

An agent interacts with an environment and receives evaluative feedback (reward or penalty), often delayed. A critic or reward signal indicates how good behavior is; the learner changes its policy or parameters to obtain better long-term feedback. This differs from ordinary supervised learning because the feedback is not necessarily a correct target for every input. Example: a robot learning to navigate toward a goal.

### 3.3 Learning rules

A learning rule defines when, how, and in what direction parameters change. Common rules named in the module are:

- **Hebbian rule:** strengthen a connection when its presynaptic and postsynaptic activations co-occur.
- **Perceptron rule:** adjust a classifier’s weights when its predicted class is wrong.
- **Delta / Widrow–Hoff (LMS) rule:** adjust weights in proportion to output error, typically for a linear neuron.
- **Backpropagation:** propagate output error gradients backward through differentiable layers and update weights, commonly with gradient descent.
- **Competitive learning:** units compete to represent an input; the winner (or a small winning group) adapts toward it.

These rules are not interchangeable: they use different feedback and assumptions. For example, classic Hebbian learning is correlation-based, while the perceptron rule uses a label and mistake signal.

**Stopping training.** Common criteria include a fixed epoch limit; training error below a chosen tolerance; no improvement on validation data (early stopping, which helps limit overfitting); or parameter/gradient changes becoming very small. In practice, combine a maximum limit with a meaningful validation criterion. Low training error alone does not ensure good performance on new data.

### 3.4 Epoch, batch size, momentum, vigilance

- **Epoch count:** number of complete passes over training data. Too few epochs can underfit; too many can overfit. Monitor validation performance.
- **Batch size:** number of examples used to calculate an update. Batch uses the whole set per update; stochastic uses one example; mini-batch uses a subset. The lecture suggests 32 as a possible starting point and trying values such as 32, 64, 128, or 256, but the best choice depends on data and hardware.
- **Momentum \\(\alpha\\):** carries some previous update into the current update to smooth oscillations and potentially speed convergence. One common gradient-descent form is \\(\Delta w^{(k)}=-\eta\nabla E^{(k)}+\alpha\Delta w^{(k-1)}\\). Here \\(\eta\\) is learning rate and \\(0\le\alpha<1\\) is a usual range; exact conventions vary.
- **Vigilance:** in Adaptive Resonance Theory (ART), controls how similar an input must be to an existing category for it to be assigned there. Higher vigilance usually produces more, finer categories; lower vigilance permits broader categories. The slide gives a typical range of 0.7–1, but actual definitions and ranges depend on the ART variant.

## 4. Activation functions

An **activation function** maps net input \\(z\\) to output \\(y=f(z)\\). It may impose a threshold, bound an output, or introduce nonlinearity. Nonlinearity is essential for a multilayer network to learn nonlinear decision boundaries: stacking linear functions alone still produces a linear function.

| Function                 | Definition (one common convention)                                                     | Output/range and use                                                                          |
| ------------------------ | -------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Identity / linear        | \\(f(z)=z\\)                                                                           | Real-valued; often used at regression output. A network with only these units remains linear. |
| Binary step              | \\(f(z)=1\\) if \\(z\ge\theta\\), else 0                                               | \\(\{0,1\}\\); threshold logic and classic perceptrons.                                       |
| Bipolar step             | \\(f(z)=1\\) if \\(z\ge\theta\\), else \\(-1\\)                                        | \\(\{-1,+1\}\\); bipolar logic/classification.                                                |
| Ramp / saturating linear | 0 below lower bound, linear between bounds, 1 above upper bound (or a bipolar variant) | Bounded, piecewise linear approximation. State the exact bounds/convention.                   |
| Logistic sigmoid         | \\(\sigma(z)=\frac{1}{1+e^{-z}}\\)                                                     | \\((0,1)\\); smooth binary-score output. Derivative \\(\sigma(z)(1-\sigma(z))\\).             |
| Bipolar sigmoid / tanh   | \\(\tanh(z)=\frac{e^z-e^{-z}}{e^z+e^{-z}}\\)                                           | \\((-1,1)\\); zero-centered smooth output. Derivative \\(1-\tanh^2(z)\\).                     |
| ReLU                     | \\(\max(0,z)\\)                                                                        | \\([0,\infty)\\); common hidden-layer activation.                                             |
| Leaky ReLU               | \\(z\\) if \\(z\ge0\\), else \\(\lambda z\\), small \\(\lambda>0\\)                    | Allows a small negative-side gradient.                                                        |
| Gaussian                 | \\(e^{-\frac{(z-c)^2}{2s^2}}\\), for center \\(c\\), scale \\(s>0\\)                   | Localized response; used in radial-basis models.                                              |
| Softmax                  | \\(p_i=\frac{e^{z_i}}{\sum_j e^{z_j}}\\)                                               | Multiple outputs in \\((0,1)\\) summing to 1; common multiclass output.                       |

The lecture’s “binary sigmoidal” means logistic; “bipolar sigmoidal” means tanh. Step functions are not differentiable at the threshold, so gradient-based backpropagation generally uses smooth or piecewise differentiable alternatives. Softmax is applied to a vector of class scores, not independently to each output.

### 4.1 Calculating a neuron output with sigmoid functions

Given inputs \\(x_i\\) and weights \\(w_i\\), first find \\(z=\\sum_i x_iw_i+b\\). Then:

<div class='formulabox'>

$$y_{binary}=\frac{1}{1+e^{-z}},\qquad y_{bipolar}=\tanh(z)$$

</div>

The exact relationship is \\(\tanh(z)=2\sigma(2z)-1\\), not \\(2\sigma(z)-1\\). If the same net input \\(z\\) is used, calculate \\(\sigma(z)\\) and \\(\tanh(z)\\) directly. The bipolar sigmoid convention in some texts is \\(2/(1+e^{-z})-1\\), which equals \\(\tanh(z/2)\\); check the convention shown in a particular problem.

<div class='questionbox'>

**Procedure for the slide’s three-input problem:** read the three input values, their connection weights, and any bias/threshold from the diagram; compute the weighted sum; apply the specified logistic formula for the binary sigmoid; apply the course’s stated bipolar formula (often \\(2/(1+e^{-z})-1\\), or \\(\tanh(z)\\)); report both outputs. The scanned diagram’s labels are not sufficiently clear in extracted text to safely assert its numerical inputs, so use the readable figure when solving that particular numerical exercise.

</div>

## 5. McCulloch–Pitts (MP) neuron

Proposed by Warren McCulloch and Walter Pitts in 1943, the MP neuron is an early threshold model for Boolean logic. Its output is binary. It receives excitatory and inhibitory inputs, sums excitatory input, and fires only if the excitatory total reaches a fixed threshold and no active inhibitory input vetoes firing.

For unit excitatory weights and binary inputs, a convenient rule is:
<div class='formulabox'>

\\[
y =
\begin{cases}
1 & \text{if } \sum_i x_i \ge \theta \text{ and no inhibitory input is active}, \\\\
0 & \text{otherwise}
\end{cases}
\\]

</div>
For a weighted formulation, replace the sum with \\(\sum_iw_ix_i\\). In the classic formulation, a nonzero inhibitory input prevents firing regardless of excitatory total. Some exercises encode this with a sufficiently strong negative weight; that is a simplified weighted implementation and must be interpreted with its stated threshold convention. MP neurons do not learn weights through a training algorithm: weights and threshold are selected analytically to realize a desired logic function. Excitatory weights into a neuron are often assumed equal in the basic model.

<div class='questionbox'>

### 5.1 MP logic gate construction

Use \\(y=1\\) if the stated condition holds, otherwise \\(0\\). The truth table is the quickest verification.

| Gate                  | Desired condition       | Example MP choice (binary inputs)                                                             |
| --------------------- | ----------------------- | --------------------------------------------------------------------------------------------- |
| AND                   | Both inputs are 1       | \\(w_1=w_2=1,\theta=2\\) |
| OR                    | At least one input is 1 | \\(w_1=w_2=1,\theta=1\\) |
| ANDNOT \\(A\land\neg B\\) | \\(A=1,B=0\\) | Excitatory \\(A\\), inhibitory \\(B\\); threshold 1 |
| XOR                   | Exactly one input is 1  | Not realizable by one ordinary threshold neuron; use multiple neurons or a multilayer network |

**Absolute inhibition:** for four excitatory inputs of weight 2, a threshold that fires for at least two active inputs is \\(\theta=4\\): one active gives weighted sum 2 (<4), two give 4 (fires). To enforce an active inhibitory input using the simplified weighted formulation, choose a negative inhibitory weight whose magnitude exceeds the largest possible excitatory sum (here >8, e.g. -9) and set the threshold to the desired excitatory threshold. If the model supports an explicit inhibitory veto, use that rule directly instead.

</div>

## 6. Linear separability

A binary classification problem is **linearly separable** if a hyperplane can divide the feature space so every training point lies on the side corresponding to its class. In \\(n\\) dimensions the decision boundary is an \\((n-1)\\)-dimensional hyperplane; in two dimensions it is a line, and in three dimensions a plane. A threshold neuron creates such a boundary because \\(\mathbf{w}^T\mathbf{x}+b=0\\) is a hyperplane.

AND and OR are linearly separable. XOR is not: its positive examples \\((0,1)\\) and \\((1,0)\\) occupy opposite corners, with negative examples \\((0,0)\\) and \\((1,1)\\) on the other corners, so one line cannot separate the classes. This explains the single-layer perceptron’s limitation and the need for hidden nonlinear layers.

## 7. Hebbian network

Donald Hebb’s 1949 learning principle is often summarized as “cells that fire together wire together.” If presynaptic activation \\(x_i\\) and postsynaptic activation \\(y\\) are simultaneously active, their connection is strengthened. This is a local, correlation-based rule: each connection can be updated using the activities at its own two ends.

The basic update is:

<div class='formulabox'>

$$w_i^{new}=w_i^{old}+\eta x_i y,$$

</div>

where \\(\eta\\) is an optional learning-rate scale (the slide uses the unit-rate form \\(w_i^{new}=w_i^{old}+x_iy\\)). With a bias:

<div class='formulabox'>

$$b^{new}=b^{old}+\eta y.$$

</div>

For a supervised Hebb network, the target \\(t\\) is used as output activation \\(y\\) during the update. For each training pair \\((\mathbf{x},t)\\): initialize weights/bias (often zero); set input activations to the pattern values; set output activation to target; update each weight and bias; repeat through patterns. Classic Hebbian learning is especially natural with bipolar encodings because positive and negative co-activity can strengthen or weaken a weight. Without normalization or forgetting, weights can grow without bound; the basic rule does not itself guarantee a separating solution.

### 7.1 Worked Hebb examples (bipolar encoding)

Use bipolar encoding: binary 0 becomes \\(-1\\), and binary 1 becomes \\(+1\\). Start with zero weights and bias, then process the patterns in the order shown. For each input-target pair, update with:

<div class='formulabox'>

$$w_i\leftarrow w_i+x_it,\qquad b\leftarrow b+t.$$

</div>

Predict \\(y=+1\\) when \\(w_1x_1+w_2x_2+b\ge0\\); otherwise predict \\(-1\\).

<div class='questionbox'>

**Implement the AND gate using the Hebb rule.** The ordered bipolar inputs and targets are:

| \\(x_1\\) | \\(x_2\\) | Target \\(t\\) | Net input \\(w_1x_1+w_2x_2+b\\) | Output |
|---:|---:|---:|---:|---:|
| −1 | −1 | −1 | −6 | −1 |
| +1 | −1 | −1 | −2 | −1 |
| −1 | +1 | −1 | −2 | −1 |
| +1 | +1 | +1 | +2 | +1 |

Summing the Hebb updates gives \\(w_1=2,\;w_2=2,\;b=−2\\). The outputs match the bipolar AND truth table.

</div>

<div class='questionbox'>

**Implement the OR gate using the Hebb rule.** The inputs are in the same order; the targets are \\((-1,+1,+1,+1)\\).

| \\(x_1\\) | \\(x_2\\) | Target \\(t\\) | Net input \\(w_1x_1+w_2x_2+b\\) | Output |
|---:|---:|---:|---:|---:|
| −1 | −1 | −1 | −2 | −1 |
| +1 | −1 | +1 | +2 | +1 |
| −1 | +1 | +1 | +2 | +1 |
| +1 | +1 | +1 | +6 | +1 |

The Hebb updates give \\(w_1=2,\;w_2=2,\;b=2\\). These outputs match the bipolar OR truth table.

</div>

The basic Hebb rule is correlation based. Its result depends on the chosen encoding, initial values, pattern order, and update convention; always verify the final outputs against the desired truth table.

Variants named in the module include **signal Hebbian learning**, **differential Hebbian learning**, and **stochastic Hebbian learning**. They modify what signal, change over time, or probabilistic event drives the association update.

## 8. Perceptron networks

### 8.1 Structure and operation

The perceptron is a supervised linear classifier. The original perceptron description distinguishes:

- **Sensory/input units**, which receive the pattern.
- **Associator units**, which may form intermediate features in a perceptron architecture.
- **Response/output units**, which produce a class response.

In the simple trainable perceptron, an input vector connects to an output unit through trainable weights. Some historical diagrams include fixed random connections from sensory to associator units and trainable connections from associator to response units. Do not confuse that particular architecture with the general modern use of “perceptron” for a single threshold unit.

For one output, compute \\(z=\mathbf{w}^T\mathbf{x}+b\\), then classify with a step function. A common binary version is 1 if \\(z\ge0\\), otherwise 0; a bipolar version uses \\(+1\\) and \\(-1\\). A multiclass perceptron computes scores \\(z_k=\mathbf{w}_k^T\mathbf{x}+b_k\\) and predicts the class with the highest score.

### 8.2 Perceptron learning rule

For binary targets/outputs in \\(0/1\\), a standard update for a misclassified example is:

<div class='formulabox'>

$$\mathbf{w}^{new}=\mathbf{w}^{old}+\eta(t-y)\mathbf{x},\qquad b^{new}=b^{old}+\eta(t-y).$$

</div>

Here \\(t,y\in\{0,1\}\\), and \\(\eta>0\\) is the learning rate. Equivalently, an implementation can update only on a mistake: add \\(\eta\mathbf{x}\\) for a missed positive and subtract \\(\eta\mathbf{x}\\) for a false positive. For bipolar targets, a common mistake-only update is \\(\mathbf{w}\leftarrow\mathbf{w}+\eta t\mathbf{x}\\), \\(b\leftarrow b+\eta t\\), when \\(y\ne t\\). Conventions differ in whether bias is represented as an extra input \\(x_0=1\\) with weight \\(w_0=b\\).

**Training algorithm (single output):** initialize weights and bias; for each labeled pattern, calculate \\(y\\); compare with target \\(t\\); update on an error; pass through the patterns repeatedly; stop after convergence or another stopping criterion. **Testing:** freeze learned parameters, calculate output for each test input, decode the class, and compare predictions with known labels only when labels are available. Do not update weights on test examples.

**Multiple classes:** use one output unit per class (often one-hot targets). Calculate every output score; choose the maximum-score class. A common multiclass mistake update increases the correct class’s weights and decreases the predicted class’s weights, each in proportion to the input. Exact update details depend on the coding convention.

### 8.3 Convergence theorem and limitations

The perceptron convergence theorem states that if a finite training set is linearly separable, the perceptron learning rule will find a separating weight vector after a finite number of updates (under the theorem’s standard assumptions). It does not promise convergence when the data are not linearly separable, nor does it guarantee the best margin or generalization.

Limitations:

1. A hard-limit perceptron produces discrete classes rather than a calibrated continuous probability.
2. A single layer represents only linear decision boundaries.
3. If examples are not linearly separable, ordinary perceptron training may continue cycling and cannot classify every training vector correctly.
4. Performance depends on representation, data quality, and training procedure.

Applications cited in the slides include handwritten character recognition, autonomous driving, compression/redundancy removal, and time-series prediction such as weather, climate, markets, exchange rates, and passenger counts. These are broad application areas; practical systems generally use architectures and safeguards beyond a basic perceptron.

## 9. Multilayer perceptron (MLP)

An **MLP** is a feed-forward network with an input layer, one or more hidden layers, and an output layer. Each unit typically computes a weighted sum and nonlinear activation. The hidden layers learn intermediate representations; the output layer maps those representations to the desired prediction. In standard usage, “MLP” usually means fully connected feed-forward layers, though variants are possible.

For layer \\(l\\):

<div class='formulabox'>

$$\mathbf{z}^{(l)}=W^{(l)}\mathbf{a}^{(l-1)}+\mathbf{b}^{(l)},\qquad\mathbf{a}^{(l)}=f^{(l)}(\mathbf{z}^{(l)}),$$

</div>

with \\(\mathbf{a}^{(0)}=\mathbf{x}\\). Hidden layers need nonlinear activations if the network is to model nonlinear functions. Output activation depends on the task: sigmoid for binary classification, softmax for mutually exclusive multiclass classification, or often identity for regression.

### 9.1 Backpropagation overview

Backpropagation efficiently calculates how each weight contributed to a differentiable loss. It is usually paired with gradient descent or an optimizer.

1. **Forward pass:** calculate activations layer by layer to get prediction \\(\hat{\mathbf{y}}\\).
2. **Loss:** compare prediction with target using a task-appropriate loss (e.g. squared error or cross-entropy).
3. **Backward pass:** use the chain rule to calculate loss gradients with respect to each layer’s weights and biases.
4. **Update:** for gradient descent, \\(W\leftarrow W-\eta\,\partial L/\partial W\\), \\(b\leftarrow b-\eta\,\partial L/\partial b\\), possibly adding momentum.
5. Repeat over mini-batches/epochs, monitor validation performance, and stop according to a criterion.

Backpropagation is a gradient-calculation method, not itself a particular network architecture. It requires differentiable activations/loss (or usable subgradients) and can face issues such as vanishing/exploding gradients or overfitting; initialization, normalization, architecture, and optimization choices matter.

<div class='questionbox'>

### 9.2 Why an MLP can represent XOR

XOR is not separable by a single line, but hidden units can create intermediate boundaries and combine them. With binary inputs, one construction is:

<div class='formulabox'>

$$h_1=\operatorname{step}(x_1+x_2-0.5)=x_1\lor x_2,\quad h_2=\operatorname{step}(x_1+x_2-1.5)=x_1\land x_2,$$

</div>

<div class='formulabox'>

$$y=\operatorname{step}(h_1-h_2-0.5)=h_1\land\neg h_2=x_1\oplus x_2.$$

</div>

This is a two-hidden-feature construction using step units; a trainable MLP can learn a corresponding solution with suitable hidden units and training. It illustrates the role of the hidden layer rather than prescribing the only possible weights.

</div>

## 10. Quick review and exam checklist

- Define hard and soft computing, then compare input assumptions, models, and kinds of result.
- Name and explain neural networks, fuzzy logic, evolutionary computation/GA, probabilistic reasoning, and hybrid systems; give application examples.
- Draw the biological neuron and map dendrite, synapse, soma, axon, and threshold to the ANN input, weight, summation, output, and activation.
- For any neuron problem, state the threshold/bias convention, compute \\(z=\sum_iw_ix_i+b\\), and apply the requested activation function.
- Distinguish feed-forward from recurrent architecture and supervised, unsupervised, and reinforcement learning.
- Explain weights, bias, threshold, momentum, vigilance, epochs, and batch size.
- Give activation formulas and ranges; explain why hidden nonlinearities are needed.
- For MP gates, write a truth table and verify every input combination. Remember XOR cannot be done with one threshold unit.
- State the Hebb update and show pattern order, coding, bias update, and output convention in a calculation.
- State the perceptron update, describe training and testing, and state the convergence theorem’s linear separability condition.
- Explain MLP layers and the forward/loss/backpropagation/update training cycle; use XOR to explain why hidden layers matter.

### Common notation and reasoning errors

- Mixing binary (0/1) with bipolar (-1/+1) targets in the same update without converting.
- Treating bias \\(b\\) and threshold \\(\theta\\) as having the same sign: with \\(z=\sum_iw_ix_i+b\\), threshold \\(\theta\\) corresponds to \\(b=-\theta\\).
- Calling fuzzy membership a probability.
- Assuming a perceptron can solve XOR or every nonlinear classification problem.
- Claiming the perceptron convergence theorem applies to nonseparable data.
- Calling backpropagation an activation function or an architecture; it is a gradient computation procedure used to train networks.
- Assuming the basic Hebb rule always converges to a perfect classifier. Verify the resulting outputs against the intended truth table.
