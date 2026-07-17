# RATIONAL KERNEL-BASED INTERPOLATION FOR COMPLEX-VALUED FREQUENCY RESPONSE FUNCTIONS∗

JULIEN BECT‡, NIKLAS GEORG§, ULRICH ROMER ¨ †, AND SEBASTIAN SCHOPS ¨ §

Abstract. This work is concerned with the kernel-based approximation of a complex-valued function from data, where the response function of a partial differential equation in the frequency domain is of particular interest. In this setting, kernel methods are employed more and more frequently, however, standard kernels do not perform well. Moreover, the role and mathematical implications of the underlying pair of kernels, which arises naturally in the complex-valued case, remain to be addressed. We introduce new reproducing kernel Hilbert spaces of complex-valued functions, and formulate the problem of complex-valued interpolation with a kernel pair as minimum norm interpolation in these spaces. Moreover, we combine the interpolant with a low-order rational function, where the order is adaptively selected based on a new model selection criterion. Numerical results on examples from different fields, including electromagnetics and acoustics examples, illustrate the performance of the method in comparison to available rational approximation methods.

Key words. Complex-valued kernel methods, dynamical systems, frequency response function, model selection, rational approximation

AMS subject classifications. 65N99, 60G15, 46E22

1. Introduction. We consider dynamical systems of the form

$$
\mathbf { M } \ddot { \mathbf { u } } ( t ) + \mathbf { D } \dot { \mathbf { u } } ( t ) + \mathbf { K } \mathbf { u } ( t ) = \mathbf { g } ( t ) ,\tag{1.1}
$$

to be endowed with initial conditions and K, D, $\mathbf { M } \in \mathbb { R } ^ { n _ { h } \times n _ { h } } , \mathbf { u } ( t ) , \mathbf { g } ( t ) \in \mathbb { R } ^ { n _ { h } }$ . We are in particular interested in approximating scalar time-dependent quantities derived from the solution, of the form

$$
f ( t ) = \mathbf { j } ^ { \mathrm { T } } \mathbf { u } ( t ) , \qquad \mathbf { j } \in \mathbb { R } ^ { n _ { h } } ,\tag{1.2}
$$

which are commonly used to assess engineering designs. System (1.1) may stem from a partial differential equation after spatial discretization with $n _ { h }$ degrees of freedom. In a mechanics context, K, D, M are referred to as stiffness, damping and mass matrix, but problems arising in many areas of science and engineering can be brought into this form. Our numerical results will cover electromagnetic and acoustic field problems in particular. In view of the linearity of the equation, a frequency domain analysis is often adopted. Assuming for simplicity that u and u˙ vanish at $t = 0$ , the (one-sided) Laplace transform of (1.1)–(1.2) with respect to the time variable t is

$$
\begin{array} { c } { { \left( s ^ { 2 } \mathbf { M } + s \mathbf { D } + \mathbf { K } \right) \hat { \mathbf { u } } ( s ) = \hat { \mathbf { g } } ( s ) , } } \\ { { \hat { f } ( s ) = \mathbf { j } ^ { \mathrm { T } } \hat { \mathbf { u } } ( s ) , } } \end{array}\tag{1.3}
$$

where s denotes the complex frequency variable, also known as the Laplace variable. Assuming a suitably normalized excitation gˆ(s), the frequency response function is defined as the value $\omega \mapsto { \hat { f } } ( \mathrm { i } \omega )$ of $\hat { f }$ on the imaginary axis, where $\omega$ is called the angular frequency, and we are typically interested more specifically in its value on a certain interval $\Omega = [ \omega _ { \mathrm { m i n } } , \omega _ { \mathrm { m a x } } ] \subseteq [ 0 , + \infty )$ . In the following, we omit explicitly indicating frequency domain variables to simplify the notation.

The location of the poles of $\hat { f }$ strongly depends on the properties of $\mathbf { K } , \mathbf { D } , \mathbf { M }$ see [41]. We assume, in particular, that no pole is placed on the frequency axis iR and that the frequency response function is holomorphic on the shifted right halfplane $\Gamma _ { \alpha } = \{ s \in \mathbb { C } \mid \Re [ s ] > - \alpha \} , \alpha > 0$ The real parts of all poles are strictly negative for instance if K, D, M are symmetric positive definite, see Section 3 of [41]. The same holds true if the homogeneous version of (1.1) is stable, in the sense that all solutions decay exponentially to zero as $t \to \infty$ . The holomorphy of response functions has recently been studied also in the context of partial differential equations, see [7, Proposition 5.3] for instance. There, the frequency response map for an acoustic scattering problem was studied and appropriate damping terms ensured a locally holomorphic response function, with a negative real part for all poles1.

Remark 1.1. The method introduced in this paper was motivated by problems of the form (1.1), but can be readily applied to the approximation of the frequency response function of any linear, time-invariant and asymptotically stable dynamical system.

Adopting a data-driven approach, (1.3) must be solved repeatedly on a set of interpolation/training points $\omega _ { i } \in \Omega$ , with $s _ { i } = \mathrm { i } \omega _ { i }$ . Numerical efficiency demands a small training set

$$
\begin{array} { r } { \left( \omega _ { i } , f ( \mathrm { i } \omega _ { i } ) \right) _ { 1 \leq i \leq n } , \quad \mathrm { w h e r e ~ } \omega _ { i } \in \Omega , f ( \mathrm { i } \omega _ { i } ) \in \mathbb { C } , i = 1 , \ldots , n . } \end{array}\tag{1.4}
$$

Hence, there is a need for accurate interpolation in the frequency domain.

The data-driven approximation of frequency response functions has attracted considerable interest in the literature, see for instance [18, 25, 30] and the references therein. Among the numerous available approaches we mention vector fitting [18] and the adaptive Antoulas-Anderson (AAA) method [30] in particular, which are widely used, state-of-the-art approximation methods.

Vector Fitting (VF) is a rational approximation technique, specifically tailored to functions in the frequency domain. It is based on a representation in terms of partial fractions as

$$
f ( \mathrm { i } \omega ) \approx \sum _ { m = 1 } ^ { M } { \frac { r _ { m } } { \mathrm { i } \omega - p _ { m } } } + d + \mathrm { i } \omega h ,\tag{1.5}
$$

where the M poles $p _ { m }$ are relocated in each iteration by solving a linear least-square problem, see [17, 18] for details. The implementation guarantees that all poles are stable, i.e. $\mathcal { R } [ p _ { m } ] < 0$ , and are either real or come in complex-conjugate pairs.

The AAA method [30] employs the barycentric interpolation

$$
f ( \mathrm { i } \omega ) \approx r ( \omega ) = \frac { n ( \omega ) } { d ( \omega ) } = \frac { \sum _ { j \in J } \frac { w _ { j } f ( \mathrm { i } \omega _ { j } ) } { \omega - \omega _ { j } } } { \sum _ { j \in J } \frac { w _ { j } } { \omega - \omega _ { j } } } ,\tag{1.6}
$$

where $J \subseteq \{ 1 , \ldots , n \}$ has cardinality m. The rational function in (1.6) is of type $( m - 1 , m - 1 )$ , which can be seen by multiplying both numerator and denominator by $\Pi _ { j \in J } ( \omega - \omega _ { j } )$ Moreover, $r ( \omega _ { j } ) ~ = ~ f ( \mathrm { i } \omega _ { j } )$ for all $j \in J .$ The weights $w _ { j }$ and nodes $\omega _ { j } , j \in J ,$ , are determined adaptively in a two-step procedure, based on linear least squares problems and a greedy strategy [30].

Other data-driven approaches, related to rational interpolation and model order reduction are the Loewner framework [1] and the recent contribution [31], which employs the Heaviside representation. A Bayesian rational Polynomial Chaos-type model has been put forth in [40] to capture the effect of uncertain parameters, e.g., on frequency response functions. A complex-valued version of support vector machine regression has been presented in [42], which is restricted to the so-called circular case with a single kernel only. Complex interpolation with a pair of kernels has been addressed in [6, 35] and also from a Gaussian process regression perspective in [5, 19].

Despite recent progress with complex kernel methods, a general framework with a complete mathematical background on the underlying reproducing kernel Hilbert spaces (RKHS) is missing. In comparison to parametric rational approximation methods, e.g., AAA and vector fitting, the kernel/Gaussian process approach is appealing because of its principled statistical foundations, which allow for model selection, uncertainty quantification and adaptive sampling. Additionally, desired properties of the system, such as stability and causality, can be ensured during kernel design [19]. Adaptive sampling, in particular, is more involved for Loewner-type approaches. In the standard formulation of AAA, for instance, new support points are chosen from a discrete set of a priori fixed points. An exception is the recently introduced Greedytype adaptive sampling Loewner approach in [37].

In this paper, we introduce a new kernel-based interpolation method which is well adapted to frequency responses. We will put special emphasis on the complexvalued setting and show that the data are used more efficiently if a dedicated kernel method is constructed and interpolation of the real and imaginary part individually is avoided. To address problems with a few dominant poles we include a low-order rational basis into the kernel method and present a new model selection scheme. We compare our rational kernel-based interpolation method against both AAA and vector fitting and observe an improved or at least comparable performance for a variety of test cases. Finally, the paper develops the required notions of RKHS and minimum norm interpolation for complex-valued kernel methods in general.

The material is structured in the following way. In Section 2 we introduce the concept of a complex/real kernel Hilbert space and consider the special case of frequency response functions as well as the connections to complex-valued Gaussian process regression. Section 3 introduces our new method, which employs a kernel, a pseudo-kernel and an additional rational basis for capturing dominant poles. Finally, Section 4 reports several examples from PDE-based applications, comparing our method to AAA and vector fitting before conclusions are drawn.

Nota bene: A method sharing some similarities with the one proposed in Section 3 has been published recently in the automatic control literature [19]. We became aware of it at very late stage in the writing of the present article. After introducing our new method in Section ${ \mathcal { B } } ,$ we discuss similarities and differences in Remark 3.3.

2. Complex/Real RKHS interpolation. In order to address kernel-based interpolation of the frequency response function, we start by recalling basic facts on RKHSs; see, e.g., [32] for a comprehensive introduction to this topic. Then, new results establishing the theoretical basis of our method are stated, the proofs of which can be found in Appendix A.

Definition 2.1 (Complex RKHS). A complex RKHS H over a non-empty set S is a complex Hilbert space of functions $\mathbb { S } \to \mathbb { C }$ such that, for all $s \in \mathbb { S } ,$ , the evaluation functional $\delta _ { s } : H \to \mathbb { C } , f \mapsto f ( s )$ , is continuous.

The Riesz representation theorem implies that there exists a unique function $k : \mathbb { S } \times \mathbb { S } \to \mathbb { C }$ , called the reproducing kernel of H, such that $k ( \cdot , s ) \in H$ and

$$
f ( s ) = \delta _ { s } ( f ) = \langle f , k ( \cdot , s ) \rangle _ { H }\tag{2.1}
$$

for all $s \in \mathbb { S }$ and $f \in H$ , where $\langle \cdot , \cdot \rangle _ { H }$ denotes the Hermitian inner product of H. Equation (2.1) is called the reproduction property, and it is easily seen that the kernel k is Hermitian $( { \mathrm { i . e . , ~ } } k ( s , s _ { 0 } ) = k ( s _ { 0 } , s ) ^ { * }$ for all $s , s _ { 0 } \in \mathbb S )$ and positive definite: for all $n \in \mathbb { N } ^ { * }$ and all $( s _ { 1 } , \alpha _ { 1 } ) , \ldots , ( s _ { n } , \alpha _ { n } ) \in \mathbb { S } \times \mathbb { C }$ ，

$$
\sum _ { 1 \le i , j \le n } \alpha _ { i } ^ { * } \alpha _ { j } k ( s _ { i } , s _ { j } ) \ \ge \ 0 .\tag{2.2}
$$

Theorem 2.2 (Moore-Aronszajn). For any positive definite Hermitian kernel $k :$ $\mathbb { S } \times \mathbb { S }  \mathbb { C }$ , there exists a unique complex Hilbert space H of functions on $\mathbb { S }$ such that the reproduction property holds with reproducing kernel k.

Real RKHSs are defined similarly, replacing C by R in Definition 2.1: in this case H is a real Hilbert space, the reproducing kernel is symmetric positive definite, and a suitably modified statement of the Moore-Aronszajn theorem holds as well.

Theorem 2.3 (Interpolation). Let H be a real or complex RKHS over S with kernel k : $\mathbb { S } \times \mathbb { S }  \mathbb { K }$ , where $\mathbb { K } = \dot { \mathbb { R } }$ or C depending on the type of RKHS. Let $n \in \mathbb { N } ^ { * }$ ， $s _ { 1 } , \ldots , s _ { n } \in \mathbb { S }$ and $y _ { 1 } , \ldots , y _ { n } \in \mathbb { K }$ . Then there exists a function $g \in H$ such that $g ( s _ { i } ) = y _ { i }$ for all $i \in \{ 1 , \ldots , n \} \ i f ,$ and only if, the system

$$
\begin{array} { r } { \Big [ k ( s _ { 1 } , s _ { 1 } ) \quad . . . \quad k ( s _ { 1 } , s _ { n } ) \Big ] \ \Big [ \gamma _ { 1 } \Big ] = \Big [ \rule { 0. 78 } { \Big [ \sum _ { i } } \Big ] { \Big [ \sum _ { i } } \Big ] } \\ { \vdots \quad . . . \quad \vdots \ } \\ { k ( s _ { n } , s _ { 1 } ) \quad . . . \quad k ( s _ { n } , s _ { n } ) \Big ] \ \Big [ \gamma _ { n } \Big ] } \end{array}\tag{2.3}
$$

admits a solution. Furthermore, for any solution of (2.3), $\begin{array} { r } { g = \sum _ { i = 1 } ^ { n } \gamma _ { i } k ( \cdot , s _ { i } ) } \end{array}$ is the unique interpolant of the data $( s _ { 1 } , y _ { 1 } ) , \ldots , ( s _ { n } , y _ { n } )$ with minimal norm in H.

A positive definite kernel is called strictly positive definite if the kernel matrix $K _ { n } =$ $( k ( s _ { i } , s _ { j } ) ) _ { 1 \leq i , j \leq n }$ is invertible (equivalently, if (2.2) is strict for all $( \alpha _ { 1 } , \ldots , \alpha _ { n } ) \neq 0 )$ whenever $s _ { 1 } , \ldots , s _ { n }$ are distinct points. This ensures that (2.3) has a unique solution.

We will proceed by introducing several complex RKHS and their kernels. For $s \in \mathbb { C }$ , let $\Re [ s ]$ and ℑ[s] denote the real and imaginary part, respectively. An important example is the Hardy space $H ^ { 2 } ( D )$ on the unit disc $D = \{ s \in \mathbb { C } : | s | < 1 \}$ This space plays a role in the analysis of the stability of discrete dynamical systems, see [2], for instance. Here, in the context of continuous-time dynamical systems, we are more interested in the corresponding Hardy space

$$
H ^ { 2 } ( \Gamma _ { \alpha } ) = \left\{ f \in \mathrm { H o l } ( \Gamma _ { \alpha } ) { : \| f \| _ { H ^ { 2 } ( \Gamma _ { \alpha } ) } } = \operatorname* { s u p } _ { x > - \alpha } \left( \int _ { - \infty } ^ { \infty } \left| f ( x + \mathrm { i } y ) ^ { 2 } \right| \mathrm { d } y \right) ^ { \frac { 1 } { 2 } } < \infty \right\} ,\tag{2.4}
$$

where $\operatorname { H o l } ( \Gamma _ { \alpha } )$ denotes the space of holomorphic functions on $\Gamma _ { \alpha } .$ . Note, that there is a Banach space isometry between the $H ^ { 2 }$ spaces on disc and half-plane, see [20, Chapter 8] for details.

Theorem 2.4. The space $H ^ { 2 } ( \Gamma _ { \alpha } )$ is a complex RKHS, with strictly positive definite reproducing kernel k given by

$$
k _ { \alpha } \left( s , s _ { 0 } \right) = \frac { 1 } { 2 \pi \left( 2 \alpha + s + s _ { 0 } ^ { * } \right) } , \quad s , s _ { 0 } \in \Gamma _ { \alpha } .\tag{2.5}
$$

Following standard terminology in complex analysis $( \mathrm { s e e } , \mathrm { e . g . } , [ 2 4 ] )$ , we will refer to $k _ { \alpha }$ as the Szeg¨o kernel for the domain $\Gamma _ { \alpha }$ . Evaluating (2.5) only on the imaginary axis $s = \mathrm { i } \omega$ , the expression simplifies to

$$
k _ { \alpha } \left( \mathrm { i } \omega , \mathrm { i } \omega _ { 0 } \right) = \frac { 1 } { 2 \pi \left( 2 \alpha + \mathrm { i } ( \omega - \omega _ { 0 } ) \right) } , \quad \omega , \omega _ { 0 } \in \Omega .\tag{2.6}
$$

We consider the stable spline kernel [36, 25] as another example. This kernel has been proposed in the time domain to model functions with a certain smoothness, which additionally incorporate impulse response stability [36]. The corresponding kernel for the frequency domain transfer function has been obtained in [25] and reads

$$
\begin{array} { c } { \displaystyle { k _ { \alpha } \left( \mathrm { i } \omega , \mathrm { i } \omega _ { 0 } \right) = \frac { 1 } { 2 } \frac { 1 } { 3 \alpha + \mathrm { i } ( \omega - \omega _ { 0 } ) } \times } } \\ { \displaystyle { \left( \frac { 1 } { 2 \alpha + \mathrm { i } \omega } + \frac { 1 } { 2 \alpha - \mathrm { i } \omega _ { 0 } } - \frac { 1 } { 3 ( 3 \alpha + \mathrm { i } \omega ) } - \frac { 1 } { 3 ( 3 \alpha - \mathrm { i } \omega _ { 0 } ) } \right) . } } \end{array}\tag{2.7}
$$

