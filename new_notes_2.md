# 1. Electric potential difference $V_{A}-V_{B}$ 

From Notes 1, charge $q$ placed in an electric field $\mathbf{E}$ experiences a force :-

$$
\mathbf{F}_{\mathbf{e l}}=q \mathbf{E}
$$

We stop the charge from accelerating by applying an equal and opposite force $\mathbf{F}_{\text {ext }}=-\mathbf{F}_{\mathbf{e l}}$, and then move the charge a short, straight displacement $\mathbf{d l}$ ( $\mathbf{d l}$ is short enough that the electric force does not change over its length). Depending on whether dl has a component against the electric force, or with the electric force, we are doing work, or having work done to us respectively. The amount of work done by us is calculated as the size of the force we apply $\times$ distance moved in the direction of that force.
![img-0.jpeg](img-0.jpeg)

The total work done by us is therefore:-

$$
d W_{e x t}=\mathbf{F}_{\text {ext }} \cdot \mathbf{d l}=-\mathbf{F}_{\mathbf{e l}} \cdot \mathbf{d l}
$$

We now move the charge a larger displacement on a path that is not necessarily a straight line, from an arbitrary point B to an arbitrary point A , where the electric field may vary along the path. The path comprises a sequence of small, straight displacements dl
![img-1.jpeg](img-1.jpeg)
the total work done by us is:-

$$
W_{e x t}=\int_{B}^{A} d W_{e x t}=-q \int_{B}^{A} \mathbf{E} \cdot \mathbf{d} \mathbf{l}
$$

This is called a path integral, or line integral.
If we do work, the potential energy in the system increases - if work is done against us, the potential energy decreases. The two determining factors are :-

- do we move with or against the electric force
- the sign of the charge $q$

The potential difference $V_{A}-V_{B}$ is defined as the work done $W_{\text {ext }}$ when a charge is moved from $B$ to $A$, per unit charge:-

$$
V_{A}-V_{B}=\frac{W_{e x t}}{q}=-\int_{B}^{A} \mathbf{E} \cdot \mathbf{d} \mathbf{l}=\int_{A}^{B} \mathbf{E} \cdot \mathbf{d} \mathbf{l}
$$The potential difference $V_{A}-V_{B}$ is the potential of $A$ with respect to $B$ and is often termed the voltage of $A$ with respect to $B$. If we move in the direction against $\mathbf{E}$ we move towards increasing values of potential. If we move with $\mathbf{E}$ we move towards decreasing values of voltage.
![img-2.jpeg](img-2.jpeg)

As an example, we can find the potential difference between two points $A$ and $B$ on a radial path in the electric field due to a point charge.
![img-3.jpeg](img-3.jpeg)
$V_{A}-V_{B}=-\int_{B}^{A} \mathbf{E} \cdot \mathbf{d} \mathbf{l}=-\int_{r_{B}}^{r_{A}}\left(\frac{q}{4 \pi \epsilon r^{2}} \hat{\mathbf{r}}\right) \cdot(\hat{\mathbf{r}} d r)=-\int_{r_{B}}^{r_{A}} \frac{q}{4 \pi \epsilon r^{2}} d r=\left[\frac{q}{4 \pi \epsilon r}\right]_{r_{B}}^{r_{A}}=\frac{q}{4 \pi \epsilon}\left(\frac{1}{r_{A}}-\frac{1}{r_{B}}\right)$

# 2. Conservative nature of electrostatic field 

![img-4.jpeg](img-4.jpeg)

If we consider the path shown in the diagram, following the top of the path from A to B , the potential difference between the two ends of $\mathbf{d l}$ is given by $\mathbf{E} . \mathbf{d l}$, which is $|\mathbf{E}| d l \cos \theta$, or alternatively $|\mathbf{E}||\mathbf{d r}|$. The potential difference is therefore only a function of the radial component of displacement - if we moved the charge circumferentially, no work would be done as we would not be moving against or with the force. This means that if we travelled around the entire loop from A to B and then back to A again, we would do zero work in total as the radial position at the start and end of the loop would be the same $r_{A}$. This would apply to any closed loop chosen and is the definition of a conservative field:- $W_{A \rightarrow A}=0$. Forsome sections of the loop we may be doing work, but for other sections work would be done on us by the electric force. Around a closed loop, the work done by us against the electric force is equal to the work done on us by the electric force, resulting in zero net work done.
We can express this mathematically as:-

$$
\oint \mathbf{E} \cdot \mathbf{d l}=0
$$

The integral of an electrostatic field around a closed loop is equal to zero.

# 3. Electric potential energy 

