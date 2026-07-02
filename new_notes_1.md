# 1. Introduction and Coulomb's Law 

The EM force of attraction between an electron and a proton is one of the forces that holds atoms together.
Not only is the very fabric of reality dependent on EM therefore, but it is also fundamental to many other aspects of life. Electric current is the motion of charge due to EM force. Waves of EM energy are used for applications including (depending on their frequency) television, radio, xray, mobile phones, wifi, microwaves, and of course a certain rather important frequency range of EM wave is known as light!

## What is electric charge?

Atomic particles - electrons and protons - possess a property called electric charge that determines the magnitude and direction of the force between them. The electron charge is given the label 'negative', proton charge is given the label 'positive'. Similarly charged particles repel, dissimilar charges attract. In SI units, charge is measured in Coulombs (C). The charge on an electron is $-1.602 \times 10^{-19} \mathrm{C}$ and the charge on a proton is $+1.602 \times 10^{-19} \mathrm{C}$. Electric charge is therefore in multiples of $1.602 \times 10^{-19} \mathrm{C}$ (Quarks have a charge of a third of this amount, but we don't cover quarks on this course!). We will be considering point charges in units of Coulombs and will not be concerned with how these point charges are formed, but you should bear in mind that one Coulomb is a very big unit of charge!

## What is electric force?

Point charges exert an equal and opposite force on each other which is proportional to the product of their respective electric charges, inversely proportional to the square of the distance between them, and in the direction of the straight line between them. This was determined experimentally as Coulomb's Law:-

$$
\mathbf{F}=\frac{q_{1} q_{2}}{4 \pi \epsilon_{r} \epsilon_{0} r^{2}} \hat{\mathbf{r}}
$$

![img-0.jpeg](img-0.jpeg)

- $q_{1}$ and $q_{2}$ are the values of the charges - sign matters, so the direction of the force shown in the diagram is that seen when the numerator in Coulomb's Law is positive. If the charges were of opposite signs, the numerator would be negative, and the forces would be attractive.
- $\hat{\mathbf{r}}$ is the unit vector along the straight line between the charges. For this to make sense vectorially, if the unit vector is chosen as pointing from $q_{1}$ to $q_{2}, \mathbf{F}$ in Coulomb's Law is defined as $\mathbf{F}_{\mathbf{2 1}}$ ie - the force on $q_{2}$ due to $q_{1}$, and $\mathbf{F}_{\mathbf{1 2}}$ if the unit vector is chosen in the opposite direction.
- $\epsilon_{0}$ is the permittivity of free space and is equal to $8.854 \times 10^{-12}$ Farads $/$ metre $\left(C^{2} / N m^{2}\right)$.
- $\epsilon_{r}$ is the relative permittivity, or dielectric constant, of the material surrounding the charges. $\epsilon_{r}=1$ for a vacuum, approximately 1 for air, and in general for dielectric materials (more on these later), $\epsilon_{r}=n^{2}$, where n is the refractive index. $\epsilon_{r}$ has no units. The product $\epsilon_{r} \epsilon_{0}$ can be written as just $\epsilon$.

# 2. Electric field and electric field strength 

The electric force is an example of 'action at a distance'. To help with the mathematical analysis of systems of charges and the respective forces experienced, the concept of electric field is introduced. The Coulomb's Law interaction between two charges can then be broken down into two stages.
The first stage is to define, for just one charge (say $q_{1}$ ), the region of its influence in space and to define at each point in that space a vector quantity called its electric field strength $\mathbf{E}$.
We will define the electric field strength due to $q_{1}$ as $\mathbf{E}_{\mathbf{1}}$. $\mathbf{E}_{\mathbf{1}}$ is a function of position in space - this could, for example, be defined with reference to cartesian co-ordinates $\mathbf{E}_{\mathbf{1}}(x, y, z)$, or function of position vector $\mathbf{r}$ (relative to the position of $q_{1}$ ) $\mathbf{E}_{1}(\mathbf{r})$.
The direction and magnitude of $\mathbf{E}_{\mathbf{1}}$ at any position $\mathbf{r}$ is the direction and magnitude of the force a test charge (say $q_{t}$ ) would feel if placed there, divided by the value of $q_{t}$. In other words, the force per unit charge.
Defining the force on the test charge due to $q_{1}$ as $\mathbf{F}_{\mathbf{t 1}}, \mathbf{E}_{\mathbf{1}}$ is defined for every position $\mathbf{r}$ at which $q_{t}$ could be placed:-

$$
\begin{gathered}
\mathbf{E}_{\mathbf{1}}=\frac{\mathbf{F}_{\mathbf{t} \mathbf{1}}}{q_{t}} \\
\mathbf{E}_{\mathbf{1}}=\frac{q_{1} q_{t}}{4 \pi \epsilon r^{2}} \frac{1}{q_{t}} \hat{\mathbf{r}} \\
\mathbf{E}_{\mathbf{1}}=\frac{q_{1}}{4 \pi \epsilon r^{2}} \hat{\mathbf{r}}
\end{gathered}
$$

![img-1.jpeg](img-1.jpeg)

The diagram above shows sample vectors of $\mathbf{E}_{\mathbf{1}}$. Each vector shown gives the magnitude and direction of the electric field strength found at the position in space at the base of the vector arrow. The magnitude is inversely proportional to $r^{2}$ and the direction points away from the charge. Remember that the vector arrows do NOT represent a physical displacement.
However, $q_{t}$, as it is not zero Coulombs, will produce its own electric field which will superimpose with the $q_{1}$ 's electric field. Therefore, to be more rigorous in the definition of the electric field strength solely due to charge $q_{1}$ :-

$$
\mathbf{E}_{\mathbf{1}}=\lim _{q_{t} \rightarrow 0} \frac{\mathbf{F}_{\mathbf{t} \mathbf{1}}}{q_{t}}
$$

The second stage, to find the force on a charge (say $q_{2}$ ) placed within the electric field $\mathbf{E}_{\mathbf{1}}$ is to multiply the value of the charge $q_{2}$ by the electric field of $q_{1}$ ie $\mathbf{F}_{\mathbf{2 1}}=q_{2} \mathbf{E}_{\mathbf{1}}$. The units of $\mathbf{E}$ are Newtons/Coulomb or Volts/metre.
In certain circumstances, $\mathbf{E}$ may also be a function of time $t$. If it is not changing with respect to time, $\mathbf{E}$ is said to be electrostatic.

# 3. Electric field lines 

Electric field lines help in the visualization of electric field. Continuous lines with arrows to represent direction are drawn that are at all places tangential to and in the direction of the electric field strength. This means that they can never intersect except at points of zero electric field, as this would imply the the electric field vector at the intersection point was pointing in two directions at the same time.
![img-2.jpeg](img-2.jpeg)

The lines therefore point away from positive charge, and towards negative charge. If lines are close together, this indicates that the electric field strength is large in magnitude, and if spaced further apart, the electric field strength is lower. There is no fixed proportional relationship between the distance between the lines and the electric field strength, rather the appropriate proportional spacing should be used for a nice clear diagram!
Of course, if equally spaced radiating lines from a point charge are drawn in 2 d , the spacing does not increase with $r^{2}$ and so does not accurately represent the field strength, but this is usually ignored for the sake of the diagram. To be an accurate representation, equally spaced lines would have to be drawn in 3 d - not an easy task!
The diagram below shows field lines between equal and opposite charges, and equal positive charges.
![img-3.jpeg](img-3.jpeg)

# 4. Superposition principle 

If we have more than one charge acting on a test charge, their Coulomb forces sum vectorially - ie forces sum linearly. This implies the same therefore for electric field.
![img-4.jpeg](img-4.jpeg)

This can be expressed mathematically as:-

$$
\mathbf{E}_{\text {res }}=\sum_{n} \mathbf{E}_{\mathbf{n}}=\frac{1}{4 \pi \epsilon} \sum_{n} \frac{q_{n} \hat{\boldsymbol{r}}_{\mathbf{n}}}{r_{n}^{2}}
$$

## 5. Electric flux

# Flux

In general, if there is a fluid flowing which has a vector velocity field $\mathbf{u}(x, y, z) \mathrm{m} / \mathrm{s}$ (ie $\mathbf{u}$ gives the velocity of the fluid in direction and magnitude at every point in space) then we can define a quantity called the flux of that fluid through a given area $A$. The flux is defined as the volume of fluid per second (volume flow rate) through $A$ and is often given the symbol $\Phi$.
The flux is found by integrating the component of the velocity field that is perpendicular (normal) to $A$ over the entire $A$. Flux is a scalar, not a vector, and is defined as the value of the volume flow rate through the area.
![img-5.jpeg](img-5.jpeg)

In the simple example above, assuming the x -component of velocity $u_{x}$ is constant over area $A$, the volume flow rate through the area $A$ is given by $\Phi=u_{x} A$ in $m^{3} / s$.
![img-6.jpeg](img-6.jpeg)

In the second example above, the same flux is passing through area $A_{1}$ and $A_{2}$, even though $A_{2}$ is larger in area than $A_{1} . A_{2}$ 's area, when projected perpendicularly on to the flow, is the same as $A_{1}$. The projected area is $A_{2} \cos (\theta)$. The flux can then be expressed mathematically as $A_{2} \hat{\mathbf{n}} . \mathbf{u}$, where $\hat{\mathbf{n}}$ is the normal vector to $A_{2}$.Another way of thinking about this is to say that only the component of $\mathbf{u}$ perpendicular to $A_{2}$ passes through the area, any tangential flow to $A_{2}$ is not passing through $A_{2}$. In this case, the expression is exactly the same $\Phi=A_{2} \hat{\mathbf{n}} . \mathbf{u}$.

# Vector area 

To aid in the calculation of flux, engineers use a quantity called 'vector area'. If we have a (flat) area $A$, the vector area has the magnitude of the size of area and the direction is that of the normal vector to the area. This is usually defined for small elemental areas $d A$, as larger areas considered in problems may not be flat, and the vector direction cannot be defined.
![img-7.jpeg](img-7.jpeg)

The vector area for $d A$ shown, is $d A \hat{\mathbf{n}}$, and is usually denoted $\mathbf{d A}$
Flux through larger, non-flat areas, however, can be taken into account by summing (integrating) the flux through the elemental vector areas over the larger area. If we are summing over a closed area (ie no unconnected edges - eg a cube or a sphere) the normal vector is taken to be outwards at all points. The total flux of fluid through an area $A$ can therefore be written as follows, where the integral sums all of the small elemental areas making up $A$ :-

$$
\int_{A} \mathbf{u} \cdot \mathbf{d A}
$$

![img-8.jpeg](img-8.jpeg)

If the area $A$ is closed, this is written as:-

$$
\oint_{A} \mathbf{u} \cdot \mathbf{d} \mathbf{A}
$$

# Electric flux

Electric flux is defined in the same way and the concept is the same, even though electric field is not a fluid velocity. The electric flux through an area $d A$ is therefore:-

$$
\Phi_{E}=\hat{\mathbf{n}} \cdot \mathbf{E} d A=\mathbf{E} \cdot \mathbf{d A}
$$

Intuitively, this can be thought of as proportional to the number of field lines that pass through area $A$. Even though there is nothing flowing through the surface, electric flux is a concept useful in analysis of electric fields.

# 6. Gauss's Law for electric field 

We will now find the electric flux passing through an imaginary spherical surface area with a positive point charge $q$ at its centre.
![img-9.jpeg](img-9.jpeg)

Simplifications due to symmetry can be made as :-

1. all elemental areas $\mathbf{d A}$ over the sphere are in the same direction as the electric field generated by the charge.
2. the magnitude of the electric field is the same at a constant radius $r$.

The electric flux through an elemental surface is E.dA, which, due to simplifications 1 and 2 can be written as $E_{r} d A$, where $E_{r}$ is the electric field at radius $r$.
The total flux through the spherical surface is therefore:-

$$
\oint_{A} \mathbf{E} \cdot \mathbf{d} \mathbf{A}=E_{r} A=\frac{q}{4 \pi \epsilon r^{2}} 4 \pi r^{2}=\frac{q}{\epsilon}
$$

Note that the radius of the sphere didn't matter in the calculation as $r$ cancelled. This means that the same flux passes through the surface no matter what the radius.
More than that, however, the position of the charge within the surface doesn't matter either.
![img-10.jpeg](img-10.jpeg)

The diagram show the charge moved from the centre a certain distance. As the radius of the sphere does not affect the amount of flux passing through the surface, the same flux passes through area $d A_{3}$ as passes through area $d A_{1}$ and the same flux passes through area $d A_{4}$ as $d A_{2}$. The flux for the entire surface area is found by integrating $A_{1}+A_{2}$ by sweeping angle $d \theta$ through $\pi$ radians for each incremental change of angle $d \phi$ and by then sweeping $\phi$ over $\pi$ radians to cover the entire spherical surface).Also, we demonstrated earlier that flux passing through an area whose normal was not parallel to the field was the same as the projection of that area onto the area whose normal was parallel. This means that the shape of the surface doesn't matter either - it could be a cube, or any other closed area, we would still get the same result. Also, as charges sum linearly:-