Other related kernels can be found in the control literature, see [25, 19].

2.1. Complex/real RKHS interpolation. The frequency response function fulfills the symmetry property $f ^ { * } ( s ) = f ( s ^ { * } )$ for all $s \in \Gamma _ { \alpha }$ , since it is the Laplace transform of a real-valued function. We are thus naturally led to cast our interpolation problem not in $H ^ { 2 } ( \Gamma _ { \alpha } )$ but in the subset

$$
H _ { \mathrm { s y m } } ^ { 2 } ( \Gamma _ { \alpha } ) = \left\{ f \in H ^ { 2 } ( \Gamma _ { \alpha } ) : \forall s \in \Gamma _ { \alpha } , f ^ { * } ( s ) = f ( s ^ { * } ) \right\} .\tag{2.8}
$$

This set of complex-valued functions, however, cannot by endowed with the structure of a complex RKHS. In fact, it is not even a vector space over C: indeed, for any $f \in$ $H _ { \mathrm { s v m } } ^ { 2 } ( \Gamma _ { \alpha } )$ and $s \in \Gamma _ { \alpha } ,$ we would have $( \mathrm { i } f ) ^ { * } ( s ) = - \mathrm { i } f ^ { * } ( s ) = - \mathrm { i } f ( s ^ { * } )$ and $( \mathrm { i } f ) ^ { * } ( s ) =$ $( \mathrm { i } \breve { f } ) ( s ^ { * } ) = \mathrm { i } f ( s ^ { * } )$ , which is a contradiction if $f ( s ^ { * } ) \neq 0$

Observing that the subset of $H ^ { 2 } ( \Gamma _ { \alpha } )$ defined by (2.8) is a real vector space of complex-valued functions, we define in the following a new type of function space, which we call a complex/real RKHS.

Definition 2.5 (Complex/real RKHS). Let S denote a non-empty set and let H denote a real Hilbert space of complex-valued functions on S. We say that H is a complex/real RKHS if the evaluation functionals are continuous (i.e., for all $s \in \mathbb { S }$ ， the function $\delta _ { s } : H \to \mathbb { C } , f \mapsto f ( s )$ , is continuous).

In the remaining part of this section we will establish general results related to these spaces. Section 2.2 will then present consequences for the RKHS with the symmetry property $f ^ { * } ( s ) = f ( s ^ { * } )$ .

Remark 2.6. Any complex RKHS H (such as $H ^ { 2 } ( \Gamma _ { \alpha } ) )$ can be seen as a complex/real RKHS by forgetting the complex structure, i.e., by considering H as a real vector space, endowed with the real inner product $\langle f , g \rangle \mapsto \Re \left( \langle f , g \rangle _ { H } \right)$ . More generally, any real subspace of H (such as $H _ { \mathrm { s y m } } ^ { 2 } ( \Gamma _ { \alpha } ) )$ , endowed with this inner product, is clearly a complex/real RKHS. The converse statement is false, however.

Proposition 2.7. There exists a complex/real RKHS of dimension two over the reals that is not a real subspace of a complex RKHS.

The elements of a complex/real RKHS are complex-valued functions over S, but can be conveniently represented as real-valued functions over $\tilde { \mathbb { S } } = \mathbb { S } \times \{ \mathrm { R } , \mathrm { I } \}$ through the mapping $\mathcal { A } : \mathbb { C } ^ { \mathbb { S } } \to \mathbb { R } ^ { \tilde { \mathbb { S } } }$ defined by

$$
( A f ) ( s , a ) = G _ { a } ( f ( s ) ) ,\tag{2.9}
$$

where $G _ { \mathrm { R } } ( s ) = \Re ( s )$ and $G _ { \mathrm { I } } ( s ) = \Im ( s )$ . This mapping defines an isometric isomorphism of real Hilbert spaces between H and the real vector space ${ \tilde { H } } = \mathcal { A } H \subseteq \mathbb { R } ^ { \tilde { \mathbb { S } } }$ endowed with the image inner product. The image space $\tilde { H }$ is easily seen to be a real RKHS if and only if H is a complex/real RKHS: this observation will be useful both from a theoretical point of view, to establish properties of complex/real RKHSs, and from a practical point of view (see Section 4).

Remark 2.8. Complex/real RKHSs can also been seen a special case of vectorvalued RKHSs [9, 28], through the usual identification of C with $\mathbb { R } ^ { 2 }$

The term “functional” is used in a loose sense in Definition 2.5, since H is a real vector space while $\delta _ { s }$ is a complex-valued function. Therefore, in contrast with the usual case of complex RKHSs, the continuous functionals $\delta _ { s } , s \in \mathbb { S }$ , do not belong to the topological dual of H. The real and imaginary evaluation functions however— namely, $\Re \circ \delta _ { s }$ and $\Im { \circ } \delta _ { s } - ($ do belong to the topological dual, and can thus be expressed through inner products.

Proposition 2.9. Let H be a complex/real RKHS on a set $\mathbb { S } ,$ and set

$$
k _ { a a _ { 0 } } ( s , s _ { 0 } ) = \tilde { k } \left( ( s , a ) , ( s _ { 0 } , a _ { 0 } ) \right) , \qquad s , s _ { 0 } \in \mathbb { S } , \quad a , a _ { 0 } \in \{ \mathrm { R } , \mathrm { I } \} ,\tag{2.10}
$$

where $\tilde { k }$ denotes the reproducing kernel of $\tilde { H } = \mathcal { A } H$ . Then, for all $s \in \mathbb { S }$ , we have

$$
\delta _ { s } = \underbrace { \langle \cdot , \varphi _ { \mathrm { { R } } } ( \cdot , s ) \rangle _ { H } } _ { \mathfrak { R } \circ \delta _ { s } } + \mathrm { i } \underbrace { \langle \cdot , \varphi _ { \mathrm { { I } } } ( \cdot , s ) \rangle _ { H } } _ { \mathfrak { S } \circ \delta _ { s } } ,\tag{2.11}
$$

where $\varphi _ { \mathrm { R } } = k _ { \mathrm { R R } } + \mathrm { i } k _ { \mathrm { I R } }$ and $\varphi _ { \mathrm { I } } = k _ { \mathrm { R I } } + \mathrm { i } k _ { \mathrm { I I } }$

This result associates to each complex/real RKHS a pair $( \varphi _ { \mathrm { R } } , \varphi _ { \mathrm { I } } )$ of kernels $\varphi _ { a }$ $\mathbb { S } \times \mathbb { S }  \mathbb { C } , a \in \{ \mathrm { R } , \mathrm { I } \}$ Characterizing admissible choices for this pair of kernels, in the spirit of Theorem 2.2 for complex RKHSs, is possible but not convenient. Instead, motivated by the connection between complex/real RKHSs and complex Gaussian processes (to be discussed in Section 2.3), and in particular the work of Picinbono [34], we introduce another pair of kernels as follows.

Definition 2.10. Let H denote a complex/real RKHS and let kRR, kII, kRI, kIR, φR and $\varphi _ { \mathrm { I } }$ be defined as in Proposition 2.9. Then we define the complex kernel k of the complex/real RKHS as

$$
k = ( k _ { \mathrm { R R } } + k _ { \mathrm { I I } } ) + \mathrm { i } \left( k _ { \mathrm { I R } } - k _ { \mathrm { R I } } \right) = \varphi _ { \mathrm { R } } - \mathrm { i } \varphi _ { \mathrm { I } } ,\tag{2.12}
$$

and its pseudo-kernel c as:

$$
c = \left( k _ { \mathrm { R R } } - k _ { \mathrm { I I } } \right) + \mathrm { i } \left( k _ { \mathrm { I R } } + k _ { \mathrm { R I } } \right) = \varphi _ { \mathrm { R } } + \mathrm { i } \varphi _ { \mathrm { I } } .\tag{2.13}
$$

Proposition 2.11. The functions of the form $\gamma k ( \cdot , s _ { 0 } ) + \gamma ^ { \ast } c ( \cdot , s _ { 0 } )$ , with $\gamma \in \mathbb { C }$ and $s _ { 0 } \in \mathbb { S }$ , span a dense subset of H.

Remark 2.12. Proposition 2.11 suggests that the concept of a complex/real RKHS, introduced in this article, provides a rigorous formalization of the idea of a “wide-linear complex-valued RKHS” (WL-RKHS) proposed in [6] (see Definition 3.1).

It can be shown that the complex/real RKHS obtained by forgetting the complex structure of a complex RKHS with reproducing kernel $k _ { 0 } .$ , as described in Remark 2.6, is the complex/real RKHS with complex kernel $k = 2 k _ { 0 }$ and vanishing pseudo-kernel— which, borrowing terminology from the signal processing literature [34], can be called circular. The factor 2 in the relation between k and $k _ { 0 }$ is the price to pay for the consistency of Definition 2.10 with the concepts of covariance and pseudo-covariance functions for complex Gaussian processes (see Section 2.3). More generally, we have the following characterization of the set of admissible (k, c) pairs.

Theorem 2.13. For a given complex/real RKHS H, the kernels k and c introduced in Definition 2.10 satisfy the following:

i) k is complex-valued, Hermitian and positive definite.

ii) c is complex-valued and symmetric.

Moreover, for all $n \geq 1$ and all $s _ { 1 } , \ldots s _ { n } \in \mathbb { S } .$

iii) ker $K _ { n } \subseteq \ker C _ { n } ^ { * }$ and,

iv) if $K _ { n }$ is positive definite, $K _ { n } ^ { * } - C _ { n } ^ { * } K _ { n } ^ { - 1 } C _ { n }$ is positive semi-definite,

where $K _ { n } = \left( k ( s _ { i } , s _ { j } ) \right) _ { 1 \leq i , j \leq n }$ and $C _ { n } = ( c ( s _ { i } , s _ { j } ) ) _ { 1 \leq i , j \leq n }$

Conversely, for any pair of functions $k , c : \mathbb { S } \times \mathbb { S }  \mathbb { C }$ that satisfies these four properties, there exists a unique complex/real RKHS on S with complex kernel k and pseudo-kernel c.

Theorem 2.14 (Interpolation in a complex/real RKHS). Let H denote a complex/real RKHS over S with complex kernel k and pseudo-kernel c. Let $n \in \mathbb { N } ^ { * }$ $s _ { 1 } , \ldots , s _ { n } \in \mathbb { S }$ and $y _ { 1 } , \dots , y _ { n } \in \mathbb { C }$ Then there exists a function $g \in H$ such that $g ( s _ { i } ) = y _ { i }$ for all $i \in \{ 1 , \ldots , n \} \ i f ,$ and only if, the system

$$
K _ { n } \gamma + C _ { n } \gamma ^ { * } = y\tag{2.14}
$$

admits a solution $\gamma \in \mathbb { C } ^ { n }$ , where $K _ { n } = \left( k ( s _ { i } , s _ { j } ) \right) _ { 1 \leq i , j \leq n } , C _ { n } = \left( c ( s _ { i } , s _ { j } ) \right) _ { 1 \leq i , j \leq n } ,$ and $y = \left( y _ { 1 } , \ldots , y _ { n } \right) ^ { \mathrm { T } }$ . Furthermore, for any solution of (2.14),

$$
g = \sum _ { i = 1 } ^ { n } \gamma _ { i } k ( \cdot , s _ { i } ) + \sum _ { i = 1 } ^ { n } \gamma _ { i } ^ { \ast } c ( \cdot , s _ { i } )\tag{2.15}
$$

is the unique interpolant of the data $( s _ { 1 } , y _ { 1 } ) , \ldots , ( s _ { n } , y _ { n } )$ with minimal norm in H.

For the usual setting of real or complex RKHSs, strictly positive definite kernels guarantee that the interpolation system (2.3) has a solution for any data $y _ { 1 } , \ldots , y _ { n } .$ This remains true for the system (2.14) in the case of a complex/real RKHS if the associated real kernel ˜k is strictly positive definite on $\tilde { \mathbb { S } } = \mathbb { S } \times \{ \mathrm { R } , \mathrm { I } \}$

2.2. Complex/real RKHS with symmetry condition. We now characterize, in full generality, the complex/real RKHSs where a symmetry condition of the form $f ^ { * } ( s ) = f ( s ^ { * } )$ holds for all $f \in H$ and $s \in \mathbb { S }$ . The following theorem provides a necessary and sufficient condition on k for such a space to exist and gives the expression of the corresponding pseudo-kernel. The expression appeared previously in [25, Equations (48)–(49)] for a special type of kernel.

Theorem 2.15. Let S denote a non-empty set, equipped with an involution $s \mapsto s ^ { * }$ and $k : \mathbb { S } \times \mathbb { S } \to \mathbb { C }$ denote a Hermitian positive definite kernel on S. Then the following assertions are equivalent:

i) There exists a complex/real RKHS H on $\mathbb { S } ,$ with complex kernel $k ,$ such that

$$
\forall f \in H , \forall s \in \mathbb { S } , \quad f ^ { * } ( s ) = f ( s ^ { * } ) .\tag{2.16}
$$

ii) There exists a complex/real RKHS H on $\mathbb { S } ,$ with complex kernel k and pseudokernel c defined by

$$
\forall s , s _ { 0 } \in \mathbb { S } , \quad c ( s , s _ { 0 } ) = k ( s , s _ { 0 } ^ { * } ) .\tag{2.17}
$$

iii) $\forall s , s _ { 0 } \in \mathbb { S } , k ( s , s _ { 0 } ^ { * } ) = k ( s _ { 0 } , s ^ { * } )$

If any (and consequently all) of these assertions holds, then the complex/real RKHS H with complex covariance k and pseudo kernel (2.17) is the unique RKHS on S with complex covariance k such that (2.16) holds. Moreover, denoting by $H _ { \mathbb { C } }$ the complex RKHS with kernel k, we have HC = H ⊕ iH, $H = \{ f \in H _ { \mathbb { C } } \mid ( 2 . 1 6 )$ holds} and $\left. f , g \right. = \Re \left. f , g \right. _ { H _ { \mathbb { C } } } f o r$ all $f , g \in H$

It follows from this theorem that $H _ { \mathrm { { s y m } } } ^ { 2 } ( \Gamma _ { \alpha } )$ can be characterized as the complex/real RKHS over $\Gamma _ { \alpha }$ with complex kernel (2.5) and pseudo-kernel:

$$
c _ { \alpha } \left( s , s _ { 0 } \right) = \frac { 1 } { 2 \pi ( 2 \alpha + s + s _ { 0 } ) } , \quad s , s _ { 0 } \in \Gamma _ { \alpha } .\tag{2.18}
$$

More generally, Theorem 2.15 shows that the problem of minimum-norm interpolation in a complex RKHS, with a symmetry constraint of the form (2.16), can be solved by considering the equivalent problem of minimal-norm interpolation in the complex/real RKHS with the same complex kernel and the pseudo-kernel given by (2.17). In presence of the symmetry condition, even if the complex kernel k is strictly positive definite, $\tilde { k }$ is not and an additional condition on the data is required to ensure that (2.3) has a solution.

Theorem 2.16. In the setting of Theorem $2 . 1 5 ,$ assume that k is strictly positive definite, c is given by (2.17), and $s _ { 1 } , \ldots , s _ { n } \in \mathbb { S }$ are distinct. Then (2.14) has a solution $i f ,$ and only if, $y _ { j } = y _ { i } ^ { * }$ for all $i , j$ such that $s _ { j } = s _ { i } ^ { * }$ . When this holds, there is a unique solution such that $\gamma _ { i } = \gamma _ { j } ^ { * }$ for all $i , j$ such that $s _ { j } = s _ { i } ^ { * }$

For illustration, we consider the third order rational function

$$
F _ { \mathrm { r a t } } ( \mathrm { i } \omega ) = \frac { 1 } { \mathrm { i } \omega - ( - 0 . 1 ) } + \frac { 0 . 5 } { \mathrm { i } \omega - ( - 0 . 1 - 0 . 5 \mathrm { i } ) } + \frac { 0 . 5 } { \mathrm { i } \omega - ( - 0 . 1 + 0 . 5 \mathrm { i } ) } , \omega \in [ 0 , 1 ] ,\tag{2.19}
$$

which is the Laplace transform of the real-valued function $t \mapsto e ^ { - 0 . 1 t } \big ( 1 + \cos ( 0 . 5 t ) \big )$ and thus belongs to $H _ { \mathrm { s y m } } ^ { 2 } ( \Gamma _ { 0 . 1 + \epsilon } ) \subseteq H ^ { 2 } ( \Gamma _ { 0 . 1 + \epsilon } )$ for all $\epsilon > 0$ . To illustrate the importance of the choice of pseudo-kernel, we conduct a convergence study in terms of the root-mean-square error (RMSE) of the approximations, using equidistant training points (details on the implementation and selection of hyper-parameters will be given in the following sections). In Figure 1 we demonstrate that choosing a suitable pseudo-kernel might have a significant impact on the convergence properties of the (complex/real) RKHS interpolation. For the test function (2.19), the pseudokernel (2.17) improves the convergence significantly. Note that the test function is a low order rational function which is here only used to illustrate the impact of the

![](images/37c02546727bef862c4de2a49be5d1a113b9d818e58dbaab23d9137773a1e945.jpg)

![](images/5d7e0399f7c293ba5039e51881c403a1f948f6cfccee959d93194d6b8320f520.jpg)  
(a) Function $F _ { \mathrm { r a t } } ( \mathrm { i } \omega )$ (with real-valued inverse Laplace transform).  
(b) Convergence study of the RMSE for different approximations of $F _ { \mathrm { r a t } } ( \mathrm { i } \omega )$ .