Potential difference $V_{A}-V_{B}$ between points $A$ and $B$ in an electric field $\mathbf{E}$ was defined as the work done per unit charge moving a charge from $B$ to $A$. The potential energy of a charge $q_{1}$ within the electric field can then be defined as $U_{B}$ when it is at position $B$ and $U_{A}$ when it is at $A . q_{1}\left(V_{A}-V_{B}\right)=U_{A}-U_{B}$. We can therefore say that the change in electric potential energy of $q_{1}$ as it is moved from $B$ to $A$ is

$$
U_{A}-U_{B}=-q_{1} \int_{B}^{A} \mathbf{E} \cdot \mathbf{d l}
$$

Is the potential energy of charge $q_{1}$ ( $q_{1}$ is negative) in the diagram below increasing or decreasing? Should $\mathbf{E}$ in the calculation of $q_{1}$ 's potential energy include $q_{1}$ 's own electric field? Answer at end of notes work it out before looking!
![img-5.jpeg](img-5.jpeg)

If we have a charge $q_{1}$ in the electric field of a point charge $q$,
![img-6.jpeg](img-6.jpeg)
the work done moving the charge from $B$ to $A$ is:-

$$
U_{A}-U_{B}=q_{1} \frac{q}{4 \pi \epsilon}\left(\frac{1}{r_{A}}-\frac{1}{r_{B}}\right)
$$

Therefore, if we bring $q_{1}$ from a position where it feels no force due to $q_{1}$ (where would that be?) to a distance $r$ from $q$, the work put in, and hence the potential energy in the system of the two charges is:-

$$
U=\frac{q_{1} q}{4 \pi \epsilon r}
$$If we have a system of more than two charges, a similar analysis can be applied by bringing each charge successively from $r=\infty$ to find the total energy in the system. This example is for three charges.

Step 1

Step 2

Step 3

In step 1, we start with the first charge $q_{1}$.
In step 2, we bring $q_{2}$ from $r=\infty$ to a distance $r_{12}$ from $q_{1}$. The potential energy of the system is now:-

$$
U=\frac{q_{1} q_{2}}{4 \pi \epsilon r_{12}}
$$

In step 3, we bring $q_{3}$ from $r=\infty$ to a distance $r_{13}$ from $q_{1}$ and a distance $r_{23}$ from $q_{2} . q_{3}$ feels a force from both $q_{1}$ and $q_{2}$. The potential energy of the system is now:-

$$
U=\frac{q_{1} q_{2}}{4 \pi \epsilon r_{12}}+\frac{q_{2} q_{3}}{4 \pi \epsilon r_{23}}+\frac{q_{1} q_{3}}{4 \pi \epsilon r_{13}}
$$

# 4. Electric potential of a system of charges 

Remembering that the potential difference between two points in the electric field of a point charge was defined as a relative term:-

$$
V_{A}-V_{B}=\frac{q}{4 \pi \epsilon}\left(\frac{1}{r_{A}}-\frac{1}{r_{B}}\right)
$$

we can define zero potential at any point we like in our system and the potential elsewhere in the system is measured relatively. We can say then the potential at a distance $r$ from a point charge $q$ is $V=\frac{q}{4 \pi \epsilon r}$ if we define the potential at $r=\infty$ to be zero. We can do this for point charges as the potential decreases in all directions, but could not do this for, say, an infinitely long line charge as there would be charge at infinity. Any non-infinite distribution of charge would look like a point charge if we were a long way away. An infinite line charge would still look like a line charge if we were a long way away.If we have a system of point charges, the total potential at a point $P$, taking $V=0$ at $r=\infty$, is:-

$$
V_{P}=\frac{1}{4 \pi \epsilon} \sum_{n} \frac{q_{n}}{r_{n}}
$$

For a continuous distribution of charges - for example, a line charge as shown below - we could write this as

$$
V_{P}=\frac{1}{4 \pi \epsilon} \int \frac{d q}{r}=\frac{1}{4 \pi \epsilon} \int \frac{\lambda d y}{r}
$$

Units are: $U$ potential energy - Joules, $V$ potential - Volts.
Units for electric field can be expressed as $\mathrm{V} / \mathrm{m}$. This can be seen from the following:-

$$
V_{A}-V_{B}=\int_{B}^{A} d V=-\int_{B}^{A} \mathbf{E} \cdot \mathbf{d} \mathbf{l}
$$