$$
\oint_{A} \mathbf{E} \cdot \mathbf{d} \mathbf{A}=\frac{q_{e n c}}{\epsilon}
$$

where $q_{\text {enc }}$ is the total charge enclosed by the closed surface chosen, which can be any shape. This is Gauss's Law for electric field - if we know the charge by a surface we can use it to find the electric field at the surface due to that charge, and vice-versa - if we know the electric field over a surface, we can calculate the charge enclosed.

As the distribution of the charge within the Gaussian surface does not matter, only the total amount of enclosed charge, we can generalize by considering charge density within the closed surface $\rho(x, y, z)$, measured in $C / m^{3}$. If we take the volume integral of charge density, we will get the total enclosed charge:-

$$
\oint_{A} \mathbf{E} \cdot \mathbf{d} \mathbf{A}=\int_{V} \frac{\rho}{\epsilon} d V
$$

Gauss's Law for electric field is one of four equations known as Maxwell's Equations. The other three are Gauss's Law for magnetic field, Ampere's Law and Faraday's Law, which we will cover later in the course, and they apply in all cases.
Note:-

1. The symmetry of the surface area chosen helped greatly. When solving problems, try and choose a surface that is appropriate to the geometry- ie that its vector areas normals are parallel to $\mathbf{E}$.
2. $q_{e n c}$ is the total enclosed charge, which is the algebraic sum $\sum_{n} q_{n}$. Any positive charge adds to the charge enclosed and negative charge will subtract.
3. When the surface encloses no charge, the flux in is equal to the flux out and there is no net flux out of the surface.
4. Gauss's Law gives the electric field at the surface due to the enclosed charge. The actual electric field at the surface may be different due to external charges, but they don't contribute to the net outward flux from the surface.