Fig. 1: Left: Illustrations with the test function $F _ { \mathrm { r a t } } \in H _ { \mathrm { s y m } } ^ { 2 } ( \Gamma _ { 0 . 1 + \epsilon } ) , \epsilon > 0$ defined in (2.19). Right: Convergence of the RMSE as a function of the number of (equidistant) training points. Solid lines: complex/real interpolation with the Szeg¨o kernel for $\dot { H } ^ { 2 } ( \Gamma _ { \alpha } )$ , combined with the zero pseudo-kernel (blue) and the pseudo-kernel (2.17) (red). Dashed lines: interpolation with a Gaussian kernel for the real and imaginary part separately (green) and polynomial interpolation on Chebyshev nodes (purple).

pseudo-kernel. Accordingly, rational interpolation techniques as AAA or VF reach machine accuracy already with ≈ 8 training points and are hence excluded in the convergence plot for clarity. However, it can already be observed that complex/real RKHS interpolation with the Szeg¨o kernel outperforms the alternative approach of separate kernel approximations for real and imaginary part with a Gaussian kernel, as well as polynomial interpolation on Chebyshev nodes.

2.3. Relation to Gaussian process interpolation. This section draws connections between minimum norm interpolation in a RKHS and the posterior mean prediction of a Gaussian process (GP), for both the complex and complex/real case. GPs are widely used, but to the authors knowledge this is the first time that the RKHS associated to any complex GP prediction is characterized. Another intention of this section is to make results from the GP literature available for interpolation with a complex/real RKHS. In particular, we are interested in employing statistical methods for model selection (see, e.g., [33] and references therein)—this will be further developed in Section 3.2. We consider zero-mean processes in this section, for simplicity see Remark 2.19 below.

Complex GPs are covered for instance in [29]. A complex GP is a complex process, where the real and imaginary part considered jointly are a real GP. We consider a zero-mean complex-valued random process ξ on S, with covariance function k and pseudo-covariance function c:

(2.20)

$$
\mathsf E \left( \xi ( s ) \xi ( s _ { 0 } ) ^ { * } \right) = \mathsf E ( s , s _ { 0 } ) ,\tag{2.21}
$$

$$
\mathsf E \left( \xi ( s ) \xi ( s _ { 0 } ) \right) = \mathsf c ( s , s _ { 0 } ) .
$$

Relying on the mapping A, we can work in a real-valued setting, i.e., with a realvalued $\operatorname { G P } \tilde { \xi }$ indexed on ${ \tilde { \mathbb { S } } } .$ In the real-valued case, it is well-known that the conditional mean of a GP is identical to the minimum-norm interpolant in the RKHS associated to its covariance function. Hence, using A, the conditional mean of a complex GP ξ is also identical to a minimum-norm interpolant, but this time in a complex/real RKHS, the complex kernel k and pseudo-kernel c of which are equal to k and c respectively (this follows from Equations (2.12)–(2.13)). It is given by Equation (2.15) in general, which simplifies to

$$
\mathsf { E } \left( \xi ( s ) | y \right) = \sum _ { i = 1 } ^ { n } \gamma _ { i } k ( s , s _ { i } ) , \quad \mathrm { w i t h ~ } K _ { n } \gamma = y ,\tag{2.22}
$$

if the pseudo-covariance is zero $( \mathrm { i . e . , }$ in the circular case).

Remark 2.17. A common approach to deal with complex data is to use $\mathrm { G P }$ interpolation for the real and imaginary part separately (see, e.g., [14]). This corresponds, using notations from Proposition 2.9, to $k _ { R I } = k _ { I R } = 0 ,$ and therefore to a complex GP with covariance $k = k _ { R R } + k _ { I I }$ and pseudo-covariance $c = k _ { R R } - k _ { I I }$

Remark 2.18. GP regression with both covariance and pseudo-covariance function has also been considered under the name widely linear posterior mean. In [34] it is first shown that the posterior mean is widely linear [35], which leads to

$$
\mathsf E \left( \xi ( s ) | y \right) = ( k _ { s , n } - c _ { s , n } K _ { n } ^ { - * } C _ { n } ^ { H } ) P _ { n } ^ { - * } y + ( c _ { s , n } - k _ { s , n } K _ { n } ^ { - 1 } C _ { n } ) P _ { n } ^ { - 1 } y ^ { * } ,\tag{2.23}
$$

where $P _ { n } = K _ { n } ^ { * } - C _ { n } ^ { H } K _ { n } ^ { - 1 } C _ { n }$ and $P _ { n } ^ { - * }$ denotes the complex conjugate of the inverse of $P _ { n }$ . The formulas for the circular and non-circular case can also be found in [5].

Remark 2.19. In practice, GP models often include a non-zero mean function $m ,$ usually written as a linear combination $\begin{array} { r } { m ( x ) = \sum _ { \ell = 1 } ^ { L } \beta _ { \ell } h _ { \ell } ( x ) } \end{array}$ of known basis functions $h _ { \ell } .$ with unknown coefficients $\beta _ { \ell }$ . If the coefficients are estimated by maximum likelihood (as in Section 3), the posterior mean of the GP is then equal to the interpolant with minimal semi-norm in $G = V + H$ , where $V = \operatorname { s p a n } \{ h _ { 1 } , . . . h _ { L } \}$ and the semi-norm is defined by $\textstyle | g | _ { G } = \operatorname* { i n f } _ { v \in V } \left\| g - v \right\| _ { H }$

3. Hybrid algorithm. We focus from now, unless otherwise specified, on functions satisfying the property $f ^ { * } ( s ) = f ( s ^ { * } )$ , and we employ the Szeg¨o kernel (2.5), together with the pseudo-kernel (2.18), for complex/real interpolation. In practice, the convergence of complex/real RKHS interpolation can be significantly slower than that of rational approximations techniques (such as AAA or VF) when the function has a few dominant poles $p _ { i }$ , i.e., poles with small attenuation $\Re [ p _ { i } ] \approx 0$ . In this section, we discuss how complex/real RKHS interpolation with the Szeg¨o kernel and associated pseudo-kernel can be combined with a small number of rational basis functions for the approximation of such frequency response functions.

3.1. Gaussian process model. We propose to use a complex GP model with rational mean function $\begin{array} { r } { m = \sum _ { \ell = 1 } ^ { L } \beta _ { \ell } h _ { \ell } } \end{array}$ (cf. Remark 2.19), covariance function $\sigma ^ { 2 } k _ { \alpha }$ and pseudo-covariance function $\sigma ^ { 2 } c _ { \alpha } ,$ where $k _ { \alpha }$ denotes the Szeg¨o kernel (2.5), $c _ { \alpha }$ the associated pseudo-kernel $( 2 . 1 8 )$ , and $\sigma ^ { 2 } , \alpha , \beta _ { 1 } , \ldots , \beta _ { L }$ are real parameters with $\sigma ^ { 2 } > 0$ and $\alpha > 0$ . For the mean function m we assume a rational function satisfying the property $m ^ { * } ( s ) = m ( s ^ { * } )$ , of the form

$$
m ( s ) = \sum _ { i = 1 } ^ { K } \left\{ \frac { 1 } { s - p _ { i } } r _ { i } + \frac { 1 } { s - p _ { i } ^ { * } } r _ { i } ^ { * } \right\} ,\tag{3.1}
$$

with residues $r _ { 1 } , \ldots , r _ { K } \in \mathbb { C }$ and (stable) complex conjugate poles $p _ { 1 } , p _ { 1 } ^ { * } , \ldots , p _ { K } , p _ { K } ^ { * } \in$ C such that $\Re ( p _ { i } ) < 0$ and $\Im ( p _ { i } ) > 0$ for all i. This representation is similar to the one used in VF [17, 18]. Equation (3.1) can be rewritten as $\begin{array} { r } { m = \sum _ { \ell = 1 } ^ { L } \beta _ { \ell } h _ { \ell } } \end{array}$ with $L = 2 K$ ，