Therefore $d V=-\mathbf{E} . \mathbf{d} \mathbf{l}=-E_{x} d x-E_{y} d y-E_{z} d z$. To simplify the geometry, if $\mathbf{E}$ pointed, for example, only in the x-direction $\left(E_{y}=E_{z}=0\right) d V=-E_{x} d x$, or $\frac{d V}{d x}=-E_{x}$, so the electric field is the negative of the gradient of the potential.
If a charge having the same size of charge as an electron (eg an electron!) $1.602 \times 10^{-19} \mathrm{C}$ moves across a potential difference of one volt, the change in energy is one electron-Volt $1 e V=1.602 \times 10^{-} 19 \mathrm{~J}$.# 5. Equipotentials 

If lines are drawn linking all points having the same potential, these are known as equipotential lines. For example, for a point charge, some electric field lines and some equipotentials are shown below:-
![img-7.jpeg](img-7.jpeg)

Equipotentials for a point charge will of course be spherical surfaces with the charge at the centre, as the potential is given by $V=\frac{q}{4 \pi r r}$ (with $V=0$ defined at $r=\infty$ ) - and all positions with the same value of $r$ will have the same potential as each other. Like field lines, there is no fixed rule for the distance between the equipotentials, but to be consistent, it is wise to draw them at equally spaced values of potential that make a nice diagram, or at values of potential that are significant to the system being analyzed.
Equipotentials are therefore similar to contour lines on a map - joining positions of the same altitude. If a charge was moved along an equipotential no work would be done at any stage and the potential energy would not change.
As $V_{A}-V_{B}=-\int_{B}^{A} \mathbf{E} . \mathbf{d l}$, if the potential does not change, $\mathbf{d l}$ must be at right angles to $\mathbf{E}$, and so equipotential lines are always perpendicular to field lines. Similarly, equipotentials cannot cross, or the same point would be at two different voltages, which is not possible.
Field lines and equipotentials are shown below for equal and opposite charges.
![img-8.jpeg](img-8.jpeg)# 6. Potential in differential form. Poisson's and Laplace's Equations 

![img-9.jpeg](img-9.jpeg)

We previously found that:-

$$
V_{B}-V_{A}=-\int_{A}^{B} \mathbf{E} \cdot \mathbf{d l}
$$

As we did for electric flux, we can try and find an expresion of electrical potential at an instant point in space. If we consider the potential difference between two points very close together - ie over a small distance $\mathbf{d l}$ - small enough that the electric field $\mathbf{E}$ is considered constant across it:-

$$
d V=-\mathbf{E} \cdot \mathbf{d l}
$$

We can perform the dot product on the right hand side using Cartesian components, and $d V$ can be expanded into its three components using the laws of partial differentiation:-

$$
\frac{\partial V}{\partial x} d x+\frac{\partial V}{\partial y} d y+\frac{\partial V}{\partial z} d z=-\left(E_{x} d x+E_{y} d y+E_{z} d z\right)
$$

And then by direct comparison of terms on each side, we can say that:-

$$
\frac{\partial V}{\partial x}=-E_{x}, \frac{\partial V}{\partial y}=-E_{y}, \frac{\partial V}{\partial z}=-E_{z}
$$

Thus:-

$$
\nabla V=-\mathbf{E}
$$

This means that the electrical field can be found as the gradient of a scalar field of potential.
The scalar potential field is extremely useful for finding the electric field when boundary conditions of voltage are known. The potential field has to match the voltage levels at boundaries. Gauss's Law is useful for finding $\mathbf{E}$ under symmetrical conditions, but for arbitrary geometries, it would be very useful to have an analytical approach. This is provided for us by combining Gauss's Law $\nabla \cdot \mathbf{E}=\frac{\rho}{\epsilon}$ and $\nabla V=-\mathbf{E}:-$

$$
\begin{gathered}
\nabla \cdot(\nabla V)=-\frac{\rho}{\epsilon} \\
\nabla^{2} V=-\frac{\rho}{\epsilon}
\end{gathered}
$$

This is known as Poisson's Equation for electrostatic fields. Under conditions of zero net free charge, Poisson's equation becomes:-

$$
\nabla^{2} V=0
$$

This is known as Laplace's Equation for electrostatic fields.
The same analysis applies to magnetostatic fields, except that magnetic charge doesn't exist (or at least hasn't been found yet) so:-

$$
\nabla^{2} V_{m}=0
$$

, where $V_{m}$ is the magentic scalar potential.The power of Laplace's and Poisson's equations is that the potential and thus electric field can be found analytically by solving a second order PDE, and then applying boundary conditions. As both equations are linear, we can also apply the principle of superposition.
(Answer:The potential energy of $q_{1}$ is decreasing - it is moving against the electric field, but it is a negative charge - it is doing work on us. We don't include the electric field from $q_{1}$ - a charge does not apply a force to itself).

Notes:E.M. Drakakis, M.Holloway