# 7. Gauss's Law in differential form 

Gauss's law in integral form above applies to a finite volume contained within a finite closed surface. However, we will now find a relationship between the instantaneous value of charge density at a particular point in space and its effect on the electric field at that point. To get to this relationship, we recall the Divergence Theorem:-
For a surface $A$ enclosing a volume $V$ in a vector field $\mathbf{F}$ :-

$$
\int_{V} \nabla \cdot \mathbf{F} d V=\oint_{S} \mathbf{F} \cdot \mathbf{d} \mathbf{A}
$$

The integral throughout the volume $V$ of the divergence of $\mathbf{F}$ (ie $\nabla . \mathbf{F}$ ) is equal to the integral over the entire closed surface containing $V$ of the component of $\mathbf{F}$ normal to the surface. We recognize that if we divide the volume into infinitesimal cubes, the flux OUT of one cube passes IN to the surrounding cubes, apart from at the surface of the volume, where the flux passes out of the enclosing surface. Therefore, summing the divs of each infinitesimal cube within the volume results in only the flux out of the enclosing surface area.Taking Gauss's Law in integral form from above:-

$$
\oint_{A} \mathbf{E} \cdot \mathbf{d} \mathbf{A}=\int_{V} \frac{\rho}{\epsilon} d V
$$

Applying the divergence theorem to the left hand side:-

$$
\oint_{A} \mathbf{E} \cdot \mathbf{d} \mathbf{A}=\int_{V} \nabla \cdot \mathbf{E} d V=\frac{1}{\epsilon} \int_{V} \rho d V
$$

As this equates two indefinite integrals over the same volume V , and as V is general and not specifically defined, this is an identity. Therefore the integrands must themselves be equal:-

$$
\nabla \cdot \mathbf{E}=\frac{\rho}{\epsilon}
$$

This is Gauss's Law for electric field - the divergence of the electric field at any point in space is proportional to the charge density at that point, by the reciprocal of the permittivity at that point. In other words, charge acts as a source or sink of electric field, and therefore electric field lines can start or end on charge.