$$
\begin{array} { r } { \beta _ { \ell } = \left\{ \begin{array} { l l } { \Re ( r _ { i } ) } & { \mathrm { i f ~ } \ell = 2 i - 1 , } \\ { \Im ( r _ { i } ) } & { \mathrm { i f ~ } \ell = 2 i , } \end{array} \right. \quad \mathrm { a n d } \quad h _ { \ell } ( s ) = \left\{ \begin{array} { l l } { \frac { 1 } { s - p _ { i } } + \frac { 1 } { s - p _ { i } ^ { * } } } & { \mathrm { i f ~ } \ell = 2 i - 1 , } \\ { \frac { \mathrm { i } } { s - p _ { i } } - \frac { \mathrm { i } } { s - p _ { i } ^ { * } } } & { \mathrm { i f ~ } \ell = 2 i . } \end{array} \right. } \end{array}
$$

Note that m is an element of $H _ { \mathrm { { s y m } } } ^ { 2 } ( \Gamma _ { \alpha ^ { \prime } } )$ with $\begin{array} { r } { \alpha ^ { \prime } = \operatorname* { m i n } _ { 1 \leq i \leq K } \left| \Re ( p _ { i } ) \right| + \epsilon , \epsilon > 0 } \end{array}$ . For simplicity we only consider complex conjugate poles in (3.1), but real poles could be included as well, as in VF. In the context of the present work, we typically consider a small number K of pole pairs $( K \le K _ { \operatorname* { m a x } } = \operatorname* { m i n } \left( 5 , \lfloor n / 4 \rfloor \right)$ in the examples). In the Supplementary Material we investigate different choices of $K _ { \mathrm { m a x } }$ for a specific example and observe that it does not have a large influence.

For a given number K of pole pairs, we select the hyper-parameters $\sigma ^ { 2 }$ , α , $\mathbf { p } = \left( p _ { 1 } , \ldots , p _ { K } \right)$ and $\mathbf { r } = \left( r _ { 1 } , \ldots , r _ { K } \right)$ by maximization of a penalized log-likelihood function, where the penalty stems from a vague log-normal prior on α; see Appendix B.1 for details. An original procedure for the selection of an appropriate number K of pole pairs will be presented in the next section.

Remark 3.1. Note that we do not include a constant basis function, as is usually done in Gaussian process modeling, to ensure that the interpolant satisfies the desired property (namely, goes to zero) when $\omega  \pm \infty$

Remark 3.2. Assuming that the coefficients $\beta _ { \ell }$ follow a zero-mean Gaussian distribution: $\beta _ { \ell } \sim \mathcal { N } ( 0 , \sigma _ { \ell } ^ { 2 } ) , 1 \le \ell \le L$ , we could also integrate the contribution of the rational mean function $\begin{array} { r } { m = \sum _ { \ell = 1 } ^ { L } \beta _ { \ell } h _ { \ell } } \end{array}$ directly into the covariance and pseudocovariance functions as

$$
k _ { m } ( s , s _ { 0 } ) = \sum _ { \ell = 1 } ^ { L } \sigma _ { \ell } ^ { 2 } \ : h _ { \ell } ( s ) \ : h _ { \ell } ( s _ { 0 } ) ^ { * } , \qquad c _ { m } ( s , s _ { 0 } ) = \sum _ { \ell = 1 } ^ { L } \sigma _ { \ell } ^ { 2 } \ : h _ { \ell } ( s ) \ : h _ { \ell } ( s _ { 0 } ) .\tag{3.2}
$$

This approach has been pursued, e.g., in [19] and allows the uncertainty about the coefficients $\beta _ { \ell }$ to be reflected in the uncertainty estimates of the GP.

We do not pursue this idea further in this article, since our focus is on interpolation rather than uncertainty quantification.

3.2. Adaptive pole selection. Selecting a suitable number K of pole pairs to be included in the mean function (3.1) is a crucial step to ensure good accuracy of the proposed hybrid method. In this section we propose a model selection procedure to select this number automatically, in a data-driven manner. While this procedure relies on the well-established idea of (leave-one-out) cross-validation, it contains an original ingredient in the form an “instability penality”, which will be described below.

First we build $K _ { \operatorname* { m a x } } + 1$ interpolants $f _ { n } ^ { ( K ) }$ , where the superscript K indicates the number of pole pairs, ranging from 0 (zero-mean Gaussian process model) to $K _ { \mathrm { m a x } } .$ Following standard VF practice [18], we begin with the maximum number of poles, $K = K _ { \operatorname* { m a x } }$ , using an equidistant distribution of poles close to the frequency axis as a starting point for optimization. The other interpolants are then constructed iteratively, going backwards: at each step optimization is initialized using K of the $K + 1$ poles selected at the previous step, by removing the pole that leads to the smallest decrease of the (penalized) log-likelihood function.

![](images/0f1018e38d1f0f44c139d195eb4026f67167827f3fa697c358fc060c594f0f1c.jpg)

![](images/710888c12625808fdebba3394995c11bf10085d7292265070fcb688f409b2760.jpg)

![](images/56424ac0db04d687f35281840b26d6508edba7d5de993812e2cdabc616a45f88.jpg)

![](images/60adb28fb10ec2fbf30b066cf19b5ddf4651aaefc12e4dc72c97457f5ada0578.jpg)  
ω (s−1)  
Fig. 2: Top: Dashed lines show the function to approximate. Black dots indicate the training data. Solid lines represent a bad approximation model which, however, is selected by the LOO criterion. Zoomed plot (gray background) highlights the influence of a wrongly identified pole. Bottom: Leave-on-out predictions, which show strong local variations between $\bar { 4 5 0 0 } \mathrm { { s } ^ { - 1 } }$ and $4 5 2 0 \mathrm { s } ^ { - 1 }$ . However, these variations do not significantly affect the values at the respective training points.

Model selection is then based on leave-one-out (LOO) cross-validation, i.e., on the error indicators

$$
\epsilon _ { \mathrm { L O O } } ^ { K } = \frac { 1 } { n } \sum _ { i = 1 } ^ { n } \left| f ( \mathrm { i } \omega _ { i } ) - \hat { f } _ { n - 1 , i } ^ { ( K ) } ( \mathrm { i } \omega _ { i } ) \right| ^ { 2 } , ~ K = 0 , 1 , \ldots , K _ { \mathrm { m a x } } ,\tag{3.3}
$$

where $\hat { f } _ { n - 1 , i } ^ { ( K ) }$ denotes a model constructed without the i-th data point. Keeping the poles and kernel hyper-parameters fixed, when removing points, makes it possible to reduce the computational effort, but was found to introduce an undesired preference for models with a larger number of poles. Hence, we employ the LOO criterion with re-tuning, using the poles and hyper-parameters of $f _ { n } ^ { ( \mathbf { \hat { K } } ) }$ as an initial guess when constructing $\hat { f } _ { n - 1 , i } ^ { ( \bar { K } ) } , 1 \leq i \leq n$

Furthermore, we introduce an additional penalty term, which also takes global model variations into account. This approach can be motivated by the example illustrated in Figure 2 (top). The corresponding vibro-acoustic benchmark model will be described in Section 4, however, here we simply consider the approximation of the dashed function, based on interpolation of the training points (black dots), as a general example. At the top, it can be observed that the LOO criterion (3.3) leads to the selection of a model (solid lines) $\hat { f } _ { n } ^ { ( 5 ) }$ which wrongly identifies a pole at ≈ $4 5 2 0 \mathrm { s } ^ { - 1 }$ However, this effect is rather local, it mainly takes place between two training points (illustrated by black dots). At the bottom, we show the models $\hat { f } _ { n - 1 , i } ^ { ( K ) } ( \omega ) , i = 1 , . . . , n $ which show strong variations close to $\approx 4 5 1 0 \mathrm { s } ^ { - 1 }$ but rather small errors at the training points $\omega _ { i }$ . To take this into account, we introduce an instability penalty term, which leads to the criterion

$$
\epsilon _ { \mathrm { L O O , s t a b } } ^ { K } = \epsilon _ { \mathrm { L O O } } ^ { K } + \lambda \frac { 1 } { n } \frac { 1 } { M } \sum _ { i = 1 } ^ { n } \sum _ { j = 1 } ^ { M } \left| f _ { n } ^ { ( K ) } \big ( \mathrm { i } \hat { \omega } _ { j } \big ) - \hat { f } _ { n - 1 , i } ^ { ( K ) } \big ( \mathrm { i } \hat { \omega } _ { j } \big ) \right| ^ { 2 } ,\tag{3.4}
$$

where $\{ \hat { \omega } _ { j } \} _ { j = 1 } ^ { M }$ denotes a fine grid on Ω (more precisely, an equidistant grid with $M = 1 0 n ^ { \prime } + \not { 1 }$ points). The weighting factor λ is chosen as

$$
\lambda = 0 . 2 \frac { \epsilon _ { \mathrm { L O O } } ^ { 0 } } { \frac { 1 } { n } \frac { 1 } { M } \sum _ { i = 1 } ^ { n } \sum _ { j = 1 } ^ { M } \left| f _ { n } ^ { ( 0 ) } ( \mathrm { i } \hat { \omega } _ { j } ) - \hat { f } _ { n - 1 , i } ^ { ( 0 ) } ( \mathrm { i } \hat { \omega } _ { j } ) \right| ^ { 2 } } ,\tag{3.5}
$$

i.e., 0.2 after normalizing both terms w.r.t. the respective values of the purely kernelbased interpolation model. To our knowledge, this approach for model selection has not been considered before, although it is related to the continuously-defined LOO error [22, 23, 13]. The continuously-defined LOO error was employed for sequential sampling, while we propose to use it to construct an instability penalty for model selection. Stability selection [26, 27] is another related approach, which is also based on resampling of the data, but usually employed for variable selection.

Employing the stabilized criterion (3.4) for model selection gives satisfactory results for the benchmark examples considered in this work. For illustration, we consider the convergence studies for two models, which will be described in Section 4. Figure 3 shows the root-mean-square-errors (RMSEs) of the available models with gray dots and the accuracy of the selected models by the different criterions. It can be observed that the stabilized criterion $\epsilon _ { \mathrm { L O O , s t a b } } ^ { K }$ gives the best results, while LOO residuals with retuning is superior to the approach without retuning.

Remark 3.3. The combination of kernel methods with a small number of rational basis functions has also been considered in [19] for data-driven modeling of frequency response functions. Therein, the authors employ first order stable spline kernels, which encode stability, causality and smoothness and add a rational basis for capturing the resonsant poles of the transfer function. A prior is formed over the impulse responses linked to the resonant poles, which allows to derive additional kernels (one for each resonant pole) via the Fourier transform.

Our approach proceeds in a similar way, as our VF-inspired rational basis could also be transformed into additional kernels through a prior over $\beta ,$ see also Remark 3.2. Contrary to [19], we provide a complete background on the RKHS concepts of complex/real interpolation. Further differences can be found in the choice of kernels and the way the mean functions are constructed. The mean function is obtained in [19] with the local rational method, which first constructs rational approximations of variable order in local frequency bands. Then, in each local band, the dominant pole is selected, all poles are clustered and from each cluster the pole with the lowest variance is selected to be included into the mean function. This approach is very flexible, but also complex with several algorithmic steps that need to be coupled. Instead, our approach employs a global rational approximation and selects the number of poles based on statistical principles with a new model selection criterion. It should be noted that [19] is additionally targeting uncertainty quantification for the data-driven modeling procedure.

![](images/fe335bf72eaea59662e99511619935d547c3e6ef0b03619aae6ca676b1f98314.jpg)

![](images/f9918922ed0672c921baebb44e5a94fbb88181cecda6400e118f28254658179a.jpg)  
Fig. 3: Comparison of different model selection criteria for two benchmark problems. ϵLOO,1 and $\epsilon _ { \mathrm { L O O } , 2 }$ denote the leave-on-out residual without and with retuning of hyper-parameters, respectively. The stabilized criterion $\boldsymbol { \epsilon } _ { \mathrm { L O O , s t a b } }$ (with retuning) defined in (3.4) gives the best results.

4. Numerical results. We apply the presented approximation techniques to a number of benchmark functions from different fields. We always employ n training points $\left( \omega _ { i } , f ( \mathrm { i } \omega _ { i } ) \right)$ , where the $\omega _ { i }$ are equidistant frequency points in $[ \omega _ { \mathrm { m i n } } , \omega _ { \mathrm { m a x } } ]$ , for simplicity. The accuracy of different approximations is then quantified in terms of the root-mean-square error (RMSE), which is evaluated on a refined equidistant grid with 201 points for all numerical examples.

In the following we give a few details on the implementation. For AAA [30], we rely on the implementation of the chebfun toolbox [12]. For VF, we employ the VectFit3 toolbox [18, 17, 11], where we use complex equidistant starting poles distributed according to the general recommendation, and always run 30 iterations. We apply the “relaxed non-triviality constraint” [17], include the constant but not the linear term, and enforce stable poles. The number of complex starting pole pairs is set to the maximum number of $2 \lfloor { \frac { n - 1 } { 2 } } \rfloor$ , which leads to the best results for the smooth test functions considered. For kernel interpolation we consider a separate interpolation of the real and imaginary part with the squared exponential kernel (SE) and complex/real interpolation with the Szeg¨o kernel. The latter is also considered in combination with an adaptive rational basis (Sz.-Rat.) as described in Section 3. The implementation is done in Matlab, based on the STK toolbox [4] and the code to reproduce all results is publicly available [16]. We employ the mapping A defined in (2.9) for the complex/real RKHS interpolation, which allows to realize the implementation based on real RKHS interpolation on an augmented input space $\Omega \times \{ 0 , 1 \}$ Note that this approach could be employed with any toolbox for real RKHS interpolation that provides the option to specify custom kernel functions. The tuning of the hyperparameters and poles based on the likelihood function (see Section 3) is carried out using fmincon in Matlab, i.e., gradient-based optimization (more precisely an interior point algorithm), which we combine with a multistart procedure; see Appendix B for more details.

Remark 4.1. By investigating the shape of the likelihood function for a number of benchmark problems, we have found that the logarithmic reparameterization, discussed in [3] for instance, is not beneficial for the parameter α. Hence, it is only applied to the scaling parameter σ.

![](images/d5b7fe65e4699c53fae2ee07ac89f575fae5bb67dcc065147c582ea0f7161238.jpg)  
Fig. 4: Left: Parallel connection of (underdamped) series RLC circuits. Right: Black crosses indicate the distribution of $2 N _ { 1 } = 2 0 0 0$ poles of the circuit admittance $Y _ { 1 }$ in the complex plane. Red crosses indicate the two additional poles considered for the circuit admittance $Y _ { 2 }$ with $2 N _ { 2 } = 2 0 0 4$ poles. Blue line indicates the considered frequency range.

4.1. Electric circuit (high order rational function). We consider in the following a parallel connection of N underdamped series RLC circuits, as illustrated on the left side in Figure 4. The admittance is given as

$$
Y ( s ) = \sum _ { i = 1 } ^ { N } { \frac { s } { s ^ { 2 } L _ { i } + s R _ { i } + C _ { i } ^ { - 1 } } } = \sum _ { i = 1 } ^ { N } { \frac { c _ { i } } { s - a _ { i } } } + { \frac { c _ { i } ^ { * } } { s - a _ { i } ^ { * } } } ,\tag{4.1}
$$

where $\begin{array} { r } { \Re [ a _ { i } ] = - \frac { R _ { i } } { 2 L _ { i } } } \end{array}$ (an explicit representation of the poles $a _ { i }$ and residues $c _ { i }$ is given in the Supplementary Material) and we consider the frequency range [10 kHz, 25 kHz]. First, we assume $N _ { 1 } = 1 0 0 0$ random series RLC elements, where $C _ { i } \sim \mathcal { U } ( 1 , 2 0 ) \mu \mathrm { F }$ and $L _ { i } \sim \mathcal { U } ( 0 . 1 , 2 )$ mH, and we assume the resistance $R _ { i }$ to be roughly proportional to the inductance, with random variations of ±20%: $R _ { i } = L _ { i } ( 1 + \Delta ) \Omega ( \mathrm { m H } ) ^ { - 1 }$ , where $\Delta \sim \mathcal { U } ( - 0 . 2 , 0 . 2 )$

Note that for any combination of those parameters, the corresponding series RLC circuits are underdamped. For one particular realization, the distribution of the $2 N = 2 0 0 0$ poles is illustrated in Figure 4. The corresponding admittance $Y _ { 1 } ( \mathrm { i } \omega )$ is shown in Figure 5 with dashed black lines. We then conduct a convergence study for the particular realization of the electric circuit, which is shown in Figure 6 (top, left). We repeat the convergence study for 100 random realizations and depict the median RMSE at each point in Figure 6 (top, right). It can be observed that for the considered range of the number of training points (where $n \leq 6 0 \ll N )$ the complex/real Szeg¨o kernel-based interpolation outperforms AAA and VF. This can be explained by the fact that $Y$ is not a low order rational function in this case and the nonparametric kernel approach seems to be better suited to cope with the large number of densely located poles. Employing the hybrid algorithm (Sz.-Rat.) does not yield an improvement, but leads to similarly good results.

In our second experiment, we introduce two additional circuit elements with a

![](images/8691012a11d26d8118b1f56678787a9230d5713f38bc46b41a486aecfd846fa3.jpg)  
Fig. 5: Complex admittances $Y _ { 1 }$ and $Y _ { 2 }$ of the electric circuits versus frequency for a particular random parameter realization and $N _ { 1 } = 1 0 0 0$ and $N _ { 2 } = 1 0 0 2$ , respectively.

![](images/09b6f376732fab7d711ac0f992dbd7beb5e9c7ed2ee61bd3cdc856f992000f12.jpg)

![](images/a76743af3f3e9cb6998323bd2a53c94c9e2a869d77b96a064d0f44498449f273.jpg)

![](images/610c18399776948dc7d463038840825694463bf55389d28ecb940ace8fb452a9.jpg)

![](images/cfc1a06fc324aeccfb72e1649bf85b9925779c729a6959e94376b17d530f8638.jpg)  
Fig. 6: Convergence study for admittances $Y _ { 1 }$ (top) and $Y _ { 2 }$ (bottom). Left: RMSE for one particular realization. Right: Median for 100 random realizations.

very small damping, i.e., we now consider $N _ { 2 } = 1 0 0 2$ and

$$
\begin{array} { r l r l r l } & { C _ { 1 0 0 1 } = 5 \mathrm { p F } , \qquad } & & { L _ { 1 0 0 1 } = 1 \mathrm { m H } , \qquad } & & { R _ { 1 0 0 1 } = 0 . 1 \Omega , } \\ & { C _ { 1 0 0 2 } = 2 \mathrm { p F } , \qquad } & & { L _ { 1 0 0 2 } = 1 \mathrm { m H } , \qquad } & & { R _ { 1 0 0 2 } = 0 . 1 \Omega . } \end{array}
$$

This leads to two additional poles which are closer to the input domain, as illustrated by the red crosses in Figure 4. The corresponding admittance $Y _ { 2 } ( \mathrm { i } \omega )$ differs very little from $Y _ { 1 } ( \mathrm { i } \omega )$ except for two sharp peaks, as can be seen in Figure 5. However, the accuracy of the respective RKHS interpolation is significantly affected. In particular, at the bottom of Figure 6, it can be observed that the convergence order of Szeg¨o kernel interpolation is significantly reduced. By adding the rational basis we are able to mitigate the impact of the two dominant poles: it exhibits fast convergence and an improvement w.r.t. AAA and VF can again be observed. This is further illustrated in Fig. 7, where the accuracy of the different approximations for the case of $n = 5 0$ training points is shown. It can be observed that for all methods the largest approximation errors occur close to the two sharp peaks, which correspond to the poles close to the imaginary axis, and that the proposed approach yields the highest accuracy over the whole frequency range for the considered test case.

![](images/a6bbd2ce34f5d9d054468821e31b1516ee2e68cb099ae2e62c70e16e44aa4933.jpg)

![](images/ed76751a656b6e6fdab4f466c8665e24b67d908ddf68904717b1d38a533a475a.jpg)  
Fig. 7: Magnitude of approximations of complex admittance $Y _ { 2 }$ (top) and associated errors (bottom) of the electric circuit versus frequency for a particular random parameter realization with different approximation approaches for $n = 5 0$ equidistant training points.

Next, we comment on the selected values of α for the kernel-based approximations. For low-order rational functions as considered in Section $2 ,$ and using a higher number of training points, we show empirically in the supplementary material (see SM3.1) that the selected values of α are numerically close to the real part of the poles. For the particular test case discussed above, i.e., the random realization of the electric circuit shown in Fig. 5, and using $N = 5 0$ training points (which is order of magnitudes below the order of the approximated rational function), we obtain the following behavior: Considering, the pure Szeg¨o-kernel based approximation, i.e., $m ( s ) = 0$ , we obtain $\alpha = 5 3 6 . 9 9$ and $\alpha = 3 5 3 . 4 2$ as selected values of α for $Y _ { 1 }$ and $Y _ { 2 }$ , which have dominant poles at $\mathbb { R } [ s ] \approx - 4 0 0$ and $\mathbb { R } [ s ] = - 5 0$ , respectively. As expected, the method chooses a smaller value of α to account for the extra poles of $Y _ { 2 }$ , however, the values are not yet very close to the real part of the dominant poles of the approximated functions. Using a non-zero rational mean function, we obtain a larger value of α = 414.44 for Y2, which appears reasonable as the mean function can partially compensate the impact of the dominant poles close to the axis.

![](images/13980001769fbda1a802e79a96be551f340e3a6a3047c254d2ce78691cca1974.jpg)  
f (Hz)

![](images/01ad02e99f1e9e0c0532f5b29096e35f892cdbdc023257dca8fa0806fa3eaa9d.jpg)  
f (Hz)

![](images/2aa9bb8e587572d89c952bc2e2d0f6feee5de27a4fb98be1f929310d56799d24.jpg)  
Number of training points n  
Fig. 8: Top left: We consider a surface vibration of the PAC-MAN model and evaluate the radiated acoustic field $p _ { i }$ at a point (black dot) in 2 m distance to the center. Top right: Complex frequency response function. Bottom left: Magnitude of frequency response function. Bottom right: Convergence study w.r.t. the number of training points.

4.2. PDE-based examples. In the following, we investigate a number of PDEbased examples. We start with the acoustic Helmholtz equation, in particular, the PAC-MAN benchmark example, introduced in [43] which is also included in the platform for benchmark cases in computational acoustics from the European Acoustics Association [21]. The model, shown in Figure 8, has the PAC-MAN shape with an opening angle of $3 0 ^ { \circ }$ and radius of 1 m. As in [43, Section 6.1], we consider as excitation a vibration of the surface of the PAC-MAN with cylindrical modes and observe the radiated field $u _ { i }$ at a point in 2 m distance at an angle of $1 0 ^ { \circ }$ . As in [21], the computation was done based on the implementation of the analytical solution provided in [43] by replacing the python module scipy by mpmath for the computation of higher order Bessel functions. In particular, we set the truncation order to 300. The complex acoustic pressure field phasor $u _ { i }$ of the total sound-field versus the frequency f ∈ [2000 Hz, 4000 Hz] is shown in Figure 8 (top, right). We then conduct a convergence study w.r.t. the number of training points, which is depicted in Figure 8 (bottom, left). It can be observed that the complex/real Szeg¨o kernel-based interpolation outperforms the alternative approaches in the range up to about 40 training points. Adding the rational mean function does not further improve the accuracy, but does not harm the accuracy either.

![](images/430c62f4b59fa155fb7cc85c71816c97a8595524f7603717f313c020c1fed2fa.jpg)

![](images/8d0d523927716533feee41e93dc6d5d2818b5d62d1d05b4e38f98f92bbb01f89.jpg)

![](images/0a76ea474bf2f3b929f963070f6c03b66e4b0516ab31f6262f12bda7a7cca6ce.jpg)  
Number of training points n

![](images/43e28881d3575eba4055240de66b87492a298b620a2e19254135eb38c521af34.jpg)  
Number of training points n  
Fig. 9: Top left: Waveguide junction model, taken from CST Microwave Studio [10]. Top right: Complex frequency response functions. Bottom: Convergence studies w.r.t. the number of training points.

Next, we consider an electromagnetic model problem, which is a demonstration example of CST Microwave Studio [10], solving the full set of Maxwell equations in the frequency domain. The model consists of a waveguide junction with 4 ports, which contains a small metallic disk and is connected to an external cavity resonator (see Figure 9). The structure is excited at the first port and simulated using the finite element method in the frequency domain. In particular, we set the solver accuracy of the 3rd order solver to $1 0 ^ { - 6 }$ and use a curved mesh with standard settings. We employ an initial adaptive mesh refinement at 9 GHz, where we set the scattering parameter criterion threshold with 2 subsequent checks to 10−4. As quantities of interest we consider the scattering parameters on a frequency range of $[ 7 \mathrm { G H z } , 9 \mathrm { G H z } ]$ using equidistant sample points, where we restrict ourself to $S _ { 2 1 }$ and $S _ { 4 1 }$ for brevity, however, the results are qualitatively similar for all four scattering parameters. It can be seen that the quantities of interest have a dominant pole at around 8 GHz. This causes the purely kernel-based interpolations to be inferior compared to the rational approximations. However, the proposed combination of kernel-based interpolation and rational approximations leads to satisfactory results, with an accuracy comparable to that of AAA and VF.

The final test case is a vibroacoustic finite element model, taken from [39] and depicted in Figure 10. A 2D Mindlin plate (vibrating structure $D _ { s } )$ is excited by a point force and strongly coupled to a 3D acoustic domain (air cavity $D _ { f } )$ . Then, the response at a point in the fluid is evaluated. See [39] for more details on the model. We consider the frequency response on a frequency interval $\omega \in [ 4 5 0 0 \mathrm { s } ^ { - 1 } , 5 0 0 0 \mathrm { s } ^ { - 1 } ]$ ， shown in Figure 10 (top, right). The convergence study, given in Figure 10 (bottom), indicates that the proposed approach usually achieves an accuracy at least comparable to that of AAA and VF with, at certain points, an observable improvement by about an order of magnitude. It can also be seen that the rational mean function improves the accuracy at the majority of points compared to the pure Szeg¨o kernel-based interpolation.

![](images/13b301f319cfe6c20128ea19df6ffc5973e84d7fd0352483ea006edc82e095d5.jpg)  
Fig. 10: Top left: Vibro-acoustic benchmark problem, based on [39]. Top right: Complex frequency response function. Bottom: Convergence study w.r.t. the number of training points.

5. Conclusion. We have presented a comprehensive framework for kernel-based interpolation of complex-valued functions and frequency response functions. In the complex-valued case, the pseudo-kernel is an additional ingredient, which can be used to improve the interpolation accuracy. We have introduced the concept of complex/real reproducing kernel Hibert spaces to reveal the role of the pseudo-kernel and to establish results on minimum norm interpolation. Furthermore, we have proposed a hybrid method, which complements the kernel-interpolant with a low-order rational function and a new model selection criterion: this extension is crucial to account for dominant poles in applications.

The capabilities of the rational-kernel method have been illustrated with several examples, from circuits to frequency response functions originating from PDE problems. In all examples the performance was at least comparable, in some cases improved, compared to AAA and vector fitting on the same set of training data.

The kernel method was further linked to complex-valued Gaussian process regression, which can be used in future work to include noise, quantify uncertainty and carry out adaptive sampling. To this end, it will be important to correctly account for uncertainties in the estimation of the low-order rational mean function, i.e., uncertainties in the number of poles and the estimated poles and residues. A generalization to the multivariate case, where, e.g., uncertain parameters are considered as well, and comparisons against multivariate AAA [38] or rational Polynomial Chaos [40], would also be of interest.

## Appendix A. Proofs.

A.1. Proof of Theorem 2.4. We assume without loss of generality that $\alpha = 0$ in this proo $\mathrm { f - i . e . }$ , we consider the case of the Hardy space $H ^ { 2 } ( \Gamma _ { 0 } )$ on the right halfplane $\bar { \Gamma _ { 0 } } = \{ s \in \mathbb { C } \mid \Re [ s ] > 0 \}$ . The general case follows by translation.

The fact that $H ^ { 2 } ( \Gamma _ { 0 } )$ is an RKHS is well known. Indeed, recall the one-sided Paley-Wiener theorem (see, e.g., Chapter 8 of [20]): for all $f \in H ^ { 2 } ( \Gamma _ { 0 } )$ , there exists a unique $\widehat { f } \in L ^ { 2 } ( \mathbb { R } _ { + } )$ such that

$$
f ( s ) = \frac { 1 } { \sqrt { 2 \pi } } \int _ { 0 } ^ { + \infty } \widehat { f } ( t ) e ^ { - s t } \mathrm { d } t , \qquad \forall s \in \Gamma _ { 0 } ,\tag{A.1}
$$

and the mapping $f \mapsto { \widehat { f } }$ is a surjective isometry: $\| f \| _ { H ^ { 2 } ( \Gamma _ { 0 } ) } = \| \widehat { f } \| _ { L ^ { 2 } ( \mathbb { R } _ { + } ) } .$ This proves that $H ^ { 2 } ( \Gamma _ { 0 } )$ is a Hilbert space, and a simple application of the Cauchy-Schwarz inequality for $s = x + \mathrm { i } y \in \Gamma _ { 0 }$ yields:

$$
| f ( s ) | \leq { \frac { 1 } { 2 { \sqrt { \pi x } } } } \cdot \| { \widehat { f } } \| _ { L ^ { 2 } ( \mathbb { R } _ { + } ) } ,
$$

which proves that the evaluation functionals are continuous on $H ^ { 2 } ( \Gamma _ { 0 } )$

Let us now determine the kernel k of this RKHS. Let $s _ { 0 } \in \Gamma _ { 0 }$ and set $h = k ( \cdot , s _ { 0 } )$ Then, for any $f \in H ^ { 2 } ( \Gamma _ { 0 } )$ , the reproduction property combined with (A.1) yields:

$$
\langle f , h \rangle _ { H ^ { 2 } ( \Gamma _ { 0 } ) } = f ( s _ { 0 } ) = { \frac { 1 } { \sqrt { 2 \pi } } } \int _ { 0 } ^ { + \infty } \widehat { f } ( t ) e ^ { - s _ { 0 } t } \mathrm { d } t = \left. \widehat { f } , { \frac { 1 } { \sqrt { 2 \pi } } } e ^ { - s _ { 0 } ^ { * } ( \cdot ) } \right. _ { L ^ { 2 } ( \mathbb { R } _ { + } ) } ,
$$

which implies that $\begin{array} { r } { \widehat { h } = \frac { 1 } { \sqrt { 2 \pi } } e ^ { - s _ { 0 } ^ { * } ( \cdot ) } } \end{array}$ since $f \mapsto { \widehat { f } }$ is an isometric isomorphism. The expression of the kernel follows:

$$
k ( s , s _ { 0 } ) = h ( s ) = \frac { 1 } { \sqrt { 2 \pi } } \int _ { 0 } ^ { + \infty } \widehat { h } ( t ) e ^ { - s t } \mathrm { d } t = \frac { 1 } { 2 \pi \left( s + s _ { 0 } ^ { * } \right) } .\tag{A.2}
$$

It remains to show that k is strictly positive definite. For any $m \geq 1$ and $s _ { 1 } , \ldots , s _ { m } \in \Gamma _ { 0 }$ , the kernel matrix $K _ { m } = ( k ( s _ { i } , s _ { j } ) ) _ { 1 \leq i , j \leq m }$ can be seen as the conjugate Gram matrix of $h _ { 1 } , \ldots , h _ { m }$ in $L ^ { 2 } ( \mathbb { R } _ { + } )$ , where $\begin{array} { r } { \bar { h _ { j } } ( t ) = \frac { 1 } { \sqrt { 2 \pi } } e ^ { - s _ { j } ^ { \ast } t } , t \geq 0 } \end{array}$ . Assume that $s _ { 1 } , \ldots , s _ { m }$ are distinct. Then it is well known that the complex exponentials $e ^ { - \bar { s } _ { 1 } ^ { \ast } ( \cdot ) } , \ldots , e ^ { - s _ { m } ^ { \ast } ( \cdot ) }$ are linearly independent entire functions on C. It follows, using the identity theorem, that $h _ { 1 } , \ldots , h _ { m }$ are linearly independent as well. The kernel matrix $K _ { m }$ is thus invertible and, consequently, positive definite. Therefore k is strictly positive definite.

Remark A.1. The expression of the reproducing kernel is also derived in [8, Theorem 2.12] (for the upper half-plane instead of $\Gamma _ { 0 } )$ using a different approach involving the kernel of the Hardy space of the unit disk. Note, however, that the factor 2π in the denominator of (A.2) is missing in [8, Equation (2.9)]; the discrepancy comes from a missing factor $\frac { \mathrm { i } } { 2 \pi }$ in the definition of the norm on $H ^ { p } ( \mathbb { D } )$ on page 14.

A.2. Proof of Proposition 2.7. Take $H = \{ \alpha f _ { 0 } , \alpha \in \mathbb { C } \}$ , where $f _ { 0 } : \mathbb { X } \to \mathbb { C }$ is some fixed function, and define a real inner product over H by $\left. \alpha f _ { 0 } , \beta f _ { 0 } \right. : =$ $\Re \alpha \cdot \Re \beta + 4 \Im \alpha \cdot \Im \beta .$ Assuming that $f _ { 0 } \not \equiv 0 ,$ , the resulting space is complex/real RKHS of dimension two, spanned by $\{ f _ { 0 } , \mathrm { i } f _ { 0 } \}$ . (H is also a complex vector space of dimension 1.)

It not possible to embed H as a subspace of a complex Hilbert space $H _ { \mathbb { C } }$ with inner product $\langle \cdot , \cdot \rangle _ { \mathbb { C } }$ such that $\langle f , g \rangle = \Re \langle f , g \rangle _ { \mathbb { C } }$ for all $f , g \in H$ . To see it, note for instance that $\| f _ { 0 } \| = 1$ while $\| \mathrm { i } f _ { 0 } \| = 2$

A.3. Proof of Proposition 2.9. Let $f \in H , s _ { 0 } \in \mathbb { S }$ and $a _ { 0 } \in \{ \mathrm { R , I } \}$ . Then

(A.3)

$$
\begin{array} { l } { { G _ { a _ { 0 } } \left( f ( s _ { 0 } ) \right) = \left( { \cal A } f \right) \left( s _ { 0 } , a _ { 0 } \right) = \Bigl \langle { \cal A } f , \tilde { k } \left( \cdot , \left( s _ { 0 } , a _ { 0 } \right) \right) \Bigr \rangle _ { \tilde { H } } } } \\ { { = \Bigl \langle f , { \cal A } ^ { - 1 } \Big ( \tilde { k } \left( \cdot , \left( s _ { 0 } , a _ { 0 } \right) \right) \Big ) \Bigr \rangle _ { { \cal H } } . } } \end{array}\tag{A.4}
$$

Taking $a _ { 0 } = \mathrm { R }$ , we have thus proved that $\mathfrak { R } \circ \delta _ { s _ { 0 } } = \langle \cdot , \varphi _ { \mathrm { R } } \left( \cdot , s _ { 0 } \right) \rangle _ { H } ,$ , where

$$
\varphi _ { \mathrm { R } } \left( \cdot , s _ { 0 } \right) = \mathcal { A } ^ { - 1 } \left( \tilde { k } \left( \cdot , \left( s _ { 0 } , \mathrm { R } \right) \right) \right) \in H\tag{A.5}
$$

can be computed as follows:

(A.6)

$$
\Re \left[ \varphi _ { \mathrm { R } } \left( s , s _ { 0 } \right) \right] = \left( { \cal A } \left[ \varphi _ { \mathrm { R } } \left( \cdot , s _ { 0 } \right) \right] \right) ( s , \mathrm { R } ) = \tilde { k } \left( \left( s , \mathrm { R } \right) , \left( s _ { 0 } , \mathrm { R } \right) \right) = k _ { \mathrm { R R } } ( s , s _ { 0 } ) ,\tag{A.7}
$$

The expression of $\varphi _ { \mathrm { { I } } } \left( \cdot , s _ { 0 } \right)$ is derived similarly by taking $a _ { 0 } = \mathrm { I }$ in (A.4).

A.4. Proof of Proposition 2.11. In a real or complex RKHS, it is well known that the partial kernel functions $k ( \cdot , s _ { 0 } ) , s \in \mathbb { S }$ , span a dense subset of the Hilbert space. Moreover, recall that the bijection A defined in Section 2.1 is an isometric isomorphism between H and a real RKHS H˜ on $\tilde { \mathbb { S } } = \mathbb { S } \times \{ \mathrm { R } , \mathrm { I } \}$ , whose kernel $\tilde { k }$ can be recovered from k and c by inverting (2.9)–(2.10). The claim then follows from the observation that any function on S˜ of the form

$$
\tilde { g } = \sum _ { i = 1 } ^ { n } \alpha _ { i } \tilde { k } \left( \cdot , \left( s _ { i } , \mathrm { R } \right) \right) + \sum _ { i = 1 } ^ { n } \beta _ { i } \tilde { k } \left( \cdot , \left( s _ { i } , \mathrm { I } \right) \right) ,
$$

where $\alpha _ { 1 } , \beta _ { 1 } , \ldots , \alpha _ { n } , \beta _ { n } \in \mathbb { R }$ , corresponds to the image by A of

$$
\begin{array} { l } { g = \displaystyle \sum _ { i = 1 } ^ { n } \alpha _ { i } \mathcal { A } ^ { - 1 } \left( \tilde { k } \left( \cdot , \left( s _ { i } , \mathrm { R } \right) \right) \right) + \displaystyle \sum _ { i = 1 } ^ { n } \beta _ { i } \mathcal { A } ^ { - 1 } \left( \tilde { k } \left( \cdot , \left( s _ { i } , \mathrm { I } \right) \right) \right) } \\ { = \displaystyle \sum _ { i = 1 } ^ { n } \alpha _ { i } \varphi _ { \mathrm { R } } \left( \cdot , s _ { i } \right) + \sum _ { i = 1 } ^ { n } \beta _ { i } \varphi _ { \mathrm { I } } \left( \cdot , s _ { i } \right) } \\ { = \displaystyle \sum _ { i = 1 } ^ { n } \gamma _ { i } k \left( \cdot , s _ { i } \right) + \sum _ { i = 1 } ^ { n } \gamma _ { i } ^ { * } c \left( \cdot , s _ { i } \right) , \qquad \mathrm { w i t h ~ } \gamma _ { i } = \frac { 1 } { 2 } \left( \alpha _ { i } + \mathrm { i } \beta _ { i } \right) . } \end{array}
$$

A.5. Proof of Theorem 2.13. Assume first that k and c are the complex kernel and pseudo-kernel associated to a given complex/real RKHS H. Let $\tilde { \xi }$ denote a zero-mean $( \mathrm { e . g . }$ , Gaussian) real-valued random process indexed by S with covariance function equal to the kernel ˜k of the real RKHS $\bar { \tilde { H } } = A H$ , and set $\xi = \tilde { \xi } ( \cdot , \mathrm { R } ) + \mathrm { i } \tilde { \xi } ( \cdot , \mathrm { I } )$ Then ξ is a complex-valued random process on S, with covariance function k and pseudo-covariance function c; indeed, for all $s , s _ { 0 } \in \mathbb { S }$ ，

$$
\begin{array} { r l } & { \mathsf { E } \left( \xi ( s ) \xi ( s _ { 0 } ) ^ { * } \right) = \Bigl ( \tilde { k } \left( \left( s , \mathrm { R } \right) , \left( s _ { 0 } , \mathrm { R } \right) \right) + \tilde { k } \left( \left( s , \mathrm { I } \right) , \left( s _ { 0 } , \mathrm { I } \right) \right) \Bigr ) } \\ & { \quad + \mathrm { i } \left( \tilde { k } \left( \left( s , \mathrm { I } \right) , \left( s _ { 0 } , \mathrm { R } \right) \right) - \tilde { k } \left( \left( s , \mathrm { R } \right) , \left( s _ { 0 } , \mathrm { I } \right) \right) \right) = k ( s , s _ { 0 } ) , } \end{array}
$$

and similarly $\mathsf E \left( \xi ( s ) \xi ( s _ { 0 } ) \right) = c ( s , s _ { 0 } )$ . It follows readily that k is Hermitian and positive definite, and that c is symmetric, which proves i) and ii).

Pick $s _ { 1 } , \ldots s _ { n } \in \mathbb { S }$ , and set $K _ { n } = \left( k ( s _ { i } , s _ { j } ) \right) _ { 1 \leq i , j \leq n }$ and $C _ { n } = \left( c ( s _ { i } , s _ { j } ) \right) _ { 1 < i , j < n } .$ Then $K _ { n }$ and $C _ { n }$ are respectively the covariance and pseudo-covariance matrix of the random vector $Z = ( \xi ( \overset { \cdot } { s _ { 1 } } ) , \ldots , \overset { \cdot } { \xi } ( s _ { n } ) ) ^ { \mathrm { T } }$ , and thus iv) is precisely the “only $\mathrm { i f } ^ { \dag }$ part the following result, due to [34].

Proposition A.2. Let $n \in \mathbb { N } ^ { * }$ . Let K be a complex, Hermitian, positive definite matrix of order n, and let C be a complex, symmetric matrix of the same size. Then there exists a complex random vector $Z$ with covariance matrix K and pseudocovariance matrix C if, and only if, $K ^ { * } - C ^ { \mathrm { H } } K ^ { - 1 } C$ is positive semi-definite.

It remains to prove iii): let $u \in$ ker $K _ { n }$ . Then $u ^ { \mathrm { H } } K _ { n } u = \mathsf { E } \left( \left| u ^ { \mathrm { H } } Z \right| ^ { 2 } \right) = 0$ , therefore $u ^ { \mathrm { H } } Z = 0$ almost surely, and as a consequence:

$$
C _ { n } ^ { * } u \ = \ \mathsf E \left( Z Z ^ { \mathrm { T } } \right) ^ { * } u \ = \ \mathsf E \left( Z ^ { * } Z ^ { \mathrm { H } } u \right) \ = \ \mathsf E \left( Z ^ { * } ( u ^ { \mathrm { H } } Z ) ^ { \mathrm { H } } \right) \ = \ 0 .
$$

This completes the proof of $\mathrm { i ) - i v ) }$

Conversely, assume now that k and c are two functions from $\mathbb { S } \times \mathbb { S }$ to $\mathbb { C } ,$ such that $\mathrm { i ) - i v ) }$ hold. Then it is easy to see that there is a unique function $\tilde { k } : \mathbb { S } \times \{ \mathrm { R } , \mathrm { I } \}  \mathbb { I }$ R such that (2.12)–(2.13) hold, given by

$$
\begin{array} { r c l } { { \displaystyle k _ { \mathrm { R R } } \big ( s , s _ { 0 } \big ) ~ = ~ \frac { 1 } { 2 } \Re \left( k \big ( s , s _ { 0 } \big ) + c \big ( s , s _ { 0 } \big ) \right) } } \\ { { \displaystyle k _ { \mathrm { I I } } \big ( s , s _ { 0 } \big ) ~ = ~ \frac { 1 } { 2 } \Re \left( k \big ( s , s _ { 0 } \big ) - c \big ( s , s _ { 0 } \big ) \right) } } \\ { { \displaystyle k _ { \mathrm { I R } } \big ( s , s _ { 0 } \big ) ~ = ~ \frac { 1 } { 2 } \Im \left( k \big ( s , s _ { 0 } \big ) + c \big ( s , s _ { 0 } \big ) \right) ~ = ~ k _ { \mathrm { R I } } \big ( s _ { 0 } , s \big ) . } } \end{array}
$$

It remains to prove that $\tilde { k }$ is positive definite. It is easy to see that this is true ${ \mathrm { i f } } ,$ and only if, the matrices $K _ { n }$ and $C _ { n }$ defined above are the covariance and pseudo-covariance matrices of a complex random vector $Z ,$ for any choice of the points $s _ { 1 } , \ldots , s _ { n } \in \mathbb { S }$ . Pick such a set of points, and let r denote the rank of $K _ { n }$ Assume without loss of generality that

$$
K _ { n } \ = \ \left( { \begin{array} { c c } { K _ { 1 1 } } & { K _ { 1 2 } } \\ { K _ { 1 2 } ^ { \mathrm { H } } } & { K _ { 2 2 } } \end{array} } \right) ,\tag{A.8}
$$

with $K _ { 1 1 }$ a positive definite $r \times r$ matrix. Then $K _ { 2 2 } = K _ { 1 2 } ^ { \mathrm { H } } K _ { 1 1 } ^ { - 1 } K _ { 1 2 }$ and

$$
K _ { n } \ = \ M \left( \begin{array} { c c } { { K _ { 1 1 } } } & { { 0 } } \\ { { 0 } } & { { 0 } } \end{array} \right) M ^ { \mathrm { H } } , \qquad \mathrm { w h e r e } \ M \ = \ \left( \begin{array} { c c } { { \mathrm { I } _ { r } } } & { { 0 } } \\ { { K _ { 1 2 } ^ { \mathrm { H } } K _ { 1 1 } ^ { - 1 } } } & { { \mathrm { I } _ { n - r } } } \end{array} \right)\tag{A.9}
$$

Denote by $C _ { 1 1 }$ the upper-left $r \times r$ block in $C _ { n } .$ Then it follows from iv) that $K _ { 1 1 } ^ { * } - C _ { 1 1 } ^ { \mathrm { H } } K _ { 1 1 } ^ { - 1 } C _ { 1 1 }$ is positive semi-definite, and thus by Proposition A.2 there exists a complex random vector $Z _ { 1 }$ of size r with covariance matrix $K _ { 1 1 }$ and pseudo-covariance matrix $C _ { 1 1 }$ . It is then clear from (A.9) that $K _ { n }$ is the covariance matrix of

$$
Z = M \left( \begin{array} { c } { { Z _ { 1 } } } \\ { { 0 } } \end{array} \right) .
$$

To complete the proof, it remains to observe that $C _ { n }$ is the pseudo-covariance matrix of Z :

$$
C _ { n } \ = \ M \ \left( \begin{array} { c c } { { C _ { 1 1 } } } & { { 0 } } \\ { { 0 } } & { { 0 } } \end{array} \right) M ^ { \mathrm { T } } \ = \ \mathsf E \left( Z Z ^ { \mathrm { T } } \right) ,\tag{A.10}
$$

which follows from the facts that $C _ { n }$ is symmetric and that ker $K _ { n } \subseteq$ ker $C _ { n } ^ { * } .$ , respectively by ii) and iii).

A.6. Proof of Theorem 2.14. Using the bijection A defined in Section 2.1, the interpolation problem on S with complex-valued data $( s _ { 1 } , y _ { 1 } ) , \ldots , ( s _ { n } , y _ { n } )$ can be reformulated as an interpolation problem on $\tilde { \mathbb { S } } = \mathbb { S } \times \{ \mathrm { R } , \mathrm { I } \}$ with real-valued data $( ( s _ { 1 } , \mathrm { R } ) , \mathfrak { R } ( y _ { 1 } ) ) , ( ( s _ { 1 } , \mathrm { I } ) , \mathfrak { S } ( y _ { 1 } ) ) , \ldots , ( ( s _ { n } , \mathrm { R } ) , \mathfrak { R } ( y _ { n } ) ) , ( ( s _ { n } , \mathrm { I } ) , \mathfrak { S } ( y _ { n } ) )$ . The claim then follows from Theorem 2.3 using, as in the proof of Proposition 2.11, the fact that A is an isometric isomorphism between H and the real RKHS $\tilde { H } = \mathcal { A } ( H )$ .

A.7. Proof of Theorem $ \mathbf { 2 . 1 5 . } \ i ) \Rightarrow i i )$ . Let H denote a complex/real RKHS on S with complex kernel k, such that (2.16) holds. Let c denote the pseudo-covariance of H. Let $s _ { 0 } \in \mathbb { S }$ . It follows from Proposition 2.11 that

$$
f _ { \gamma } = \gamma k ( \cdot , s _ { 0 } ) + \gamma ^ { \ast } c ( \cdot , s _ { 0 } )
$$

is in H for all $\gamma \in \mathbb { C }$ . Using (2.16), we see then that

$$
\begin{array} { l } { { f _ { \gamma } ( s ^ { * } ) = \gamma k ( s ^ { * } , s _ { 0 } ) + \gamma ^ { * } c ( s ^ { * } , s _ { 0 } ) } } \\ { { \mathrm { } } } \\ { { \mid = \gamma c ( s , s _ { 0 } ) ^ { * } + \gamma ^ { * } k ( s , s _ { 0 } ) ^ { * } = f _ { \gamma } ( s ) ^ { * } } } \end{array}
$$

holds for all $\gamma \in \mathbb { C }$ . This yields in particular that $c ( s , s _ { 0 } ) = k ( s ^ { * } , s _ { 0 } ) ^ { * } = k ( s _ { 0 } , s ^ { * } )$ , and the claim follows from the symmetry of c:

$$
c ( s , s _ { 0 } ) = c ( s _ { 0 } , s ) = k ( s , s _ { 0 } ^ { * } ) .
$$

Note that we have actually proved a little more than ii): if i) holds, then ii) holds for the same complex/real RKHS H. Since we will now prove that $i i ) \Rightarrow i i i ) \Rightarrow i )$ ， it follows that the complex/real RKHS with complex kernel k and pseudo-kernel c defined by (2.17), if it exists, is the only complex/real RKHS with complex kernel k such that (2.16) holds.

$i i ) \Rightarrow i i i )$ . Let H denote a complex/real RKHS on S with complex kernel k. Assume that the pseudo-kernel c satisfies (2.17). Then, for all $s , s _ { 0 } \in \mathbb { S }$

$$
k ( s , s _ { 0 } ^ { * } ) = c ( s , s _ { 0 } ) = c ( s _ { 0 } , s ) = k ( s _ { 0 } , s ^ { * } ) .
$$

$i i i ) \Rightarrow i )$ . Let k denote a Hermitian positive definite kernel on S such that

$$
\forall s , s _ { 0 } \in \mathbb { S } , \quad k ( s , s _ { 0 } ^ { * } ) = k ( s _ { 0 } , s ^ { * } ) .\tag{A.11}
$$

Let $( H _ { \mathbb { C } } , \langle \cdot , \cdot \rangle _ { \mathbb { C } } )$ denote the complex RKHS with kernel k and let $\langle \cdot , \cdot \rangle _ { \mathbb { R } } = \Re \langle \cdot , \cdot \rangle _ { \mathbb { C } } .$ Then, as observed in Remark $2 . 6 , ( H _ { \mathbb { C } } , \langle \cdot , \cdot \rangle _ { \mathbb { R } } )$ is a complex/real RKHS. The associated real and imaginary evaluation kernels, which we denote by $\varphi _ { \mathrm { { R } } } ^ { \diamondsuit }$ and $\varphi _ { \mathrm { I } } ^ { \diamond }$ respectively, are easily seen to be given by $\varphi _ { \mathrm { { R } } } ^ { \diamond } = k$ and $\varphi _ { \mathrm { { I } } } ^ { \diamond } = \mathrm { { i } } k ,$ and the complex kernel and pseudo-kernel follow:

$$
k ^ { \diamond } = \varphi _ { \mathrm { { R } } } ^ { \diamond } - \mathrm { i } \varphi _ { \mathrm { { I } } } ^ { \diamond } = 2 k \quad \mathrm { a n d } \quad c ^ { \diamond } = \varphi _ { \mathrm { { R } } } ^ { \diamond } + \mathrm { i } \varphi _ { \mathrm { { I } } } ^ { \diamond } = 0 .
$$

Now let H denote the subset of all the functions $f \in H _ { \mathbb { C } }$ that satisfy (2.16): H is clearly a real subspace of $H _ { \mathbb { C } } .$ and thus $\left( H , \langle \cdot , \cdot \rangle _ { \mathbb { R } } \right)$ is a complex/real RKHS as well.

Moreover, for any $f \in H$

$$
\begin{array} { l } { { \displaystyle \Re f ( s ) = \Re \left\{ \frac 1 2 \left( f ( s ) + f ( s ^ { * } ) ^ { * } \right) \right\} } } \\ { { \displaystyle = \frac 1 2 \left\{ \langle f , \varphi _ { \mathrm { \scriptscriptstyle R } } ^ { \diamond } ( \cdot , s ) \rangle _ { \mathbb { R } } + \langle f , \varphi _ { \mathrm { \scriptscriptstyle R } } ^ { \diamond } ( \cdot , s ^ { * } ) \rangle _ { \mathbb { R } } \right\} } } \\ { { \displaystyle = \left. f , \frac 1 2 \left( \varphi _ { \mathrm { \scriptscriptstyle R } } ^ { \diamond } ( \cdot , s ) + \varphi _ { \mathrm { \scriptscriptstyle R } } ^ { \diamond } ( \cdot , s ^ { * } ) \right) \right. _ { \mathbb { R } } . } } \end{array}
$$

As a consequence of $\mathrm { ( A . 1 1 ) }$ , the function $\textstyle \frac { 1 } { 2 } \left( \varphi _ { \mathrm { { R } } } ^ { \diamond } ( \cdot , s ) + \varphi _ { \mathrm { { R } } } ^ { \diamond } ( \cdot , s ^ { \ast } ) \right)$ in this inner product satisfies, for all $s _ { 0 } \in \mathbb { S } .$

$$
\frac { 1 } { 2 } \left( \varphi _ { \mathrm { R } } ^ { \diamond } \left( s _ { 0 } , s \right) ^ { \ast } + \varphi _ { \mathrm { R } } ^ { \diamond } \left( s _ { 0 } , s ^ { \ast } \right) ^ { \ast } \right) = \frac { 1 } { 2 } \left( \varphi _ { \mathrm { R } } ^ { \diamond } \left( s , s _ { 0 } \right) + \varphi _ { \mathrm { R } } ^ { \diamond } \left( s ^ { \ast } , s _ { 0 } \right) \right) .
$$

Hence, it is an element of $H$ , which proves that the real evaluation functional $\varphi _ { \mathrm { R } }$ of $\left( H , \langle \cdot , \cdot \rangle _ { \mathbb { R } } \right)$ is given by

$$
\varphi _ { \mathrm { R } } ( s , s _ { 0 } ) = \frac { 1 } { 2 } \left( \varphi _ { \mathrm { R } } ^ { \diamond } ( s , s _ { 0 } ) + \varphi _ { \mathrm { R } } ^ { \diamond } ( s , s _ { 0 } ^ { \ast } ) \right) = \frac { 1 } { 2 } \left( k ( s , s _ { 0 } ) + k ( s , s _ { 0 } ^ { \ast } ) \right) .
$$

Similarly for the imaginary evaluation functional $\varphi _ { \mathrm { I } }$ :

$$
\varphi _ { \mathrm { I } } ( s , s _ { 0 } ) = \frac { 1 } { 2 } \left( \varphi _ { \mathrm { I } } ^ { \diamondsuit } ( s , s _ { 0 } ) - \varphi _ { \mathrm { I } } ^ { \diamondsuit } ( s , s _ { 0 } ^ { \ast } ) \right) = \frac { \mathrm { i } } { 2 } \left( k ( s , s _ { 0 } ) - k ( s , s _ { 0 } ^ { \ast } ) \right) .
$$

Therefore $\varphi _ { \mathrm { R } } - \mathrm { i } \varphi _ { \mathrm { I } } = k$ is the complex kernel of $( H , \langle \cdot , \cdot \rangle _ { \mathbb { R } } )$ , which proves $i )$

To prove the remaining assertions, assume that i–iii) hold. Let G denote the closed linear span of $\{ k ( \cdot , s _ { 0 } ) ; s _ { 0 } \in \mathbb { S } \}$ over R. Then we have $G + \mathrm { i } G = H _ { \mathbb { C } }$ , and it follows from (A.11) that $G \subseteq H$ . Observing that

$$
\mathrm { i } H = \{ f \in H _ { \mathbb { C } } \mid \forall s \in \mathbb { S } , f ( s ^ { * } ) = - f ( s ) ^ { * } \} ,
$$

we conclude that $H \cap \operatorname { i } H = \{ 0 \}$ , therefore $G = H$ and $H \oplus \mathrm { i } H = H _ { \mathbb { C } }$

A.8. Proof of Theorem 2.16. Observe first that, without loss of generality, we can add m extra data points $( s _ { i } , y _ { i } )$ , for some $m \leq n$ , in such way that 1) the points $s _ { i } \in \mathbb { S } \ ( 1 \leq i \leq n + m )$ are still distinct, and 2) for each i we have $s _ { j } = s _ { i } ^ { * }$ and $y _ { j } = y _ { i } ^ { * }$ for some j.

Existence. Since k is strictly positive definite, we can find $\alpha _ { 1 } , . . . , \alpha _ { n + m } \in \mathbb { C }$ such that $\begin{array} { r } { h = \sum _ { i = 1 } ^ { n + m } \alpha _ { i } k ( \cdot , s _ { i } ) } \end{array}$ interpolates the extended data $( s _ { 1 } , y _ { 1 } ) , \dotsc , ( s _ { n + m } , y _ { n + m } )$ This function h belongs to $H _ { \mathbb { C } }$ but not in general to H. Set $\begin{array} { r } { g ( s ) = \frac { 1 } { 2 } \left( h ( s ) + h ( s ^ { \ast } ) ^ { \ast } \right) } \end{array}$ Then g clearly satisfies the symmetry condition $( g ( s ^ { * } ) = g ( s ) ^ { * }$ for all $s \in \mathbb { S } )$ and still interpolates the extended data $( s _ { 1 } , y _ { 1 } ) , \dotsc , ( s _ { n + m } , y _ { n + m } )$ . Moreover, using iii) from Theorem 2.15, we obtain that

$$
g ( s ) = \frac { 1 } { 2 } \sum _ { i = 1 } ^ { n + m } \left( \alpha _ { i } k ( s , s _ { i } ) + \alpha _ { i } ^ { * } k ( s , s _ { i } ^ { * } ) \right) ,
$$

which shows that $g \in H _ { \mathbb { C } }$ , and thus $g \in H$ . Besides, we easily see using (2.17) that: if $s _ { i } = s _ { i } ^ { * }$ then

$$
\frac { 1 } { 2 } \Bigl \{ \alpha _ { i } k ( s , s _ { i } ) + \alpha _ { i } ^ { * } k ( s , s _ { i } ^ { * } ) \Bigr \} = \gamma _ { i } k ( s , s _ { i } ) + \gamma _ { i } ^ { * } c ( s , s _ { i } )\tag{A.12}
$$

with $\begin{array} { r } { \gamma _ { i } = \frac { 1 } { 2 } \alpha _ { i } . } \end{array}$ and if $s _ { j } = s _ { i } ^ { * }$ with $i \neq j$ then

$$
\begin{array} { l } { \displaystyle \frac { 1 } { 2 } \Big \{ \big ( \alpha _ { i } k ( s , s _ { i } ) + \alpha _ { i } ^ { * } k ( s , s _ { i } ^ { * } ) \big ) + \big ( \alpha _ { j } k ( s , s _ { j } ) + \alpha _ { j } ^ { * } k ( s , s _ { j } ^ { * } ) \big ) \Big \} } \\ { \displaystyle \quad = \big ( \gamma _ { i } k ( s , s _ { i } ) + \gamma _ { i } ^ { * } c ( s , s _ { i } ) \big ) + \big ( \gamma _ { j } k ( s , s _ { j } ) + \gamma _ { j } ^ { * } c ( s , s _ { j } ) \big ) } \end{array}\tag{A.13}
$$

with $\begin{array} { r } { \gamma _ { i } = \frac { 1 } { 2 } \left( \alpha _ { i } + \alpha _ { j } ^ { * } \right) } \end{array}$ and $\gamma _ { j } ~ = ~ 0$ . It follows that g can be rewritten under the form (2.15), using the fact that $\gamma _ { j } = 0$ in (A.13) to get rid of the m extra terms. Thus ${ \boldsymbol { \gamma } } = \left( \gamma _ { 1 } , \ldots , \gamma _ { n } \right) ^ { \mathrm { T } }$ solves (2.14), which proves the “existence” part of the theorem.

Uniqueness. Let $g \in H$ denote a function of the form (2.15), where the coefficients $\gamma _ { i }$ are such that (2.14) holds. Using the property that $c ( s , s _ { i } ) = k ( s , s _ { i } ^ { * } )$ , any such function can be rewritten as $\begin{array} { r } { g = \sum _ { i = 1 } ^ { n + m } \alpha _ { i } k ( \cdot , s _ { i } ) } \end{array}$ . Moreover, since the si’s are n + m distinct points in S and k is strictly positive definite, the coefficients $\alpha _ { i } \in \mathbb { C }$ are uniquely determined by the interpolation conditions: $g ( s _ { i } ) = y _ { i } , 1 \leq i \leq n + m$ . The first n conditions come directly from (2.14), and the m additional conditions must hold as well by symmetry, since $g \in H$

For each i such that $s _ { i } = s _ { i } ^ { * }$ , it is easily seen that $\alpha _ { i } = \gamma _ { i } + \gamma _ { i } ^ { * }$ is real, and thus the value of $\gamma _ { i }$ is uniquely determined by $\alpha _ { i }$ and the additional condition that $\gamma _ { i } = \gamma _ { i } ^ { * }$ . Similarly, if $s _ { i } = s _ { j } ^ { * }$ for some $i , j \leq n , i \neq j $ then $\alpha _ { i } = \gamma _ { i } + \gamma _ { j } ^ { * } , \alpha _ { j } = \gamma _ { i } ^ { * } + \gamma _ { j }$ , and therefore $\gamma _ { i } , \gamma _ { j }$ are uniquely determined by $\alpha _ { i } , \alpha _ { j }$ and the condition $\gamma _ { i } = \gamma _ { j } ^ { \ast }$ . Finally, if $s _ { i } = s _ { j } ^ { * }$ for some $i \leq n$ and $j > n$ , then $\alpha _ { i } = \gamma _ { i }$ We have thus proved that there is a unique ${ \boldsymbol { \gamma } } = \left( \gamma _ { 1 } , \ldots , \gamma _ { n } \right) ^ { \mathrm { T } }$ , with the property that $\gamma _ { i } = \gamma _ { j } ^ { * }$ when $s _ { i } = s _ { j } ^ { * }$ , such that (2.14) holds.

## Appendix B. Details on parameter optimization.

B.1. Penalized log-likelihood criterion. We select the parameters α and $\sigma ^ { 2 }$ of the the Szeg¨o kernel $\sigma ^ { 2 } k _ { \alpha }$ (cf. Section 3 in the article), together with the dominant poles $\mathbf { p } = \left( p _ { 1 } , \ldots , p _ { K } \right)$ in the case of the hybrid method, by maximizing a penalized log-likelihood criterion:

$$
J \left( \alpha , \sigma ^ { 2 } , \mathbf { p } \right) \ = \ \underset { \mathbf { r } \in \mathbb { C } ^ { K } } { \operatorname* { m a x } } \ln \big ( p \left( \mathbf { y } | \alpha , \sigma ^ { 2 } , \mathbf { p } , \mathbf { r } \right) \big ) + \ln ( \rho ( \alpha ) ) ,\tag{B.1}
$$

where the first term is the log-likelihood of the model, maximized (profiled) analytically with respect to the residues r of the rational mean function model m, and the second term is a penalty term, designed to pull α away from 0.

More precisely, we take for $\rho ( \alpha )$ the probability density function (pdf) of a lognormal random variable with parameters $\mu _ { \alpha }$ (to be specified) and $\sigma _ { \alpha } = 3 ;$ in other words, we use a “vague” prior distribution on $\alpha ,$ such that $\log ( \alpha )$ is Gaussian with mean $\mu _ { \alpha }$ and variance $\sigma _ { \alpha } ^ { 2 }$ . The parameter $\mu _ { \alpha }$ is chosen in such a way that the lognormal density for α has its mode at $| \Omega | = \omega _ { \mathrm { m a x } } - \omega _ { \mathrm { m i n } }$ , or equivalently that the prior density for $\alpha / \left| \Omega \right|$ has its mode at 1. Using that the mode of the lognormal density is at $e ^ { \mu _ { \alpha } - \sigma _ { \alpha } ^ { 2 } }$ , we deduce that $\mu _ { \alpha } = \sigma _ { \alpha } ^ { 2 } + \ln | \Omega |$ . The resulting pdf

$$
\rho ( \alpha ) = \frac { 1 } { \alpha \sigma _ { \alpha } \sqrt { 2 \pi } } \exp \bigl ( \frac { - ( \ln ( \alpha ) - \mu _ { \alpha } ) ^ { 2 } } { 2 \sigma _ { \alpha } ^ { 2 } } \bigr )\tag{B.2}
$$

is shown in Figure 11 for $| \Omega | = 1$ . It can be seen that the chosen parameters allow for the choice of α within a range of several orders of magnitude.

![](images/14ba544b0eb473be639c771ee840dac1c29fa638cf9f0d35ff8d0928d06d1d81.jpg)

![](images/7886287e241c292f8a13bbe2fba3bbc5cae2696969e16e93db1bdf3ec5d12c7c.jpg)  
Fig. 11: Log-normal prior on hyper-parameter α for $| \Omega | = 1$ . Left: log-normal prior density of α. Note that the mode of the density is indeed at $\alpha = | \Omega | = 1$ . Right: prior density of $\log _ { 1 0 } ( \alpha )$ . This is a Gaussian density with mean $\mu _ { \alpha } / \ln ( 1 0 )$ ≈ 3.91 and standard deviation $\sigma _ { \alpha } /$ ln(10) ≈ 1.30.

The penalized log-likelihood criterion (B.1) is maximized numerically using bound-constrained gradient-based optimization—more precisely, interior point algorithm available from Matlab’s fmincon function—with a multistart procedure. Details about the bounds for the search domain and the initial points for the local search are provided in Sections B.2–B.3.

Remark B.1. This parameter selection procedure can be considered as maximum a posteriori estimate in the Bayesian sense. Indeed, the penalized log-likelihood criterion (B.1) can be seen as the log-posterior density, up to a constant, assuming a lognormal prior for α and an improper uniform prior for all the other parameters.

Remark B.2. Even when the complex kernel k is strictly positive definite, the distribution of data under the GP model does not always admit a probability density function with respect to Lebesgue’s measure on $\mathbb { R } ^ { 2 n }$ (cf. related discussion regarding the strict positive definiteness of ˜k in Section 2.2 of the article). When this happens, a suitable reference measure has to be used in order to define the likelihood function. For instance, when the pseudo-kernel $c ( s , s _ { 0 } ) = k ( s , s _ { 0 } ^ { * } )$ is used to enforce the symmetry condition, the value at $\omega = 0$ must be real, which yields a degenerate distribution if the response is evaluated at $\omega = 0 \mathrm { : }$ the solution is simply to remove the imaginary part of the response at this point from the vector of observed variables. See Section 2 of [25] for related considerations.

B.2. Bounds for the search domain. We optimize with respect to the transformed kernel parameters

$$
\begin{array} { l } { { \theta _ { 1 } = \ln \left( \frac { \sigma ^ { 2 } } { 2 \pi } \right) , } } \\ { { \theta _ { 2 } = \alpha , } } \end{array}
$$

within the optimization bounds

$$
\begin{array} { r l r } { - 1 5 } & { \le } & { \theta _ { 1 } \le 1 5 , } \\ { \quad } & { } & { \mathrm { \small ~ 1 0 ^ { - 6 } | \Omega | } } \\ { \quad } & { } & { \mathrm { \small ~ 1 0 ^ { - 6 } | \Omega | } } \end{array}
$$

where $\left| \Omega \right| = \omega _ { \operatorname* { m a x } } - \omega _ { \operatorname* { m i n } } = \operatorname* { m a x } \left\{ \omega _ { i } , 1 \leq i \leq n \right\} - \operatorname* { m i n } \left\{ \omega _ { i } , 1 \leq i \leq n \right) .$

For the hybrid model, the poles are optimized simultaneously with the kernel hyper-parameters, within the bounds

$$
\begin{array} { r l r } & { } & { - | \Omega | \le \mathfrak { R } ( p _ { i } ) \le - 1 0 ^ { - 6 } | \Omega | , } \\ & { } & { \displaystyle \operatorname* { m a x } \left\{ 1 0 ^ { - 6 } | \Omega | , \ \omega _ { \operatorname* { m i n } } - \frac { | \Omega | } { 3 } \right\} \le \mathfrak { I } ( p _ { i } ) \le \omega _ { \operatorname* { m a x } } + \frac { | \Omega | } { 3 } . } \end{array}
$$

The bounds are enlarged, if needed, in such a way that all the poles in the starting point of the optimization are contained within them.

B.3. Starting point(s). We use a multistart procedure to optimize the kernel parameters α and $\sigma ^ { 2 }$ . More precisely, we start $N _ { \mathrm { m s } } = 2 0$ local optimizations, with the initial value of α uniformly distributed between $1 0 ^ { - 6 } | \Omega |$ and |Ω|. For a given value of α, and a given choice of poles in the case of the hybrid algorithm, the GLS (generalized least squares) estimate is used as a starting point for $\sigma ^ { 2 }$

For the poles in the hybrid algorithm, we start from equidistant poles $p _ { 1 } , \ldots , p _ { K }$ close to the frequency axis:

$$
p _ { k } \ = \ - \delta _ { \Re } \ | \Omega | \ + \ \mathrm { i } \left( \omega _ { \mathrm { m i n } } + \left( k - \frac { 1 } { 2 } \right) \delta _ { \Im } \right) , \qquad 1 \le k \le K ,
$$

where $\delta _ { \Re } = 1 0 ^ { - 3 }$ (weak attenuation) and $\delta _ { \mathbb { S } } = \left| \Omega \right| / K _ { \operatorname* { m a x } }$ . The kernel parameters are initialized as described previously (with the GLS estimate for $\sigma ^ { 2 }$ and a multi-start procedure for α).

Acknowledgments. We thank Christopher Blech, Harikrishnan Sreekumar and Sabine Langer for suggesting acoustic benchmarks and for providing the implementation of the finite element solver used to compute the vibroacoustics data set.

## REFERENCES

[1] A. C. Antoulas, S. Lefteriu, A. C. Ionita, P. Benner, and A. Cohen, A tutorial introduction to the loewner framework for model reduction, in Model Reduction and Approximation: Theory and Algorithms, vol. 15, SIAM, 2017, pp. 335–376.

[2] L. Baratchart, M. Cardelli, and M. Olivi, Identification and rational L2 approximation: a gradient algorithm, Automatica, 27 (1991), pp. 413–417.

[3] S. Basak, S. Petit, J. Bect, and E. Vazquez, Numerical issues in maximum likelihood parameter estimation for gaussian process interpolation, in Machine Learning, Optimization, and Data Science. LOD 2021, G. Nicosia, V. Ojha, E. La Malfa, G. La Malfa, G. Jansen, P. M. Pardalos, G. Giuffrida, and R. Umeton, eds., Springer International Publishing, Cham, 2022, pp. 116–131.

[4] J. Bect, E. Vazquez, et al., STK: a Small (Matlab/Octave) Toolbox for Kriging. Release 2.8, 2023, https://github.com/stk-kriging/stk/.

[5] R. Boloix-Tortosa, J. J. Murillo-Fuentes, F. J. Payan-Somet, and F. P ´ erez-Cruz ´ , Complex Gaussian processes for regression, IEEE Trans. Neural Netw. Learn. Syst., 29 (2018), pp. 5499–5511.

[6] R. Boloix-Tortosa, J. J. Murillo-Fuentes, I. Santos, and F. Perez-Cruz ´ , Widely linear complex-valued kernel methods for regression, IEEE Trans. Signal. Process., 65 (2017), pp. 5240–5248.

[7] F. Bonizzoni, F. Nobile, I. Perugia, and D. Pradovera, Least-squares Pad´e approximation of parametric and stochastic Helmholtz maps, Adv. Comput. Math., 46 (2020), pp. 1–28.

[8] J. Bonyo, Reproducing kernels for Hardy and Bergman spaces of the upper half plane, Commun. Adv. Math. Sci., 3 (2020), pp. 13–23.

[9] J. Burbea and P. R. Masani, Banach and Hilbert Spaces of Vector-Valued Functions: Their General Theory and Applications to Holomorphy, Pitman Publishing, Boston, 1984.

[10] Dassault Systemes \` , CST STUDIO SUITE 2019, https://www.3ds.com/products/simulia/ cst-studio-suite.

[11] D. Deschrijver, M. Mrozowski, T. Dhaene, and D. De Zutter, Macromodeling of multiport systems using a fast implementation of the vector fitting method, IEEE Microw. Wireless Compon. Lett., 18 (2008), pp. 383–385.

[12] T. A. Driscoll, N. Hale, and L. N. Trefethen, Chebfun Guide, Pafnuty Publications, Oxford, 2014.

[13] J. N. Fuhg, A. Fau, and U. Nackenhorst, State-of-the-art and comparative review of adaptive sampling methods for Kriging, Arch. Comput. Methods Eng., (2021), pp. 2689–2747.

[14] M. Fuhrlander and S. Sch ¨ ops ¨ , A blackbox yield estimation workflow with Gaussian process regression for industrial problems, J. Math. Ind., 10 (2020).

[15] N. Georg, Surrogate modeling and uncertainty quantification for radio frequency and optical applications, phd thesis, TU Darmstadt, Darmstadt, Germany, 2021.

[16] N. Georg and J. Bect, Rational kernel-based interpolation for complex-valued frequency response functions (matlab code, stk-kriging/contrib-cork, v1.0.1). Zenodo, July 2024, https://doi.org/10.5281/zenodo.12641323.

[17] B. Gustavsen, Improving the pole relocating properties of vector fitting, IEEE Trans. Power Deliv., 21 (2006), pp. 1587–1592.

[18] B. Gustavsen and A. Semlyen, Rational approximation of frequency domain responses by vector fitting, IEEE Trans. Power Deliv., 14 (1999), pp. 1052–1061.

[19] N. Hallemans, R. Pintelon, B. Joukovsky, D. Peumans, and J. Lataire, FRF estimation using multiple kernel-based regularisation, Automatica, 136 (2022), p. 110056.

[20] K. Hoffman, Banach spaces of analytic functions, Prentice Hall, Englewood Cliffs, NJ, 1962.

[21] M. Hornikx, M. Kaltenbacher, and S. Marburg, A platform for benchmark cases in computational acoustics, Acta Acust. united Ac., 101 (2015), pp. 811–820.

[22] R. Jin, W. Chen, and A. Sudjianto, On sequential sampling for global metamodeling in engineering design, in International Design Engineering Technical Conferences and Computers and Information in Engineering Conference, vol. 36223, 2002, pp. 539–548.

[23] B. Kim, Y. Lee, and D.-H. Choi, Construction of the radial basis function based on a sequential sampling approach using cross-validation, J. Mech. Sci. Technol., 23 (2009), pp. 3357– 3365.

[24] S. G. Krantz, Function Theory of Several Complex Variables. Second Edition, AMS Chelsea Publishing, Providence, RI, 2001.

[25] J. Lataire and T. Chen, Transfer function and transient estimation by Gaussian process regression in the frequency domain, Automatica, 72 (2016), pp. 217–229.

[26] Z. Liu, D. Lesselier, B. Sudret, and J. Wiart, Surrogate modeling based on resampled polynomial chaos expansions, Reliab. Eng. Syst. Saf., 202 (2020), p. 107008.

[27] N. Meinshausen and P. Buhlmann ¨ , Stability selection, J. R. Stat. Soc., B: Stat. Methodol., 72 (2010), pp. 417–473.

[28] C. A. Micchelli and M. Pontil, On learning vector-valued functions, Neural Comput., 17 (2005), pp. 177–204.

[29] K. S. Miller, Complex Gaussian processes, SIAM Rev., 11 (1969), pp. 544–567.

[30] Y. Nakatsukasa, O. Sete, and L. N. Trefethen \` , The AAA algorithm for rational approximation, SIAM J. Sci. Comput., 40 (2018), pp. A1494–A1522.

[31] F. Nobile and D. Pradovera, Non-intrusive double-greedy parametric model reduction by interpolation of frequency-domain rational surrogates, arXiv:2008.10864, (2020).

[32] V. I. Paulsen and M. Raghupathi, An introduction to the theory of reproducing kernel Hilbert spaces, vol. 152, Cambridge University Press, 2016.

[33] S. Petit, J. Bect, P. Feliot, and E. Vazquez, Parameter selection in Gaussian process interpolation: an empirical study of selection criteria, SIAM/ASA Journal on Uncertainty Quantification, 11 (2023).

[34] B. Picinbono, Second-order complex random vectors and normal distributions, IEEE Trans. Signal Process, 44 (1996), pp. 2637–2640.

[35] B. Picinbono and P. Chevalier, Widely linear estimation with complex data, IEEE Trans. Signal Process., 43 (1995), pp. 2030–2033.

[36] G. Pillonetto and G. De Nicolao, A new kernel-based approach for linear system identification, Automatica, 46 (2010), pp. 81–93.

[37] D. Pradovera, Toward a certified greedy Loewner framework with minimal sampling, Advances in Computational Mathematics, 49 (2023).

[38] A. C. Rodriguez and S. Gugercin, The p-AAA algorithm for data driven modeling of parametric dynamical systems, SIAM Journal on Scientific Computing, 45 (2023).

[39] U. Romer, M. Bollh ¨ ofer, H. Sreekumar, C. Blech, and S. Langer ¨ , An adaptive sparse grid rational arnoldi method for uncertainty quantification of dynamical systems in the frequency domain, Int. J. Numer. Meth., (2021), pp. 5487–5511.

[40] F. Schneider, I. Papaioannou, and G. Muller ¨ , Sparse bayesian learning for complex-valued rational approximations, International Journal for Numerical Methods in Engineering, 124 (2023), pp. 1721–1747.

[41] F. Tisseur and K. Meerbergen, The quadratic eigenvalue problem, SIAM Rev., 43 (2001), pp. 235–286.

[42] F. Treviso, R. Trinchero, and F. G. Canavero, Multiple delay identification in long interconnects via LS-SVM regression, IEEE Access, 9 (2021), pp. 39028–39042.

[43] H. Ziegelwanger and P. Reiter, The PAC-MAN model: Benchmark case for linear acoustics in computational physics, J. Comput. Phys., 346 (2017), pp. 152–171.

## SUPPLEMENTARY MATERIAL

SM1. Introduction. This supplementary material is structured in the following way. We first present a non-intrusive implementation of the new method presented in the paper in Section SM2. Section SM3 reports additional numerical results and details on the examples used in the main text. In particular, some investigations related to the estimation of the kernel parameter α are given in Section SM3.1, a partial fraction representation for the circuit model is derived in Section SM3.2, Section SM3.3 discusses the choice and influence of the maximum number of poles in the mean model $K _ { \mathrm { m a x } }$ and results for a spiral antenna, which are comparable to the PAC-MAN model shown in the main paper, are contained in Section SM3.4. Finally, some theoretical results regarding circular complex/real RKHS are collected in Section SM4.1.

## SM2. Non-intrusive implementation.

SM2.1. Zero-mean case. The main idea is to construct an isomorphic realvalued GP $\tilde { g } ( \tilde { \mathbf { x } } ) \sim \mathrm { G P } ( 0 , \tilde { k } )$ on an augmented input space $\tilde { \mathbf { x } } \in \left( \mathbb { R } ^ { n } \times \{ 0 , 1 \} \right)$ , s.t.,

$$
\begin{array}{c} \begin{array} { r l } { \tilde { g } ( [ \mathbf { x }  } & { 0 } \end{array} ] ) = \mathrm { R e } [ g ( \mathbf { x } ) ] ,  \\ { \tilde { g } ( [ \mathbf { x }  } & { 1 \big ] ) = \mathrm { I m } [ g ( \mathbf { x } ) ] . } \end{array}\tag{SM2.1}
$$

The augmented training data $\left( { \tilde { \mathbf { x } } } , { \tilde { y } } \right) \ \in \ \left( \mathbb { R } ^ { n } \times \{ 0 , 1 \} \right) \times \mathbb { R }$ is for each observation $\left( \mathbf { x } ^ { ( i ) } , y ^ { ( i ) } \right) \in \mathbb { R } ^ { n } \times \mathbb { C }$ obtained as:

$$
\begin{array} { r } { \tilde { \mathbf { x } } ^ { ( i , 1 ) } = \left[ \mathbf { x } ^ { ( i ) } 0 \right] , \tilde { y } ^ { ( i , 1 ) } = \mathrm { R e } [ y ^ { ( i ) } ] , } \\ { \tilde { \mathbf { x } } ^ { ( i , 2 ) } = \left[ \mathbf { x } ^ { ( i ) } 1 \right] , \tilde { y } ^ { ( i , 2 ) } = \mathrm { I m } [ y ^ { ( i ) } ] . } \end{array}
$$

The new covariance function $\tilde { k }$ can be derived by enforcing (SM2.1),

$$
\tilde { k } ( \tilde { \mathbf { x } } , \tilde { \mathbf { x } } ^ { \prime } ) = \tilde { k } ( [ \mathbf { x } ~ j ] , [ \mathbf { x } ^ { \prime } ~ j ^ { \prime } ] ) = \left\{ \begin{array} { l l } { \frac { 1 } { 2 } \operatorname { R e } [ k ( \mathbf { x } , \mathbf { x } ^ { \prime } ) + c ( \mathbf { x } , \mathbf { x } ^ { \prime } ) ] } & { j = j ^ { \prime } = 0 } \\ { \frac { 1 } { 2 } \operatorname { R e } [ k ( \mathbf { x } , \mathbf { x } ^ { \prime } ) - c ( \mathbf { x } , \mathbf { x } ^ { \prime } ) ] } & { j = j ^ { \prime } = 1 } \\ { \frac { 1 } { 2 } \operatorname { I m } [ - k ( \mathbf { x } , \mathbf { x } ^ { \prime } ) + c ( \mathbf { x } , \mathbf { x } ^ { \prime } ) ] } & { j = 0 , j ^ { \prime } = 1 } \\ { \frac { 1 } { 2 } \operatorname { I m } [ k ( \mathbf { x } , \mathbf { x } ^ { \prime } ) + c ( \mathbf { x } , \mathbf { x } ^ { \prime } ) ] } & { j = 1 , j ^ { \prime } = 0 } \end{array} \right. ,
$$

Note that this approach requires to define the modified covariance function $\tilde { k } ,$ however, no (other) internal functions of existing GP implementations need to be able to cope with complex numbers, which is why we refer to the implementation as non-intrusive.

SM2.2. Linear model in the mean function. Consider now the superposition

$$
\underline { { g } } ( \mathbf { x } ) = g ( \mathbf { x } ) + \mathbf { h } ( \mathbf { x } ) ^ { \mathrm { T } } \mathbf { b }
$$

of a mean-free (real/)complex Gaussian Process $g ( \mathbf { x } ) \sim \mathrm { C G P } ( 0 , k , c )$ and a complex linear model, where $h ( \mathbf { x } ) : \mathbb { R } ^ { n }  \mathbb { C } ^ { m }$ denote explicit basis functions and $ { \mathbf { b } } \in \mathbb { C } ^ { m }$ the corresponding coefficients. Define the augmented process

$$
\underline { { \tilde { g } } } ( \tilde { \mathbf { x } } ) = \tilde { g } ( \tilde { \mathbf { x } } ) + \tilde { \mathbf { h } } ( \tilde { \mathbf { x } } ) ^ { \mathrm { T } } \tilde { \mathbf { b } } ,
$$

where $\widetilde { g } ( \widetilde { \mathbf { x } } ) \sim \mathrm { G P } ( 0 , \widetilde { k } ) , \widetilde { \mathbf { b } } \in \mathbb { R } ^ { 2 m } , \widetilde { \mathbf { h } } ( \widetilde { \mathbf { x } } ) : \mathbb { R } ^ { n } \times \{ 0 , 1 \}  \mathbb { R } ^ { 2 m }$ and we require, similarly as in the last subsection, that

$$
\begin{array} { r } { \underline { { \tilde { g } } } ( [ \mathbf { x _ { \delta \eta } } ( ) ] ) = \operatorname { R e } [ \underline { { g } } ( \mathbf { x } ) ] , } \\ { \underline { { \tilde { g } } } ( [ \mathbf { x _ { \delta \eta } } 1 ] ) = \operatorname { I m } [ g ( \mathbf { x } ) ] . } \end{array}
$$

Incorporating (SM2.1), we can conclude that

$$
\begin{array} { r } { \tilde { \mathbf { h } } ( [ \mathbf { x _ { \tau } } 0 ] ) ^ { \mathrm { T } } \tilde { \mathbf { b } } = \mathrm { R e } [ \mathbf { h } ( \mathbf { x } ) ^ { \mathrm { T } } \mathbf { b } ] = \mathrm { R e } [ \mathbf { h } ( \mathbf { x } ) ] ^ { \mathrm { T } } \mathrm { R e } [ \mathbf { b } ] - \mathrm { I m } [ \mathbf { h } ( \mathbf { x } ) ] ^ { \mathrm { T } } \mathrm { I m } [ \mathbf { b } ] } \\ { \tilde { \mathbf { h } } ( [ \mathbf { x _ { \tau } } 1 ] ) ^ { \mathrm { T } } \tilde { \mathbf { b } } = \mathrm { I m } [ \mathbf { h } ( \mathbf { x } ) ^ { \mathrm { T } } \mathbf { b } ] = \mathrm { I m } [ \mathbf { h } ( \mathbf { x } ) ] ^ { \mathrm { T } } \mathrm { R e } [ \mathbf { b } ] + \mathrm { R e } [ \mathbf { h } ( \mathbf { x } ) ] ^ { \mathrm { T } } \mathrm { I m } [ \mathbf { b } ] . } \end{array}
$$

needs to be fulfilled. This can be achieved by setting

$$
\tilde { \mathbf { h } } ( \tilde { \mathbf { x } } ) = \tilde { \mathbf { h } } ( [ \mathbf { x } ~ j ] ) = \left[ \left\{ \begin{array} { l l } { + \mathrm { R e } [ \mathbf { h } ( \mathbf { x } ) ] } & { j = 0 } \\ { + \mathrm { I m } [ \mathbf { h } ( \mathbf { x } ) ] } & { j = 1 } \end{array} \right. \qquad \left\{ - \mathrm { I m } [ \mathbf { h } ( \mathbf { x } ) ] \quad j = 0 \right. \right] ^ { \mathrm { T } } ,
$$

which leads to the coefficients vector

$$
\tilde { \mathbf { b } } = \left[ \mathrm { R e } [ \mathbf { b } ] \right] .
$$

SM3. Complements to the numerical results.

SM3.1. Estimation of alpha for low order rational functions. We conduct an additional study to investigate whether the selected values of α provide insights into the properties of the approximated function. We employ the Szeg¨o kernel-based approximation using log-likelihood maximization as described in the main part of the paper. We consider low order rational functions, as introduced in Section 2 of the paper, but vary the real part of the poles. The associated functions (SM3.1)

$$
\overset { \overset { \prime } { \operatorname { \Pi } } } { F _ { \mathrm { r a t } , \beta } } ( \mathrm { i } \omega ; \beta ) = \frac { 1 } { \mathrm { i } \omega - ( - \beta ) } + \frac { 0 . 5 } { \mathrm { i } \omega - ( - \beta - 0 . 5 \mathrm { i } ) } + \frac { 0 . 5 } { \mathrm { i } \omega - ( - \beta + 0 . 5 \mathrm { i } ) } , \ : \omega \in [ 0 , 1 ] ,
$$

where $F _ { \mathrm { r a t } , \beta } ( \mathrm { i } \omega ; \beta ) \in H _ { \mathrm { s y m } } ^ { 2 } ( \Gamma _ { \beta + \epsilon } )$ , are plotted in Fig. SM1, along with the respective selected values of $\alpha ,$ , where we have always employed $n = 2 0$ training points. It can be seen that the selected values of α are quite close to the real part of the poles of the function for the case with and without the Hermitian symmetry condition. Unfortunately, this relation is not easy to reveal or even investigate for more complicated examples.

SM3.2. Partial fraction representation of RLC circuit. The residues $c _ { i } , c _ { i } ^ { * }$ and poles $a _ { i } , a _ { i } ^ { * }$ of the partial fraction representation of the electric circuit admittance

$$
Y ( s ) = \sum _ { i = 1 } ^ { N } { \frac { c _ { i } } { s - a _ { i } } } + { \frac { c _ { i } ^ { * } } { s - a _ { i } ^ { * } } } ,\tag{SM3.2}
$$

are given as

(SM3.3)

$$
a _ { i } = \frac { - R _ { i } } { 2 L _ { i } } + \mathrm { i } \sqrt { \frac { 1 } { L _ { i } C _ { i } } - \left( \frac { R _ { i } } { 2 L _ { i } } \right) ^ { 2 } } ,\tag{SM3.4}
$$

$$
c _ { i } = \frac { a _ { i } } { L ( a _ { i } - a _ { i } ^ { * } ) } = \frac { \sqrt { \frac { 1 } { L _ { i } C _ { i } } - \left( \frac { R _ { i } } { 2 L _ { i } } \right) ^ { 2 } } + \frac { R _ { i } } { 2 L _ { i } } \mathrm { i } } { 2 L _ { i } \sqrt { \frac { 1 } { L _ { i } C _ { i } } - \left( \frac { R _ { i } } { 2 L _ { i } } \right) ^ { 2 } } } ,
$$

![](images/dbd0701ccb1c64fba7b5249a09b153b5232c87aabdb16adff7834e634a92c212.jpg)

![](images/77a9e75ec69f938c4d512dd3b0ef2f024555a8991cb7af8f93e8c99da97e1259.jpg)  
Fig. SM1: Top: Illustration of low order complex rational functions with varying real part of the poles. Bottom: Selected values of α based on $n = 2 0$ training points, either using the pseudo-kernel enforcing Hermitian symmetry or $c = 0$

where we assumed an underdamped system, i.e.

$$
\frac { R _ { i } } { 2 } \sqrt { \frac { C _ { i } } { L _ { i } } } < 1 ,\tag{SM3.5}
$$

which implies that the argument of the square roots is positive.

SM3.3. The choice of $K _ { \mathrm { m a x } }$ . For the experiments contained in the paper we limit the maximum number of poles pairs to $K _ { \operatorname* { m a x } } = \operatorname* { m i n } \{ 5 , \lfloor n / 4 \rfloor \}$ , where the limit of 5 is considered as an arbitrary small number, based on the assumption that the approximated functions have a small number of dominant poles. Note that increasing $K _ { \mathrm { m a x } }$ would increase the computational cost of the model selection. In Fig. SM2, we demonstrate that the particular choice of this value is indeed not very important for the particular random circuit realization with admittance $Y _ { 2 }$ and $n = 5 0$ training points, by computing repeated approximations based on different values of $K _ { \mathrm { m a x } } .$ It can be observed that for $K _ { \operatorname* { m a x } } > 2$ the different selected approximations have a similar error magnitude. The black line additionally indicates the selected number of pole pairs. Note that, even when the same number of pole pairs is chosen for different $K _ { \mathrm { m a x } }$ , the respective approximations are not necessarily exactly the same, as different initial values are employed for the gradient-based optimization as explained in Section 3.2 of the paper.

SM3.4. Additional numerical example. The model is a spiral antenna, depicted in Figure SM3, where we consider the reflection coefficient $S _ { 1 1 }$ on a frequency range of [4 GHz, 6 GHz] as quantity of interest. The data sets are obtained using the boundary element method in CST Microwave Studio [10]. The results are qualitatively the same as for the PAC-MAN model, see Fig. SM3 (bottom).

![](images/319a5bd0002e837c090ae3a062f49abf49cbd2fed3c1369e13f5279cfe56522a.jpg)  
Fig. SM2: Approximation accuracy for the random circuit realization shown in Fig. 7 of the paper with $n = 5 0$ training points and varying maximum number of pole pairs $K _ { \mathrm { m a x } }$ . Additionally, the respective number of pole pairs as chosen by the model selection is indicated by black triangles.

![](images/70b06c56b6ce82632decd376f1772d86e4f7f3fdf86934dfb635d92230fba5ac.jpg)

![](images/729cc8df80a0fb8214742ed29f5d24fc3b9c15e2ca2a8e40ae682c88d0cc2a73.jpg)

![](images/e0bdf3c1cb5b803f817d96995e1f7e6bc80388fad72cd34fb98f3dbf7ce443a4.jpg)  
Fig. SM3: Top left: Spiral antenna model, taken from CST Microwave Studio [10]. Top right: Complex frequency response function $S _ { 1 1 }$ . Bottom: Convergence study w.r.t. the number of training points.

SM4. Complements for the theoretical section.

SM4.1. Circular complex/real RKHSs.

Definition SM4.1. We say that a complex/real RKHS is circular if it has a vanishing pseudo-kernel.

The terms “proper” or “strictly complex” are also sometimes used instead of “circular”, in the statistics and signal processing literature, for the case where the pseudo-covariance of a complex Gaussian random vector or function vanishes (see, e.g., [34, 5]).

Theorem SM4.2. Let $H _ { \mathbb { C } }$ denote a complex RKHS with kernel $k _ { 0 }$ , and let H denote the complex/real RKHS obtained by considering $H _ { \mathbb { C } }$ as a real vector space, endowed with the inner product: $\langle f , g \rangle \mapsto \Re \left( \langle f , g \rangle _ { \mathbb { C } } \right)$ Then H is the circular complex/real RKHS with complex kernel $k = 2 k _ { 0 }$

Since a complex/real RKHS is uniquely characterized by its $( k , c )$ pair, the converse holds as well: given a circular complex/real RKHS H with complex kernel $k ,$ there is a unique complex RKHS $H _ { \mathbb { C } }$ (namely, the complex RKHS with kernel $\begin{array} { r } { k _ { 0 } = \frac { 1 } { 2 } k ) } \end{array}$ such that H is obtained from $H _ { \mathbb { C } }$ as in Theorem SM4.2.

Proof. The main idea is already included in the proof of Theorem 2.14 of the article, but we give here a slightly more detailed version. Let φR and $\varphi _ { \mathrm { I } }$ denote the real and imaginary evaluation kernels of H. Then, for all $f \in H$ and $s \in \mathbb { S }$

$$
\langle f , k _ { 0 } ( \cdot , s ) \rangle = \Re ( \langle f , k _ { 0 } ( \cdot , s ) \rangle ) = \Re ( f ( s ) )
$$

and

$$
\begin{array} { r l } & { \langle f , \mathrm { i } k _ { 0 } ( \cdot , s ) \rangle = \Re \left( \langle f , \mathrm { i } k _ { 0 } ( \cdot , s ) \rangle \right) = \Re \left( - \mathrm { i } \langle f , k _ { 0 } ( \cdot , s ) \rangle \right) } \\ & { = \Re \left( - i f ( s ) \right) = \Im \left( f ( s ) \right) , } \end{array}
$$

which proves that $\varphi _ { \mathrm { R } } = k _ { 0 }$ and $\varphi _ { \mathrm { I } } = \mathrm { i } k _ { 0 }$ . The complex kernel and pseudo-kernel of H are thus given by

$$
\begin{array} { r l } { k = \varphi _ { \mathrm { R } } - \mathrm { i } \varphi _ { \mathrm { I } } = 2 k _ { 0 } , } & { } \\ { c = \varphi _ { \mathrm { R } } + \mathrm { i } \varphi _ { \mathrm { I } } = 0 . } \end{array}
$$

SM4.2. A relation between the Szeg¨o and rational quadratic kernels. Consider the Szeg¨o kernel on $H ^ { 2 } ( \Gamma _ { \alpha } )$ :

$$
\begin{array} { l } { { k _ { \alpha } \left( s , s _ { 0 } \right) = \displaystyle \frac { 1 } { 2 \pi \left( 2 \alpha + s + s _ { 0 } ^ { * } \right) } } } \\ { { = \displaystyle \frac { 1 } { 2 \pi } \displaystyle \frac { \left( 2 \alpha + x + x _ { 0 } \right) } { \left( 2 \alpha + x + x _ { 0 } \right) ^ { 2 } + \left( y - y _ { 0 } \right) ^ { 2 } } , } } \end{array}
$$

where $s = x + \mathrm { i } y , s _ { 0 } = x _ { 0 } + \mathrm { i } y _ { 0 } \in \Gamma _ { \alpha }$ . In the circular case, the corresponding kernels for the real and imaginary parts are given by:

$$
k _ { \mathrm { R } } ( s , s _ { 0 } ) = k _ { \mathrm { I } } ( s , s _ { 0 } ) = \frac { 1 } { 4 \pi } \frac { 2 \alpha + x + x _ { 0 } } { \left( 2 \alpha + x + x _ { 0 } \right) ^ { 2 } + \left( y - y _ { 0 } \right) ^ { 2 } } ,
$$

For a fixed value of $x = x _ { 0 } > - \alpha .$ , this is of the form

$$
( y , y _ { 0 } ) \ \mapsto \ { \frac { 1 } { 4 \pi } } { \frac { A } { A ^ { 2 } + { ( y - y _ { 0 } ) } ^ { 2 } } } , \qquad { \mathrm { w i t h ~ } } A = 2 \alpha + x + x _ { 0 } > 0 ,
$$

which is a special case of the so-called rational quadratic kernel (see, e.g., [SM46, $\mathrm { S M 4 7 } ] )$ ), also called generalized inverse multiquadric kernel $( \mathrm { s e e } , \mathrm { e . g . } , \mathrm { [ S M 4 5 , S M 4 4 ] } )$ .

## ADDITIONAL REFERENCES

[SM44] M. Bozzini, M. Rossini, and R. Schaback, Generalized Whittle–Mat´ern and polyharmonic kernels, Advances in Computational Mathematics, 39 (2013), pp. 129–141.

[SM45] X.-G. Hu, T.-S. Ho, and H. Rabitz, The collocation method based on a generalized inverse multiquadric basis for bound-state problems, Computer physics communications, 113 (1998), pp. 168–179.

[SM46] C. E. Rasmussen and C. K. I. Williams, Gaussian Processes for Machine Learning, MIT Press, 2006.

[SM47] P. Sollich and C. Williams, Using the equivalent kernel to understand Gaussian process regression, Advances in Neural Information Processing Systems, 17 (2004).