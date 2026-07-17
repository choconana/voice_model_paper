# LEARNING OPTIMAL SPATIALLY-DEPENDENT REGULARIZATIONPARAMETERS IN TOTAL VARIATION IMAGE DENOISING∗

C. CHUNG†, J.C. DE LOS REYES† AND C.B. SCHÖNLIEB‡

Abstract. We consider a bilevel optimization approach in function space for the choice of spatially dependent regularization parameters in TV image denoising models. First- and second-order optimality conditions for the bilevel problem are studied when the spatiallydependent parameter belongs to the Sobolev space $H ^ { 1 } ( \Omega )$ . A combined Schwarz domain decomposition-semismooth Newton method is proposed for the solution of the full optimality system and local superlinear convergence of the semismooth Newton method is verified. Exhaustive numerical computations are finally carried out to show the suitability of the approach.

## 1. Introduction

The idea of Total Variation (TV) regularization for removing the noise in a given noisy image f consists in reconstructing a denoised version u of it by minimizing the generic functional

$$
\mathcal { F } ( u ) = | D u | ( \Omega ) + \int _ { \Omega } \lambda \phi ( u , f ) d x\tag{1.1}
$$

where

$$
| D u | ( \Omega ) = \operatorname* { s u p } _ { v \in C _ { 0 } ^ { \infty } ( \Omega , \mathbb { R } ^ { 2 } ) , \| v \| \leq 1 } \int _ { \Omega } u \nabla \cdot v d x
$$

is the total variation (TV) of u in Ω, λ is a positive parameter function and φ is a suitable fidelity function, dependent on the type of noise included in f. The parameter λ can be either a positive constant or a spatially dependent function $\lambda : \Omega \to \mathbb { R } ^ { + } . \mathrm { ~ I f ~ } \lambda \in \mathbb { R } ^ { + }$ , the parameter serves as a homogeneous weight between the fidelity measure and the TV-regularizing term. On the other hand, if λ is considered as spatially dependent, i.e., $\lambda : \Omega \to \mathbb { R } ^ { + }$ , it can also reflect information on possibly heterogenous noise in the image, as well as making a difference between regularization of small and large scale features in the image. Hence, λ has a key role in spatially balancing the amount of regularization. Spatially dependent parameters have been considered in the recent papers [1, 10, 12, 21, 22].

The choice of an appropriate regularization parameter λ is a difficult task and has been the subject of many research efforts (see, e.g., [10–13,15,27,28,30]). In [9], a bilevel optimization approach in function space was proposed for learning the weights in (1.1). In the flavour of supervised machine learning, the approach presupposes the existence of a training set of clean and noisy images. Existence of Lagrange multipliers was proved and an optimality system characterizing the solution was obtained. The analytical results hold both for $\lambda \in \mathbb { R } ^ { + }$ and $\lambda : \Omega \to \mathbb { R } ^ { + }$ , while a solution algorithm was only designed for solving the bilevel optimization problem with $\lambda \in \mathbb { R } ^ { + }$ . A related approach for finite-dimensional variational problems was proposed in [20].

![](images/079449100c5dfab14fcf54835fc044dcf60cc50e92af622da57e2f467c4393ed.jpg)

![](images/0456d6a3fe7b28eb0b37e3b947422e3a30dab125d405fd4316d7fa85a9b25389.jpg)  
Figure 1.1. TV denoised images that have been computed as minimizers of (1.1) with different choices for $\lambda \in \mathbb { R } ^ { + }$ . While choosing λ too small is over-regularizing the image, choosing it too large is under-regularizing, the question is what the best choice of λ is and how to compute it.

![](images/c25abc3dfb93e8b8e82fecdd5230a8cbb0b715116af7b325a77ef18a87136bdb.jpg)

![](images/640477dd0855c6be3560c4f0c13f7a5f3c34a1dd7fcc961c41999dfc88f6fa65.jpg)  
Figure 1.2. TV denoised images, computed as minimizers of (1.1), with a λ that has been optimised with the bilevel approach in [9]. On the left the optimally computed $\lambda \in \mathbb { R } ^ { + }$ is constant, on the right the λ is spatially dependent, computed with the approach proposed and analysed in this paper.

In Figure 1.1 the influence of the choice of a constant λ in (1.1) is shown, over-regularising the reconstructed image if chosen too small and under-regularising if chosen too large. Moreover, in Figure 1.2 the reconstructed images with constant and spatially-dependent λ are shown, where λ has been optimized with the bilevel approach for (1.1) proposed in [9].

In this article we consider the bilevel optimization approach for (1.1) from [9], with a spatially dependent parameter $\lambda \in H ^ { 1 } ( \Omega )$ and $\phi ( \cdot ) = ( \cdot ) ^ { 2 }$ as presented in Section 2, and investigate first- and second-order optimality conditions for the bilevel problem. In addition to the nonsmooth lower level denoising problems, a positivity constraint on the functional parameter $( \lambda \geq 0 \mathrm { a . e }$ . in Ω) has to be imposed to guarantee well-posedness. These elements lead to a nonlinear and nonsmooth first-order optimality system with complementarity relations.

For proving second order sufficient optimality conditions, we improve previous Gâteaux differentiability results of the solution mapping [9] and show that it is actually twice Fréchet differentiable under suitable assumptions. We then define a cone of critical directions and prove the result by utilizing a contradiction argument.

Since the resulting optimality system involves several coupled PDEs (twice the size of the training set), the efficient numerical solution of the problem becomes challenging. We consider a combined Schwarz domain decomposition-semismooth Newton approach, where the domain Ω is subdivided into overlapping subdomains $\Omega _ { i }$ with optimized transmission conditions (see, e.g., [14,25,26]). We apply Schwarz domain decomposition methods directly to the nonlinear optimality system rather than to a linearization of it, and solve, in each subdomain, a reduced nonlinear and nonsmooth optimality system. We propose a semismooth Newton algorithm for the solution of each subdomain system and analyze the local superlinear convergence of the method.

The outline of the paper is as follows. In Section 2 the bilevel optimization problem is stated and analyzed. The analysis involves differentiability properties of the solution operator and the derivation of first and second order optimality conditions. The numerical treatment of the problem is considered in Section 3. The discretization of the problem is described and the domain decomposition and semismooth Newton algorithms are presented. Also the convergence analysis of the semismooth Newton method is carried out. Finally, in Section 4 an exhaustive numerical experimentation is presented. We compare our approach with other spatially-dependent approaches and apply it to problems with large training sets.

## 2. The bilevel optimization problem in function space

Bilevel optimization encompasses a general class of constrained optimization problems in which the constraint constitutes an optimization problem itself, which is called the lower level problem. The idea of employing bilevel optimization for learning variational image processing approaches arises as minimizing a quality measure for the solution of the variational approach with respect to free parameters in the model. That is, we consider the problem

$$
\begin{array} { r l } & { \underset { \lambda } { \operatorname* { m i n } } \ C ( u ( \lambda ) ) } \\ & { \mathrm { s . t . } \ u ( \lambda ) \in \mathrm { a r g m i n } _ { u } \mathcal { I } ( u , \lambda ) , } \end{array}
$$

where λ encodes the free parameters and $C$ is a quality measure for a minimizer of the functional $\mathcal { I }$ . If J is the TV denoising functional (1.1) such a free parameter is the regularization parameter λ. The most standard quality measure used in the bilevel context is the mean of $L ^ { 2 }$ squared distances of solutions of the variational model to desirable examples that are given in form of a training set. For learning variational image denoising models such a training set consists of noisy images and the corresponding clean/true images. In other contexts the training set will be different, e.g. for image segmentation the training set might consist of the to be segmented image and the true segmentation. Once the parameters in the variational model are learned on the basis of the training set, then the learned model is used for new image data. See [2] for a recent review on bilevel learning in image processing.

In the context of learning image processing approaches, the constraint problem is typically non-smooth — as with TV regularization as in (1.1) — making its robust numerical solution a challenging topic. In particular, the derivation of sharp, analytic optimality conditions usually requires twice-continuous differentiability of the functional in the lower level problem and invertibility of its Hessian. Roughly, this is because the solution of the lower level problem does in general not have an explicit expression and we therefore have to apply the implicit function theorem for being able to insert it in the optimality condition for the upper level problem. A successful strategy for dealing with non-smooth lower level problems, therefore, are targeted, active-inactive set smoothing approaches, such as smoothing the TV with Huber regularization [3, 9, 20]. Another recent proposal for the computational realization of bilevel problems with non-smooth constraints can be found in [24], where the lower level problem is approximated by an iteration of sufficiently smooth update rules. The latter has been derived considering the discrete bilevel problem. In contrast, deriving the optimality conditions for the smoothed-problem in function space as in [3, 9], following the principle of optimize-then-discretize rather than discretize-then-optimize, has the advantage that these conditions can be used to construct resolution independent iterative schemes [17]. This is the approach that we too pursue in this paper.

We consider the bilevel problem for learning the parameter λ for a smoothed version of the TV denoising model in (1.1). Given a training set $( u _ { i } ^ { \dag } , f _ { i } ) , \ i = 1 , \ldots , N ,$ of true and noisy images, respectively, the bilevel optimization problem under consideration reads as follows: Find a minimizer $( u _ { 1 } ^ { * } , \ldots , u _ { N } ^ { * } , \lambda ^ { * } ) \in [ H _ { 0 } ^ { 1 } ( \Omega ) ] ^ { N } \times H ^ { 1 } ( \Omega )$ of the problem

$$
\operatorname* { m i n } _ { \substack { ( u _ { 1 } , \ldots , u _ { N } , \lambda ) \in [ H _ { 0 } ^ { 1 } ( \Omega ) ] ^ { N } \times H ^ { 1 } ( \Omega ) } } J ( u _ { 1 } , \ldots , u _ { N } , \lambda ) : = \sum _ { i = 1 } ^ { N } \| u _ { i } - u _ { i } ^ { \dag } \| _ { L ^ { 2 } } ^ { 2 } + \beta \| \lambda \| _ { H ^ { 1 } ( \Omega ) } ^ { 2 }\tag{2.1a}
$$

subject to:

$$
\begin{array} { l } { { \displaystyle \langle e _ { i } ( u _ { i } , \lambda ) , v \rangle _ { H ^ { - 1 } , H _ { 0 } ^ { 1 } } = \mu \big ( D u _ { i } , D v \big ) _ { L ^ { 2 } } + \big ( h _ { \gamma } ( D u _ { i } ) , D v \big ) _ { L ^ { 2 } } } } \\ { { \displaystyle \qquad + \int \lambda \phi ^ { \prime } ( u _ { i } , f _ { i } ) v d x = 0 \quad \mathrm { ~ f o r ~ a l l ~ } v \in H _ { 0 } ^ { 1 } ( \Omega ) , ~ i = 1 , \ldots , N , } } \\ { { \displaystyle \qquad \bigtriangleup } } \end{array}\tag{2.1b}
$$

(2.1c) $\lambda \geq 0 \mathrm { ~ a . e ~ }$ . in Ω,

where N is the size of the training set of images, $0 < \mu \ll 1 , e _ { i } : H _ { 0 } ^ { 1 } ( \Omega ) \times H ^ { 1 } ( \Omega )  H ^ { - 1 } ( \Omega )$ for $i = 1 , \ldots , N _ { ; }$ , and

$$
\phi ( u _ { i } , f _ { i } ) = ( u _ { i } - f _ { i } ) ^ { 2 } , \ i = 1 , \ldots , N .
$$

Equations (2.1b) correspond to the necessary and sufficient optimality conditions of a regularized version of the total variation denoising models. In this manner, we replace the lower level minimization problems by an equivalent system of partial differential equations.

The $C ^ { 2 } .$ -regularizing function $h _ { \gamma } : \mathbb { R } ^ { n }  \mathbb { R } ^ { n }$ is given by:

$$
h _ { \gamma } ( z ) = \left\{ \begin{array} { l l } { \frac { z } { | z | } } & { \quad \mathrm { i f } \quad \gamma | z | \geq b , } \\ { \displaystyle \frac { z } { | z | } \Bigg \{ \frac { 2 \gamma - 1 } { 4 \gamma } + \frac { \gamma | z | } { 2 } - \frac { \gamma } { 2 } \big ( \gamma | z | - a \big ) \big ( \gamma | z | - b \big ) \qquad } & \\ { \quad \qquad + \frac { \gamma ^ { 3 } } { 2 } \big ( \gamma | z | - a \big ) ^ { 2 } \big ( \gamma | z | - b \big ) ^ { 2 } \Bigg \} } & { \quad \mathrm { e l s e } , } \end{array} \right.\tag{2.2}
$$

where $\begin{array} { r } { a : = 1 - \frac { 1 } { 2 \gamma } , b : = 1 + \frac { 1 } { 2 \gamma } , | \cdot | } \end{array}$ stands for the euclidean norm and the division has to be understood componentwise. This function locally regularizes the subgradient of the TV-norm around 0. Note that the smoothing applied to the TV denoising problem firstly smoothes the TV with (2.2), and secondly adds a small elliptic regularization term (weighted by $\mu )$ to the functional which results in the weak optimality condition in (2.1b). We have outlined the reason for the Huber regularization above. The reason for the addition of the elliptic term $\mu \| D u \| _ { 2 } ^ { 2 }$ to (1.1) is, that it numerically renders the inversion of the Hessian of the lower level functional more robust and that it places the problem in Hilbert space and therefore opens up a large toolbox for the analysis of the smoothed problem and its approximation properties, see also [8].

The next result involves some properties of $h _ { \gamma }$ , which will be used throughout the paper.

Lemma 2.1. The first and second derivative of the function $h _ { \gamma } : \mathbb { R } ^ { n }  \mathbb { R } ^ { n }$ are Lipschitz continuous functions, with Lipschitz constants depending only on γ.

Proof. The proof is included in the appendix (Section 5).

In order to simplify the presentation, we focus hereafter on the case $N = 1$ . The results are, however, easily extendable to larger training sets, as will be shown in Section 4.

2.1. Differentiability of the solution operator. From [9] we know that for each fixed $\gamma > 0$ , there exists an optimal solution for problem (2.1). Denoting by $G : H ^ { 1 } ( \Omega ) \to H _ { 0 } ^ { 1 } ( \Omega )$ the solution operator $G ( \lambda ) = u _ { \colon }$ where u is solution of equation (2.1b) corresponding to $\lambda \in H ^ { 1 } ( \Omega )$ , it has been shown in [9] that the operator is Gâteaux differentiable. In the next theorem we improve that result and prove that the solution operator is actually Fréchet differentiable.

Theorem 2.1. Let $f \in L ^ { p } ( \Omega )$ , for some $p > 2$ , and $\lambda \in V _ { a d } : = \{ v \in H ^ { 1 } ( \Omega ) : v \geq $ $\left. 0 \ a . e . \ i n \ \Omega \right\}$ . Let further $B ( \lambda )$ be a neighbourhood of λ. Then, the solution operator

$$
\begin{array} { c } { { G : B ( \lambda )  H _ { 0 } ^ { 1 } ( \Omega ) } } \\ { { { \tilde { \lambda } } \mapsto u ( { \tilde { \lambda } } ) , } } \end{array}
$$

where $u ( \tilde { \lambda } )$ is the solution to (2.1b) associated to $\tilde { \lambda } ,$ is Fréchet differentiable on $B ( \lambda )$ and its derivative at $\lambda \in V _ { a d }$ , in direction $\xi \in H ^ { 1 } ( \Omega )$ , is given by $z _ { \lambda } ^ { \xi } = G ^ { \prime } ( \lambda ) \xi \in H _ { 0 } ^ { 1 } ( \Omega )$ , which corresponds to the unique solution of the linearized equation:

$$
\mu ( D z _ { \lambda } ^ { \xi } , D v ) _ { L ^ { 2 } } + \left( h _ { \gamma } ^ { \prime } ( D u ) D z _ { \lambda } ^ { \xi } , D v \right) _ { L ^ { 2 } } + 2 \int _ { \Omega } \lambda z _ { \lambda } ^ { \xi } v d x + 2 \int _ { \Omega } \xi ( u - f ) v d x = 0 , \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) .\tag{2.3}
$$

Proof. Along this proof we denote by C a generic positive constant which may depend on $\gamma$ and λ. Let us also denote by u and $u _ { \xi }$ the corresponding solutions to (2.1b) with λ and $\lambda + \xi$ , respectively. By monotonicity techniques (see [4, Thm. 2.7]), we obtain the existence of a unique solution $u _ { \xi } .$ , for $\| \xi \| _ { H ^ { 1 } ( \Omega ) }$ sufficiently small, and a unique solution $z _ { \lambda } ^ { \xi } \in H _ { 0 } ^ { 1 } ( \Omega )$ to (2.3). Moreover, we get the estimates

$$
\| u _ { \xi } - u \| _ { H _ { 0 } ^ { 1 } } = O ( \| \xi \| _ { H ^ { 1 } } ) , \quad \| z _ { \lambda } ^ { \xi } \| _ { H _ { 0 } ^ { 1 } } = O ( \| \xi \| _ { H ^ { 1 } } ) .\tag{2.4}
$$

By taking the difference between (2.1b), with λ and $\lambda + \xi ,$ and (2.3) we get that

$$
\begin{array} { r l r } {  { \mu \big ( D ( u _ { \xi } - u - z _ { \lambda } ^ { \xi } ) , D v \big ) _ { L ^ { 2 } } + \big ( h _ { \gamma } ( D u _ { \xi } ) - h _ { \gamma } ( D u ) - h _ { \gamma } ^ { \prime } ( D u ) D z _ { \lambda } ^ { \xi } , D v \big ) _ { L ^ { 2 } } } } \\ & { } & { + \ 2 \int _ { \Omega } \lambda ( u _ { \xi } - u - z _ { \lambda } ^ { \xi } ) v d x + 2 \int _ { \Omega } \xi ( u _ { \xi } - u ) v d x = 0 , \quad \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) . } \end{array}
$$

Introducing $\eta : = u _ { \xi } - u - z _ { \lambda } ^ { \xi } ,$ , we can write the last equation as follows

$$
\begin{array} { r l r } {  { \mu \big ( D \eta , D v \big ) _ { L ^ { 2 } } + \big ( h _ { \gamma } ^ { \prime } ( D u ) D \eta , D v \big ) _ { L ^ { 2 } } + 2 \int _ { \Omega } \lambda \eta v d x = - 2 \int _ { \Omega } \xi ( u _ { \xi } - u ) v d x } } \\ & { } & \\ & { } & { \qquad - ( h _ { \gamma } ( D u _ { \xi } ) - h _ { \gamma } ( D u ) - h _ { \gamma } ^ { \prime } ( D u ) D ( u _ { \xi } - u ) , D v ) _ { L ^ { 2 } } , \quad \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) . } \end{array}
$$

Taking $v = \eta$ and using the monotonicity of $h _ { \gamma } ^ { \prime } ( D u )$ and $\lambda \geq 0 ~ \mathrm { a . e }$ . in $\Omega$ , we get that

$$
\begin{array} { r } { \| \eta \| _ { H _ { 0 } ^ { 1 } } ^ { 2 } \le \left| \big ( h _ { \gamma } ( D u _ { \xi } ) - h _ { \gamma } ( D u ) - h _ { \gamma } ^ { \prime } ( D u ) D ( u _ { \xi } - u ) , D \eta \big ) _ { L ^ { 2 } } \right| + C \| \xi \| _ { H ^ { 1 } } \| u _ { \xi } - u \| _ { H _ { 0 } ^ { 1 } } \| \eta \| _ { H _ { 0 } ^ { 1 } } . } \end{array}
$$

Due to the differentiability of $h _ { \gamma } .$ , we obtain

$$
\left\| \eta \right\| _ { H _ { 0 } ^ { 1 } } \leq C \left( \left\| u _ { \xi } - u \right\| _ { W ^ { 1 , p } } ^ { 2 } + \left\| \xi \right\| _ { H ^ { 1 } } \| u _ { \xi } - u \| _ { H _ { 0 } ^ { 1 } } \right) ,\tag{2.5}
$$

for all $p > 2$ and some constant $C > 0$ . Thanks to [16, Thm. 1], there is some $\hat { p } > 2$ such that

$$
\| u _ { \xi } - u \| _ { W ^ { 1 , \hat { p } } } = O ( \| \xi \| _ { H ^ { 1 } } ) .\tag{2.6}
$$

From the latter and estimates (2.4), it then follows that $\| \eta \| _ { H _ { 0 } ^ { 1 } } = O ( \| \xi \| _ { H ^ { 1 } } ^ { 2 } )$ . The last relation ensures the Fréchet differentiability of G and $z _ { \lambda } ^ { \xi } = G ^ { \prime } ( \lambda ) \bar { \xi }$ 

A second-order differentiability result for the solution mapping can also be obtained under certain regularity assumptions on the data. The second derivative is used in the proof of second order sufficient optimality conditions and, in its discretized version, for the convergence analysis of the proposed Newton type algorithms.

Theorem 2.2. If $f \in L ^ { \infty } ( \Omega )$ and $u ( \lambda ) \in C ^ { 1 , \beta } ( \Omega )$ , for some $\beta \in ( 0 , 1 )$ , and there exists $\hat { p } > 4$ such that

$$
\| u _ { \zeta } - u \| _ { W ^ { 1 , \hat { p } } } \leq C \| \zeta \| _ { H ^ { 1 } } , \ f o r \ a n y \ \zeta \in H ^ { 1 } ( \Omega ) ,\tag{2.7}
$$

then G is twice Fréchet differentiable and its second derivative, in directions $( \xi , \zeta )$ , is given by $w _ { \lambda } ^ { ( \xi , \zeta ) } \in H _ { 0 } ^ { 1 } ( \Omega )$ , solution of

$$
\begin{array} { r l } & { \mu \big ( D w _ { \lambda } ^ { ( \xi , \zeta ) } , D v \big ) + \big ( h _ { \gamma } ^ { \prime } ( D u ( \lambda ) ) D w _ { \lambda } ^ { ( \xi , \zeta ) } , D v \big ) + 2 \displaystyle \int _ { \Omega } \lambda w _ { \lambda } ^ { ( \xi , \zeta ) } v d x } \\ & { \quad + \big ( h _ { \gamma } ^ { \prime \prime } ( D u ( \lambda ) ) [ D z _ { \lambda } ^ { \xi } , D z _ { \lambda } ^ { \zeta } ] , D v \big ) + 2 \displaystyle \int _ { \Omega } \zeta z _ { \lambda } ^ { \xi } v d x + 2 \displaystyle \int _ { \Omega } \xi z _ { \lambda } ^ { \zeta } v d x = 0 , \quad \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) . } \end{array}\tag{2.8}
$$

Remark 2.1. The Hölder continuity assumption on the gradient $o f u ( \lambda )$ and estimate (2.7) may be proved under some hypothesis on the domain and the data (see [5, Thm. 2.2] and $I 1 6 ,$ Thm. $\displaystyle { 1 } / { \vphantom { 1 } } ,$ repectively).

Proof of Theorem 2.2. If $f \in L ^ { \infty } ( \Omega )$ and $u ( \lambda ) \in C ^ { 1 , \beta } ( \Omega )$ , we obtain from elliptic regularity theory $( \mathrm { s e e } , \mathrm { e . g . } , [ 2 9 ] )$ that

$$
\| z _ { \lambda } ^ { \xi } \| _ { W ^ { 1 , s } } \leq C \| \xi \| _ { H ^ { 1 } } , { \mathrm { ~ f o r ~ a n y ~ } } s > 2 ,\tag{2.9}
$$

and

$$
\begin{array} { r l } & { \| \eta \| _ { W ^ { 1 , r } } \leq C \left( \| \eta \| _ { H _ { 0 } ^ { 1 } } + \| \xi ( u _ { \xi } - u ) \| _ { L ^ { r } } + \| h _ { \gamma } ( D u _ { \xi } ) - h _ { \gamma } ( D u ) - h _ { \gamma } ^ { \prime } ( D u ) D ( u _ { \xi } - u ) \| _ { L ^ { r } } \right) } \\ & { \qquad \leq C \left( \| \xi \| _ { H ^ { 1 } } ^ { 2 } + \| \xi \| _ { H ^ { 1 } } \| u _ { \xi } - u \| _ { H _ { 0 } ^ { 1 } } + \| u _ { \xi } - u \| _ { W ^ { 1 , r } } ^ { 2 } \right) , } \end{array}
$$

where $C > 0$ stands for a generic constant and $r \in ( 2 , \hat { p } )$ . Thanks to estimates (2.4) and (2.7), we then obtain that

$$
\lVert \eta \rVert _ { W ^ { 1 , r } } \leq C _ { r } \lVert \xi \rVert _ { H ^ { 1 } } , { \mathrm { ~ f o r ~ } } r \in ( 2 , \hat { p } ) .\tag{2.10}
$$

For $\xi , \zeta \in H ^ { 1 } ( \Omega )$ , we denote by $w _ { \lambda } ^ { ( \xi , \zeta ) }$ the solution of the following equation:

$$
\begin{array} { l } { \displaystyle \mu \big ( D w , D v \big ) + \big ( h _ { \gamma } ^ { \prime } ( D u ) D w , D v \big ) + 2 \int _ { \Omega } \lambda w v d x } \\ { \displaystyle \qquad + \big ( h _ { \gamma } ^ { \prime \prime } ( D u ) [ D z _ { \lambda } ^ { \xi } , D z _ { \lambda } ^ { \zeta } ] , D v \big ) + 2 \int _ { \Omega } \zeta z _ { \lambda } ^ { \xi } v d x + 2 \int _ { \Omega } \xi z _ { \lambda } ^ { \zeta } v d x = 0 , \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) . } \end{array}\tag{2.11}
$$

Existence and uniqueness of $w _ { \lambda } ^ { ( \xi , \zeta ) }$ follows in a standard manner from the Lax-Milgram theorem.

Let now $\lambda _ { \zeta } : = \lambda + \zeta$ and let $z _ { \lambda _ { \zeta } } ^ { \xi } : = G ^ { \prime } ( \lambda _ { \zeta } ) \xi$ , with $u _ { \zeta }$ the solution to (2.1b) corresponding to $\lambda _ { \zeta }$ . Taking the difference between (2.3) for $z _ { \lambda } ^ { \xi }$ and $z _ { \lambda _ { \zeta } } ^ { \xi }$ , we get

$$
\begin{array} { l } { ( 2 . 1 2 ) \quad \mu \big ( D ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) , D v \big ) + \big ( h _ { \gamma } ^ { \prime } ( D u ) D ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) , D v \big ) + 2 \displaystyle \int _ { \Omega } \lambda ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) v d x } \\ { + \big ( \big [ h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) \big ] D z _ { \lambda _ { \zeta } } ^ { \xi } , D v \big ) + 2 \displaystyle \int _ { \Omega } \zeta z _ { \lambda _ { \zeta } } ^ { \xi } v d x + 2 \displaystyle \int _ { \Omega } \xi ( u _ { \zeta } - u ) v d x = 0 , \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) . } \end{array}
$$

Testing (2.12) with $v = z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi }$ , we get

$$
\begin{array} { r l } & { \| z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } \| _ { H _ { 0 } ^ { 1 } } ^ { 2 } \leq C \bigg \{ \bigg | \big ( \big [ h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) \big ] D z _ { \lambda } ^ { \xi } , D ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) \big ) \bigg | } \\ & { \qquad + \left| \displaystyle \int _ { \Omega } \zeta z _ { \lambda } ^ { \xi } ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) d x \right| + \bigg | \displaystyle \int _ { \Omega } \xi ( u _ { \zeta } - u ) ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) d x \bigg | \bigg \} . } \end{array}\tag{2.13}
$$

From the the Lipschitz properties of $h _ { \gamma } ^ { \prime } ( \cdot )$ the last relation yields

$$
\begin{array} { r } { \| z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } \| _ { H _ { 0 } ^ { 1 } } \leq C \left( \| u _ { \zeta } - u \| _ { W ^ { 1 , \hat { p } } } \| z _ { \lambda } ^ { \xi } \| _ { W ^ { 1 , \hat { r } } } + \| \zeta \| _ { H ^ { 1 } } \| z _ { \lambda } ^ { \xi } \| _ { H _ { 0 } ^ { 1 } } + \| \xi \| _ { H ^ { 1 } } \| u _ { \zeta } - u \| _ { H _ { 0 } ^ { 1 } } \right) , } \end{array}
$$

with $\hat { r }$ such that $1 / \hat { p } + 1 / \hat { r } \le 1 / 2$ . Considering (2.9) and (2.6), then the following estimate holds

$$
\begin{array} { r } { \| z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } \| _ { H _ { 0 } ^ { 1 } } \leq C \| \zeta \| _ { H ^ { 1 } } \| \xi \| _ { H ^ { 1 } } . } \end{array}\tag{2.14}
$$

Again, thanks to elliptic regularity theory,

$$
\| z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } \| _ { W ^ { 1 , \hat { q } } } \leq C _ { p } \| \zeta \| _ { H ^ { 1 } } \| \xi \| _ { H ^ { 1 } } , \quad \mathrm { ~ f o r ~ } \hat { q } = \frac { \hat { r } \hat { p } } { \hat { r } + \hat { p } } > 2 .\tag{2.15}
$$

In particular, we may choose $\begin{array} { r } { \hat { r } \ge \frac { 4 \hat { p } } { \hat { p } - 4 } } \end{array}$ , which yields $\hat { q } \geq 4$

By setting $\tau : = z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } - w _ { \lambda } ^ { ( \xi , \zeta ) }$ and subtracting (2.11) from (2.12), we get that

$$
\begin{array} { r l r } {  { \mu \big ( D \tau , D v \big ) + \big ( h _ { \gamma } ^ { \prime } ( D u ) D \tau , D v \big ) + 2 \int _ { \Omega } \lambda \tau v d x = } } \\ & { - \big ( \big [ h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) \big ] D ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) , D v \big ) - 2 \int _ { \Omega } \zeta ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) v d x - 2 \int _ { \Omega } \xi ( u _ { \zeta } - u - z _ { \lambda } ^ { \zeta } ) v d x } \\ & { } & { - ( h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) D z _ { \lambda } ^ { \xi } - h _ { \gamma } ^ { \prime } ( D u ) D z _ { \lambda } ^ { \xi } - h _ { \gamma } ^ { \prime \prime } ( D u ) [ D z _ { \lambda } ^ { \xi } , D z _ { \lambda } ^ { \zeta } ] , D v ) , \quad \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) . ~ } \end{array}
$$

Testing the last equation with $v = \tau$ and using the ellipticity of the terms on the left hand side, we obtain that

$$
\begin{array} { r l } & { \left\| { \tau } \right\| _ { H _ { 0 } ^ { 1 } } \leq C \bigg \{ \left\| \left[ h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) \right] D ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) \right\| _ { L ^ { 2 } } + \left\| \zeta ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) \right\| _ { L ^ { 2 } } + } \\ & { + \left\| \xi ( u _ { \zeta } - u - z _ { \lambda } ^ { \zeta } ) \right\| _ { L ^ { 2 } } + \left\| h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) D z _ { \lambda } ^ { \xi } - h _ { \gamma } ^ { \prime } ( D u ) D z _ { \lambda } ^ { \xi } - h _ { \gamma } ^ { \prime \prime } ( D u ) [ D z _ { \lambda } ^ { \xi } , D z _ { \lambda } ^ { \zeta } ] \right\| _ { L ^ { 2 } } \bigg \} . } \end{array}\tag{2.16}
$$

For the first term on the right hand side, thanks to the Lipschitz continuity of $h _ { \gamma } ^ { \prime }$ and estimate (2.15), we get that

$$
\begin{array} { r l } & { \left\| \left[ h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) \right] D ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) \right\| _ { L ^ { 2 } } \leq \left\| h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) \right\| _ { L ^ { \hat { p } } } \left\| z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } \right\| _ { W ^ { 1 , \hat { q } } } } \\ & { \qquad \leq L \| u _ { \zeta } - u \| _ { W ^ { 1 , \hat { p } } } \left\| z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } \right\| _ { W ^ { 1 , \hat { q } } } } \\ & { \qquad \leq C \| \zeta \| _ { H ^ { 1 } } ^ { 2 } \| \xi \| _ { H ^ { 1 } } . } \end{array}
$$

Since the solution operator has been proved to be Fréchet differentiable, it follows that $\Vert u _ { \zeta } - u - z _ { \lambda } ^ { \zeta } \Vert _ { H _ { 0 } ^ { 1 } } = o ( \Vert \zeta \Vert _ { H ^ { 1 } } )$ and, thus,

$$
\left\| \xi ( u _ { \zeta } - u - z _ { \lambda } ^ { \zeta } ) \right\| _ { L ^ { 2 } } \leq C \| \xi \| _ { H ^ { 1 } } o ( \| \zeta \| _ { H ^ { 1 } } ) .
$$

From (2.14) it also follows that

$$
\left\| \zeta ( z _ { \lambda _ { \zeta } } ^ { \xi } - z _ { \lambda } ^ { \xi } ) \right\| _ { L ^ { 2 } } \leq C \| \zeta \| _ { H ^ { 1 } } ^ { 2 } \| \xi \| _ { H ^ { 1 } } .
$$

For the last term on the right hand side of (2.16), we obtain that

$$
\begin{array} { r } { \left\| \left( h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) - h _ { \gamma } ^ { \prime \prime } ( D u ) D z _ { \lambda } ^ { \zeta } \right) D z _ { \lambda } ^ { \xi } \right\| _ { L ^ { 2 } } \leq \left\| h _ { \gamma } ^ { \prime \prime } ( D u ) D ( u _ { \zeta } - u - z _ { \lambda } ^ { \zeta } ) \right\| _ { L ^ { r } } \| D z _ { \lambda } ^ { \xi } \| _ { L ^ { s } } } \\ { + \left\| h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) - h _ { \gamma } ^ { \prime \prime } ( D u ) D ( u _ { \zeta } - u ) \right\| _ { L ^ { r } } \| D z _ { \lambda } ^ { \xi } \| _ { L ^ { s } } , } \end{array}
$$

where $1 / r + 1 / s = 1 / 2$ and $r \in ( 2 , \hat { p } )$ . Taking into account estimates (2.7), (2.9) and (2.10) we get that

$$
\begin{array} { r } { \left\| \left( h _ { \gamma } ^ { \prime } ( D u _ { \zeta } ) - h _ { \gamma } ^ { \prime } ( D u ) - h _ { \gamma } ^ { \prime \prime } ( D u ) D z _ { \lambda } ^ { \zeta } \right) D z _ { \lambda } ^ { \xi } \right\| _ { L ^ { 2 } } \leq C \| \xi \| _ { H ^ { 1 } } \left( o ( \| \zeta \| _ { H ^ { 1 } } ) + o ( \| u _ { \zeta } - u \| _ { W ^ { 1 , \hat { p } } } ) \right) . } \end{array}
$$

Now plugging the last estimates into (2.16) and using (2.7), we get that

$$
\| \tau \| _ { H _ { 0 } ^ { 1 } } \leq C \| \xi \| _ { H ^ { 1 } } o ( \| \zeta \| _ { H ^ { 1 } } ) .
$$

The last relation ensures the twice differentiability of G and we also have that $w _ { \lambda } ^ { ( \xi , \zeta ) } =$ $G ^ { \prime \prime } ( \lambda ) [ \xi , \zeta ]$

2.2. Optimality conditions. Based on the differentiability properties of the solution operator, a first order optimality system characterizing the optimal weight function is derived next. The solutions to the optimality system are stationary points, which may or may not correspond to local optimal solutions of (2.1). To verify that a stationary point is actually a minimizer, second order sufficient optimality conditions are investigated thereafter.

Theorem 2.3. Let $( u , \lambda ) \in H _ { 0 } ^ { 1 } ( \Omega ) \times V _ { a d }$ be an optimal solution for (2.1). Then there exist $p \in H _ { 0 } ^ { 1 } ( \Omega )$ and $\vartheta \in L ^ { 2 } ( \Omega )$ such that the following optimality system holds (in weak sense):

$$
- \mu \Delta u - \mathrm { D i v } \ q + 2 \lambda ( u - f ) = 0\tag{2.17a}
$$

$$
i n \Omega ,\tag{2.17b}
$$

$$
u = 0
$$

$$
o n \Gamma ,\tag{2.17c}
$$

$$
q = h _ { \gamma } ( D u )
$$

$$
a . e . \ i n \ \Omega ,\tag{2.17d}
$$

$$
- \mu \Delta p - \mathrm { D i v } \ z + 2 ( \lambda p + u - u ^ { \dag } ) = 0
$$

$$
i n \Omega ,\tag{2.17e}
$$

$$
p = 0
$$

$$
o n \Gamma ,\tag{2.17f}
$$

$$
z = h _ { \gamma } ^ { \prime } ( D u ) ^ { * } D p
$$

a.e. in Ω,

$$
\vartheta = - \beta \Delta \lambda + \beta \lambda + ( u - f ) p\tag{2.17g}
$$

$$
i n \Omega ,\tag{2.17h}
$$

$$
\displaystyle \frac { \partial \lambda } { \partial \vec { n } } = 0
$$

on Γ,

$$
\lambda \geq 0 , \quad \vartheta \geq 0 , \quad \vartheta \lambda = 0\tag{2.17i}
$$

a.e. in Ω.

Proof. Since the solution operator is differentiable, it follows, using the reduced cost functional

$$
\mathcal { T } ( \lambda ) = \| u ( \lambda ) - u ^ { \dag } \| _ { L ^ { 2 } } ^ { 2 } + \beta \| \lambda \| _ { H ^ { 1 } ( \Omega ) } ^ { 2 } ,\tag{2.18}
$$

that

$$
\mathcal { I } ^ { \prime } ( \lambda ) ( \xi - \lambda ) = ( u ( \lambda ) - u ^ { \dagger } , u ^ { \prime } ( \lambda ) ( \xi - \lambda ) ) + \beta ( \lambda , \xi - \lambda ) _ { H ^ { 1 } } \geq 0 , \qquad \forall \xi \in V _ { \mathrm { a d } } .\tag{2.19}
$$

Introducing $p \in H _ { 0 } ^ { 1 } ( \Omega )$ as the unique weak solution of the adjoint equations (2.17d)-(2.17f) and using the linearised equation (2.3), we obtain that

$$
\begin{array} { l } { { 2 ( u - u ^ { \dagger } , u ^ { \prime } ) = - \mu ( D p , D u ^ { \prime } ) - \displaystyle \int _ { \Omega } h _ { \gamma } ^ { \prime } ( D u ) ^ { * } D p \cdot D u ^ { \prime } d x - 2 \int _ { \Omega } \lambda u ^ { \prime } p d x } } \\ { { \displaystyle \qquad = 2 \int _ { \Omega } p ( u - f ) ( \xi - \lambda ) d x , } } \end{array}
$$

where we used the notation $u ^ { \prime } : = u ^ { \prime } ( \lambda ) ( \xi - \lambda )$ . Replacing the last term in (2.18), we get that

$$
\beta ( \lambda , \xi - \lambda ) _ { H ^ { 1 } } + \int _ { \Omega } p ( u - f ) ( \xi - \lambda ) d x \geq 0 , \quad \forall \xi \in V _ { \mathrm { a d } } .\tag{2.20}
$$

Inequality (2.20) corresponds to an obstacle type problem with unilateral bounds. Thanks to regularity results for this type of problems (see [29, Thm.5.2, p.294]), it follows that $\lambda \in H ^ { 2 } ( \Omega ) \ ( { \mathrm { i f } } \ f \in L ^ { p } ( \Omega )$ for some $p > 2 )$ and, therefore, we may define

$$
\vartheta : = - \beta \Delta \lambda + \beta \lambda + ( u - f ) p \in L ^ { 2 } ( \Omega ) .
$$

Integrating by parts in (2.20) we then obtain that $\left( \vartheta , \xi - \lambda \right) _ { L ^ { 2 } } \geq 0$ . From the latter and the sign of λ, we finally get that

$$
\lambda \geq 0 , \quad \vartheta \geq 0 , \quad \vartheta \lambda = 0 \quad a . e . \quad \Omega .\tag{2.21}
$$

Remark 2.2. $I f u ^ { \dag } \in L ^ { \infty } ( \Omega )$ and $u ( \lambda ) \in C ^ { 1 , \beta } ( \Omega )$ , it follows from elliptic regularity theory $( s e e , \ e . g . , \ \left. \mathcal { Q } \mathcal { Q } \right. )$ that the adjoint state has the extra regularity $p \in W ^ { 1 , q } ( \Omega )$ , for all $q \in$ $( 2 , + \infty )$ , and

$$
\| p \| _ { W ^ { 1 , q } } \leq C _ { q } \| u - u ^ { \dagger } \| _ { L ^ { \infty } } .\tag{2.22}
$$

The complementarity condition (2.21) can also be reformulated as the following nonsmooth equation:

$$
\begin{array} { r } { \vartheta = \operatorname* { m a x } ( 0 , \vartheta - \alpha \lambda ) , \mathrm { ~ f o r ~ a n y ~ } \alpha > 0 , } \end{array}
$$

where the max operation has to be understood in an almost everywhere sense. By choosing $\alpha = \beta$ and using (2.17g) one gets

$$
- \beta \Delta \lambda + \beta \lambda + ( u - f ) p - \operatorname* { m a x } ( 0 , - \beta \Delta \lambda + ( u - f ) p ) = 0 .\tag{2.23}
$$

Altogether, we obtain the following system for $y = ( u , q , p , z , \lambda )$

$$
F ( y ) = \left( \begin{array} { c } { - \mu \Delta u - \mathrm { D i v } \mathrm { ~ } q + 2 \lambda ( u - f ) } \\ { h _ { \gamma } ( D u ) - q } \\ { - \mu \Delta p - \mathrm { D i v } \mathrm { ~ } z + 2 \lambda p + 2 ( u - u ^ { \dag } ) } \\ { h _ { \gamma } ^ { \prime } ( D u ) ^ { * } D p - z } \\ { - \beta \Delta \lambda + \beta \lambda + ( u - f ) p - \operatorname* { m a x } \left( 0 , - \beta \Delta \lambda + ( u - f ) p \right) } \end{array} \right) = 0 ,\tag{2.24}
$$

where $F : V  W$ with $V : = H _ { 0 } ^ { 1 } ( \Omega ) \times L ^ { 2 } ( \Omega ) \times H _ { 0 } ^ { 1 } ( \Omega ) \times L ^ { 2 } ( \Omega ) \times H ^ { 1 } ( \Omega )$ and $W : =$ $H ^ { - 1 } ( \Omega ) \times L ^ { 2 } ( \Omega ) \times H ^ { - 1 } ( \Omega ) \times L ^ { 2 } ( \Omega ) \stackrel {  } { \times } H ^ { 1 } ( \Omega ) ^ { \prime }$ . The last equation in (2.24) is complemented with homogeneous Neumann boundary condition for λ.

As mentioned previously, sufficient optimality conditions are important in order to verify that a given stationary point is indeed a minimizer of the original optimization problem. Thanks to the differentiability properties of the solution mapping (see Theorem 2.2), we can derive a second-order sufficient optimality condition. To state it, let us start by computing the second derivatives of $J ( u , \lambda )$ and the state equation operator $e ( u , \lambda )$ defined in (2.1b). For $( u , \lambda ) \in H _ { 0 } ^ { 1 } ( \Omega ) \times H ^ { 1 } ( \Omega )$ and for all $w , \eta \in H _ { 0 } ^ { 1 } ( \Omega ) , l \in H ^ { 1 } ( \Omega )$ , we have:

(2.25a)

$$
e _ { \lambda \lambda } ( u , \lambda ) = 0\tag{2.25b}
$$

$$
\langle e _ { u \lambda } ( u , \lambda ) [ w , l ] , v \rangle _ { H ^ { - 1 } , H _ { 0 } ^ { 1 } } = 2 \int _ { \Omega } w l v d x \quad \forall v \in H _ { 0 } ^ { 1 } ( \Omega )\tag{2.25c}
$$

$$
\left. e _ { u u } ( u , \lambda ) [ w , \eta ] , v \right. _ { H ^ { - 1 } , H _ { 0 } ^ { 1 } } = \int _ { \Omega } h ^ { \prime \prime } ( D u ) [ D w , D \eta ] \cdot D v d x , \quad \forall v \in H _ { 0 } ^ { 1 } ( \Omega ) .
$$

Note that for any fixed $\lambda \in H ^ { 1 } ( \Omega )$ and $u \in H _ { 0 } ^ { 1 } ( \Omega )$ , we also get

$$
\left. e _ { u } ( u , \lambda ) w , v \right. _ { H ^ { - 1 } , H _ { 0 } ^ { 1 } } = \mu \big ( D w , D v \big ) _ { L ^ { 2 } } + \left( h _ { \gamma } ^ { \prime } ( D u ) D w , D v \right) _ { L ^ { 2 } } + 2 \int _ { \Omega } \lambda w v d x ,\tag{2.26}
$$

for all $v \in H _ { 0 } ^ { 1 } ( \Omega )$ . Now let $\begin{array} { r } { a : = 1 - \frac { 1 } { 2 \gamma } } \end{array}$ and $\begin{array} { r } { b : = 1 + \frac { 1 } { 2 \gamma } } \end{array}$ , and let us introduce the sets

$$
\begin{array} { r l } & { \mathcal { A } ^ { \gamma } ( u ) : = \big \{ \in \Omega : \gamma | D u ( x ) | \geq b \big \} , } \\ & { \mathcal { S } ^ { \gamma } ( u ) : = \big \{ x \in \Omega : a < \gamma | D u ( x ) | < b \big \} , } \\ & { \mathcal { T } ^ { \gamma } ( u ) : = \big \{ x \in \Omega : \gamma | D u ( x ) | \leq a \big \} , } \end{array}\tag{2.27}
$$

and $\begin{array} { r } { t _ { 1 } ( u ) : = \frac { \gamma } { 2 } \big ( \gamma | D u | - a \big ) = \frac { \gamma } { 2 } \big ( \gamma | D u | - 1 + \frac { 1 } { 2 \gamma } \big ) ; t _ { 2 } ( u ) = \gamma | D u | - 1 - \frac { 3 } { 2 \gamma } } \end{array}$ . For all $z \in H _ { 0 } ^ { 1 } ( \Omega )$ we get the following expressions for the derivatives of $h _ { \gamma }$ :

$$
\begin{array} { l } { \displaystyle h _ { \gamma } ^ { \prime } ( D u ) D z = \chi _ { A ^ { \gamma } ( u ) } \bigg \{ \frac { D z } { | D u | } - \frac { \langle D u , D z \rangle } { | D u | ^ { 3 } } D u \bigg \} + \gamma \chi _ { \mathcal { T } ^ { \gamma } ( u ) } \big ( D z \big ) } \\ { \displaystyle \qquad + \chi _ { \mathcal { S } ^ { \gamma } ( u ) } \bigg \{ \frac { \gamma } { 2 } D z + \gamma ^ { 2 } \big ( \gamma | D u | - 1 \big ) \bigg [ 2 \gamma ^ { 2 } t _ { 1 } ( u ) t _ { 2 } ( u ) - 1 \bigg ] \frac { \langle D u , D z \rangle } { | D u | ^ { 2 } } D u } \\ { \displaystyle \qquad + \left[ \frac { 2 \gamma - 1 } { 4 \gamma } - \frac { \gamma t _ { 1 } ( u ) t _ { 2 } ( u ) } { 2 } + \frac { \gamma ^ { 3 } t _ { 1 } ^ { 2 } ( u ) t _ { 2 } ^ { 2 } ( u ) } { 2 } \right] \bigg ( \frac { D z } { | D u | } - \frac { \langle D u , D z \rangle } { | D u | ^ { 3 } } D u \bigg ) \bigg \} } \end{array}\tag{2.28}
$$

and

$$
\begin{array} { r l } & { \displaystyle h _ { \gamma } ^ { \prime \prime } ( D u ) [ D p , D z ] = \chi _ { A ^ { \gamma } ( u ) } \Phi ( D u , D p ) D z } \\ & { \qquad + \chi _ { S ^ { \gamma } ( u ) } \bigg \{ \left[ \frac { \gamma } { 2 } t _ { 1 } ( u ) t _ { 2 } ( u ) \bigg ( 4 \gamma ^ { 3 } | D u | \big ( \gamma | D u | - 1 \big ) - \gamma ^ { 2 } t _ { 1 } ( u ) t _ { 2 } ( u ) + 1 \bigg ) \right. } \\ & { \qquad \left. - \left( \gamma ^ { 3 } | D u | ^ { 2 } - \gamma ^ { 2 } | D u | + \frac { 1 } { 2 } - \frac { 1 } { 4 \gamma } \right) \right] \Phi ( D u , D p ) D z } \\ & { \qquad \quad + 6 \gamma ^ { 5 } t _ { 1 } ( u ) t _ { 2 } ( u ) \frac { \langle D u , D p \rangle ( D u D u ^ { T } ) } { | D u | ^ { 3 } } D z \bigg \} , } \end{array}\tag{2.29}
$$

with the operator

$$
\Phi ( D u , D p ) : = \frac { 3 \langle D u , D p \rangle ( D u D u ^ { T } ) } { | D u | ^ { 5 } } - \frac { ( D p D u ^ { T } ) } { | D u | ^ { 3 } } - \frac { ( D u D p ^ { T } ) } { | D u | ^ { 3 } } - \frac { \langle D u , D p \rangle } { | D u | ^ { 3 } } .
$$

We also define the cone of critical directions by

$$
K ( \lambda ^ { * } ) = \left\{ l \in H ^ { 1 } ( \Omega ) : l ( x ) \left\{ \begin{array} { l c l } { { = 0 } } & { { \mathrm { i f } } } & { { \vartheta ( x ) \neq 0 } } \\ { { \geq 0 } } & { { \mathrm { i f } } } & { { \vartheta ( x ) = 0 \quad \mathrm { a n d } \quad \lambda ^ { * } ( x ) = 0 } } \end{array} \right. \right\} .\tag{2.30}
$$

Now let us state the second order optimality condition for problem (2.1). The proof goes along the lines of [6, 7]. However, since in our case the control enters in a bilinear way and the PDE has a quasilinear structure, the proof has to be modified accordingly.

Theorem 2.4. Under the same hypotheses of Theorem 2.2, let $( u ^ { * } , \lambda ^ { * } , p ^ { * } )$ be a solution of the optimality system (2.17) and suppose that there exists $\rho > 0$ such that

$$
2 \| w \| _ { L ^ { 2 } } ^ { 2 } + 2 \beta \| l \| _ { H ^ { 1 } } ^ { 2 } + \int _ { \Omega } h ^ { \prime \prime } ( D u ^ { * } ) [ D w ] ^ { 2 } \cdot D p ^ { * } d x + 4 \int _ { \Omega } w l p ^ { * } d x \geq \rho \| l \| _ { H ^ { 1 } } ^ { 2 } ,\tag{2.31}
$$

for every pair $( w , l ) \in H _ { 0 } ^ { 1 } ( \Omega ) \times K ( \lambda ^ { * } ) , ( w , l ) \neq ( 0 , 0 )$ which satisfies the linearized equation:

$$
\mu \big ( D w , D v \big ) _ { L ^ { 2 } } + \big ( h _ { \gamma } ^ { \prime } ( D u ^ { * } ) D w , D v \big ) _ { L ^ { 2 } } + 2 \int _ { \Omega } l ( u ^ { * } - f ) v d x + 2 \int _ { \Omega } \lambda ^ { * } w v d x = 0 , \forall v \in V .\tag{2.32}
$$

Then there exist $\sigma > 0$ and $\tau > 0$ such that

$$
J ( u ^ { * } , \lambda ^ { * } ) + \tau \| \lambda - \lambda ^ { * } \| _ { H ^ { 1 } } ^ { 2 } \leq J ( u , \lambda ) ,\tag{2.33}
$$

for every feasible pair $( u , \lambda )$ such that $u = G ( \lambda )$ and $\| \lambda - \lambda ^ { * } \| _ { H ^ { 1 } } \leq \sigma$

Proof. Suppose that $\lambda ^ { * }$ does not satisfy the growth condition (2.33). Then there exists a feasible sequence $\{ \lambda _ { k } \} _ { k } \subset H ^ { 1 } ( \Omega )$ such that

(2.34)

$$
\| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } } < { \frac { 1 } { k ^ { 2 } } } \quad { \mathrm { a n d } }\tag{2.35}
$$

$$
J ( u ^ { * } , \lambda ^ { * } ) + \frac { 1 } { k } \| \lambda - \lambda ^ { * } \| _ { H ^ { 1 } } ^ { 2 } > J ( u _ { k } , \lambda _ { k } ) = \mathcal { L } ( u _ { k } , \lambda _ { k } , p ^ { * } ) \quad \forall k ,
$$

where $u _ { k } = G ( \lambda _ { k } )$ and $\mathcal { L } ( u , \lambda , p ) : = \langle e ( u , \lambda ) , p \rangle _ { H ^ { - 1 } , H _ { \mathrm { 0 } } ^ { 1 } } + J ( u , \lambda )$ . From (2.7) we then get that $u _ { k } \to u ^ { * }$ strongly in $W ^ { 1 , \hat { p } }$ , with $\hat { p } > 4$ . By setting $\rho _ { k } = \| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } }$ 0 and $\begin{array} { r } { \zeta _ { k } = \frac 1 { \rho _ { k } } ( \lambda _ { k } - \lambda ^ { * } ) } \end{array}$ it follows that $\| \zeta _ { k } \| _ { H ^ { 1 } } = 1$ and therefore we may extract a subsequence, denoted the same, which converges to ζ weakly in $H ^ { 1 } ( \Omega )$

Step 1. By the mean value theorem we have

$$
\begin{array} { r l } & { \mathcal { L } ( u _ { k } , \lambda _ { k } , p ^ { * } ) + \mathcal { L } _ { u } ( \nu _ { k } , \lambda _ { k } , p ^ { * } ) ( u ^ { * } - u _ { k } ) = \mathcal { L } ( u ^ { * } , \lambda _ { k } , p ^ { * } ) } \\ & { \qquad = \mathcal { L } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) + \rho _ { k } \mathcal { L } _ { \lambda } ( u ^ { * } , \xi _ { k } , p ^ { * } ) \zeta _ { k } } \end{array}
$$

where $\nu _ { k } , \ \xi _ { k }$ are points between $u ^ { * }$ and $u _ { k } , \ \lambda ^ { * }$ and $\lambda _ { k } .$ , respectively. From (2.35) and $J ( u ^ { * } , \lambda ^ { * } ) = \mathcal { L } ( u ^ { * } , \lambda ^ { * } , p ^ { * } )$ it follows that

$$
\mathcal { L } _ { \lambda } ( u ^ { * } , \xi _ { k } , p ^ { * } ) \zeta _ { k } < \frac { 1 } { k } \| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } } + \frac { 1 } { \rho _ { k } } \mathcal { L } _ { u } ( \nu _ { k } , \lambda _ { k } , p ^ { * } ) ( u ^ { * } - u _ { k } ) .\tag{2.36}
$$

By using again the mean value theorem for the last term on the first variable, we obtain

$$
\begin{array} { r l } & { \mathcal { L } _ { u } ( \nu _ { k } , \lambda _ { k } , p ^ { * } ) ( u ^ { * } - u _ { k } ) = J _ { u } ( \nu _ { k } ) ( u ^ { * } - u _ { k } ) + \langle p ^ { * } , e _ { u } ( \nu _ { k } , \lambda _ { k } ) ( u ^ { * } - u _ { k } ) \rangle _ { H _ { 0 } ^ { 1 } , H ^ { - 1 } } } \\ & { \qquad = J _ { u } ( \nu _ { k } ) ( u ^ { * } - u _ { k } ) + \langle p ^ { * } , e _ { u } ( u ^ { * } , \lambda _ { k } ) ( u ^ { * } - u _ { k } ) \rangle _ { H _ { 0 } ^ { 1 } , H ^ { - 1 } } } \\ & { \qquad + \langle p ^ { * } , e _ { u u } ( u ^ { * } , \lambda _ { k } ) ( \nu _ { k } - u ^ { * } ) ( u ^ { * } - u _ { k } ) \rangle _ { H _ { 0 } ^ { 1 } , H ^ { - 1 } } } \\ & { \qquad + \langle p ^ { * } , \big ( e _ { u u } ( \eta _ { k } , \lambda _ { k } ) - e _ { u u } ( u ^ { * } , \lambda _ { k } ) \big ) ( \nu _ { k } - u ^ { * } ) ( u ^ { * } - u _ { k } ) \rangle _ { H _ { 0 } ^ { 1 } , H ^ { - 1 } } , } \end{array}
$$

where $\eta _ { k } = u ^ { * } + t ( \nu _ { k } - u ^ { * } )$ , for some $t \in [ 0 , 1 ]$ . From (2.26) and the optimality system (2.17) it follows that

$$
\begin{array} { r l r } {  { \langle p ^ { * } , e _ { u } ( u ^ { * } , \lambda _ { k } ) ( u ^ { * } - u _ { k } ) \rangle _ { H _ { 0 } ^ { 1 } , H ^ { - 1 } } } } \\ & { } & { \quad = \langle p ^ { * } , e _ { u } ( u ^ { * } , \lambda ^ { * } ) ( u ^ { * } - u _ { k } ) \rangle _ { H _ { 0 } ^ { 1 } , H ^ { - 1 } } + 2 \int _ { \Omega } ( \lambda _ { k } - \lambda ^ { * } ) ( u ^ { * } - u _ { k } ) p ^ { * } d x } \\ & { } & { \quad = - \ J _ { u } ( u ^ { * } ) ( u ^ { * } - u _ { k } ) + 2 \int _ { \Omega } ( \lambda _ { k } - \lambda ^ { * } ) ( u ^ { * } - u _ { k } ) p ^ { * } d x . \quad } \end{array}
$$

Hence, from the Lipschitz continuity and the boundedness of $h _ { \gamma } ^ { \prime \prime }$ , and the extra regularity of p (see Remark 2.2), we get

$$
\begin{array} { r l } & { \big | \mathcal { L } _ { u } ( \nu _ { k } , \lambda _ { k } , p ^ { * } ) ( u ^ { * } - u _ { k } ) \big | \leq \| J _ { u } ( \nu _ { k } ) - J _ { u } ( u ^ { * } ) \| _ { H ^ { - 1 } } \| u ^ { * } - u _ { k } \| _ { H _ { 0 } ^ { 1 } } } \\ & { \qquad + 2 \| \lambda _ { k } - \lambda ^ { * } \| _ { L ^ { 3 } } \| u ^ { * } - u _ { k } \| _ { L ^ { 3 } } \| p ^ { * } \| _ { L ^ { 3 } } } \\ & { \qquad + L _ { 1 } ^ { \gamma } \| p ^ { * } \| _ { H _ { 0 } ^ { 1 } } \| \nu _ { k } - u ^ { * } \| _ { W ^ { 1 , \hat { p } } } \| u ^ { * } - u _ { k } \| _ { W ^ { 1 , \hat { p } } } } \\ & { \qquad + L _ { 2 } ^ { \gamma } \| p ^ { * } \| _ { W ^ { 1 , 4 } } \| \nu _ { k } - u ^ { * } \| _ { W ^ { 1 , \hat { p } } } ^ { 2 } \| u ^ { * } - u _ { k } \| _ { W ^ { 1 , \hat { p } } } . } \end{array}
$$

Due to the quadratic cost and the convergence $\zeta _ { k }  \zeta , \xi _ { k } \to \lambda ^ { * }$ in $H ^ { 1 } ( \Omega )$ and $u _ { k } \to u ^ { * }$ in $W ^ { 1 , 4 } ( \Omega )$ , from (2.36) it follows that

$$
\mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta = \operatorname* { l i m } _ { k \to \infty } \mathcal { L } _ { \lambda } ( u ^ { * } , \xi _ { k } , p ^ { * } ) \zeta _ { k } \le 0 .
$$

On the other hand, since $\lambda _ { k } ( x ) \geq 0$ a.e in $\Omega ,$ it follows that

$$
\begin{array} { r } { \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } = \rho _ { k } \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( \lambda _ { k } - \lambda ^ { * } ) \geq 0 . } \end{array}\tag{2.37}
$$

Since $\zeta _ { k } \to \zeta$ one gets $\mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta = \operatorname* { l i m } _ { k \to \infty } \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } \geq 0$ . Altogether we obtain that $\mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta = 0$

Step 2. Now we will show that $\zeta \in \mathcal { K } ( \lambda ^ { * } )$ . The set

$$
\left\{ v \in H ^ { 1 } ( \Omega ) : v ( x ) \geq 0 \quad { \mathrm { i f } } \quad \vartheta ( x ) = 0 \quad { \mathrm { a n d } } \quad \lambda ^ { * } ( x ) = 0 \right\}
$$

is convex and closed, hence it is weakly sequentially closed. Since $\lambda _ { k }$ is feasible, then for each $k , \zeta _ { k }$ belongs to this set and, consequently, ζ also does. From (2.17i) it follows that $\vartheta ( x ) \zeta ( x ) \geq 0$ a.e in Ω, which implies

$$
0 = \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta = \beta \big ( \lambda ^ { * } , \zeta \big ) _ { H ^ { 1 } } + \int _ { \Omega } \big ( u ^ { * } - f \big ) p ^ { * } \zeta = \int _ { \Omega } \vartheta \zeta d x = \int _ { \Omega } \vert \vartheta \zeta \vert d x .
$$

It follows that $\zeta ( x ) = 0 { \mathrm { ~ i f ~ } } \vartheta ( x ) \neq 0$ and therefore $\zeta \in \kappa ( \lambda ^ { * } )$

Step $\mathcal { S } \ ( \zeta = 0 )$ . Using a Taylor expansion of the Lagrangian L at $( u ^ { * } , \lambda ^ { * } , p ^ { * } )$ we have

$$
\begin{array} { l } { \displaystyle { \mathcal { L } ( u _ { k } , \lambda _ { k } , p ^ { * } ) = \mathcal { L } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) + \rho _ { k } \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } + \frac { \rho _ { k } ^ { 2 } } { 2 } \mathcal { L } _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } ^ { 2 } } } \\ { \displaystyle \quad \quad \quad \quad \quad \quad \quad + \rho _ { k } \mathcal { L } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( u _ { k } - u ^ { * } ) \zeta _ { k } + \frac { 1 } { 2 } \mathcal { L } _ { u u } ( \nu _ { k } , \lambda ^ { * } , p ^ { * } ) ( u _ { k } - u ^ { * } ) ^ { 2 } , }  \end{array}\tag{2.38}
$$

where $\nu _ { k }$ is an intermediate point between $u _ { k }$ and $u ^ { * }$ . Therefore, thanks to the bilinear control structure,

$$
\begin{array} { l } { \displaystyle \rho _ { k } \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } + \frac { \rho _ { k } ^ { 2 } } { 2 } \mathcal { L } _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } ^ { 2 } + \rho _ { k } \mathcal { L } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( u _ { k } - u ^ { * } ) \zeta _ { k } } \\ { \displaystyle \quad \quad \quad + \frac { \rho _ { k } ^ { 2 } } { 2 } \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \bigg ( \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) ^ { 2 } } \\ { \displaystyle = \mathcal { L } ( u _ { k } , \lambda _ { k } , p ^ { * } ) - \mathcal { L } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) } \\ { \displaystyle \quad \quad \quad + \frac { \rho _ { k } ^ { 2 } } { 2 } \bigg [ \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) - \mathcal { L } _ { u u } ( \nu _ { k } , \lambda ^ { * } , p ^ { * } ) \bigg ] \bigg ( \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) ^ { 2 } . } \end{array}\tag{2.39}
$$

Moreover, from (2.35) it follows that

$$
\mathcal { L } ( u _ { k } , \lambda _ { k } , p ^ { * } ) - \mathcal { L } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) < \frac { \rho _ { k } ^ { 2 } } { k } .\tag{2.40}
$$

From the properties of $G ,$ we have that $\begin{array} { r } { \lVert \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \rVert _ { W ^ { 1 , 4 } } = \frac { \lVert G ( \lambda _ { k } ) - G ( \lambda ^ { * } ) \rVert _ { W ^ { 1 , 4 } } } { \lVert \lambda _ { k } - \lambda ^ { * } \rVert _ { H ^ { 1 } } } } \end{array}$ is bounded. Hence, from $\lambda _ { k } \to \lambda ^ { * } , \| \zeta _ { k } \| _ { H ^ { 1 } } = 1$ and by (2.7) we obtain

$$
\begin{array} { r l } & { \bigg | \bigg [ \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) - \mathcal { L } _ { u u } ( \nu _ { k } , \lambda ^ { * } , p ^ { * } ) \bigg ] \bigg ( \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) ^ { 2 } \bigg | } \\ & { \quad \leq L _ { 2 } ^ { \gamma } \| p ^ { * } \| _ { W ^ { 1 , 4 } } \| u ^ { * } - u _ { k } \| _ { W ^ { 1 , 4 } } \bigg \| \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg \| _ { W ^ { 1 , 4 } } ^ { 2 } \overset { k \to \infty } { \longrightarrow } 0 . } \end{array}\tag{2.41}
$$

From (2.39) it follows that

$$
\begin{array} { r l } & { \underset { k  \infty } { \operatorname* { l i m } } \operatorname* { i n f } \mathcal { L } _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } ^ { 2 } + \underset { k  \infty } { \operatorname* { l i m } } \operatorname* { i n f } \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \bigg ( \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) ^ { 2 } } \\ & { \qquad + 2 \underset { k  \infty } { \operatorname* { l i m } } \operatorname* { i n f } \frac { 1 } { \rho _ { k } } \mathcal { L } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( u _ { k } - u ^ { * } ) \zeta _ { k } } \\ & { \qquad \leq 2 \underset { k  \infty } { \operatorname* { l i m } } \operatorname* { s u p } \frac { 1 } { \rho _ { k } ^ { 2 } } \big [ \mathcal { L } ( u _ { k } , \lambda _ { k } , p ^ { * } ) - \mathcal { L } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \big ] - 2 \underset { k  \infty } { \operatorname* { l i m } } \underset { \rho _ { k } } { \operatorname* { i n f } } \frac { 1 } { \rho _ { k } } \mathcal { L } _ { \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } . } \end{array}
$$

Since $\mathcal { L } _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } ^ { 2 } = 2 \beta \| \zeta _ { k } \| _ { H ^ { 1 } } ^ { 2 }$ 1 is weakly lower semi-continuous and from (2.37), (2.40), the last relation implies

$$
\begin{array} { r l r } {  { \mathcal L _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta ^ { 2 } + \operatorname* { l i m } _ { k \to \infty } \operatorname* { i n f } \mathcal L _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \bigg ( \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) ^ { 2 } } } \\ & { } & { \quad + \ 2 \operatorname* { l i m } _ { k \to \infty } \operatorname* { i n f } \mathcal L _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \bigg ( \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) \zeta _ { k } \leq 2 \operatorname* { l i m } _ { k \to \infty } \frac { 1 } { k } = 0 . } \end{array}\tag{2.42}
$$

Let us denote by $\vartheta _ { \zeta _ { k } }$ the solution of (2.32) associated with $\zeta _ { k }$ . Since $\zeta _ { k } \to \zeta$ in $H ^ { 1 } ( \Omega )$ and $\| \zeta _ { k } \| _ { H ^ { 1 } } = 1$ one gets that $\zeta _ { k } \to \zeta$ in $L ^ { p } ( \Omega )$ , for all $p \in [ 1 , \infty )$ . Hence, from the linearized equation and the continuous invertibility of $e _ { u } ( u ^ { * } , \lambda ^ { * } )$ , we have $\vartheta _ { \zeta _ { k } }  \vartheta _ { \zeta }$ in $W ^ { 1 , 4 } ( \Omega )$

Besides,

$$
{ \mathcal { L } } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) { \bigg ( } { \frac { u _ { k } - u ^ { * } } { \rho _ { k } } } { \bigg ) } ^ { 2 } = { \mathcal { L } } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) { \bigg ( } { \frac { G ( \lambda _ { k } ) - G ( \lambda ^ { * } ) } { \| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } } } } - \vartheta _ { \zeta _ { k } } { \bigg ) } ^ { 2 }
$$

$$
+ \ 2 \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \bigg ( \frac { G ( \lambda _ { k } ) - G ( \lambda ^ { * } ) } { \| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } } } - \vartheta _ { \zeta _ { k } } , \vartheta _ { \zeta _ { k } } \bigg ) + \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( \vartheta _ { \zeta _ { k } } ) ^ { 2 }
$$

and

$$
\begin{array} { c } { { { \mathcal { L } } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \Bigg ( \displaystyle \frac { u _ { k } - u ^ { * } } { \rho _ { k } } \bigg ) \zeta _ { k } = { \mathcal { L } } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \Bigg ( \displaystyle \frac { G ( \lambda _ { k } ) - G ( \lambda ^ { * } ) } { \| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } } } - \vartheta _ { \zeta _ { k } } \Bigg ) \zeta _ { k } } } \\ { { + { \mathcal { L } } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( \vartheta _ { \zeta _ { k } } , \zeta _ { k } ) . } } \end{array}
$$

Note that $\boldsymbol { \vartheta } _ { \zeta _ { k } }$ also corresponds to the derivative of the control-to-state mapping G at $\lambda ^ { * }$ in direction $\zeta _ { k }$ . From the differentiability of $G ,$ it follows that $\frac { G ( \lambda _ { k } ) - G ( \lambda ^ { * } ) } { \| \lambda _ { k } - \lambda ^ { * } \| _ { H ^ { 1 } } } - \vartheta _ { \zeta _ { k } } \underset { k  \infty } { \longrightarrow } 0$ in $W ^ { 1 , 4 } ( \Omega )$ Due to the continuity of the bilinear form $\mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } )$ , since $\vartheta _ { \zeta _ { k } } \  \vartheta _ { \zeta }$ and from $\left( 2 . 1 7 \mathrm { g } \mathrm { - } 2 . 1 7 \mathrm { i } \right)$ , we get

$$
\mathcal { L } _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta ^ { 2 } + 2 \mathcal { L } _ { u \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) ( \vartheta _ { \zeta } , \zeta ) + \mathcal { L } _ { u u } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \vartheta _ { \zeta } ^ { 2 } \leq 2 \operatorname* { l i m } _ { k  \infty } \frac { 1 } { k } = 0 .
$$

Since $\zeta \in \mathcal { K } ( \lambda ^ { * } )$ , from (2.31) it then follows that $( \zeta , \vartheta _ { \zeta } ) = 0$

Step 4: Finally, from $\vartheta _ { \zeta _ { k } }  \vartheta _ { \zeta } = 0$ , (2.31), (2.37), (2.40) we have

$$
\operatorname* { l i m } _ { k \to \infty } \operatorname* { s u p } \rho \| \zeta _ { k } \| _ { H ^ { 1 } } ^ { 2 } \leq \operatorname* { l i m } _ { k \to \infty } \operatorname* { s u p } \mathcal { L } _ { \lambda \lambda } ( u ^ { * } , \lambda ^ { * } , p ^ { * } ) \zeta _ { k } ^ { 2 } \leq 2 \operatorname* { l i m } _ { k \to \infty } \frac { 1 } { k } = 0 .
$$

Hence, $\zeta _ { k }  0$ in $H ^ { 1 } ( \Omega )$ , which is in contradiction to $\| \zeta _ { k } \| _ { H ^ { 1 } } = 1$

## 3. Discretization and numerical treatment

In this section we present a numerical strategy for the solution of the optimality system (2.24). We start by explaining how the domain is discretized using finite differences and introduce the resulting discrete operators. Due to the size of the problem, an overlapping Schwarz domain decomposition strategy is considered, where the transmission conditions between subdomains are determined in an optimized way. The resulting subdomain finitedimensional nonlinear systems are then solved by using a semismooth Newton method, for which local superlinear convergence is verified. A further modification of the semismooth Newton algorithm is introduced in order to get a global convergent behaviour.

3.1. Discretization schemes. For the image domain, we use a finite differences scheme on a uniform mesh and consider the problem (2.24) on the domain $\Omega : = [ 0 , ( m - 1 ) h ] \times $ $[ 0 , ( l - 1 ) h ]$ , where h denotes the mesh step size, and $w , l \in \mathbb { N } ^ { * }$ depend on the resolution of the input data. In practice, m and l are width and length of the input images $f , u ^ { \dagger }$ in pixels. In what follows, the notation ${ \mathbf u } , { \mathbf q } , { \mathbf p } , { \mathbf z } , \lambda$ is used for the discretized variables that approximate $u , q , p , z , \lambda$ and $F _ { h } , \mathrm { D i v } _ { h } , \Delta _ { h }$ are used for the discrete approximations of $F , { \mathrm { D i v } } , \Delta ,$ respectively.

In order to approximate the state and adjoint variables, as well as their derivatives, we consider a modified finite differences scheme (see [23]). We define the following grid domains:

$$
\Omega _ { h } = \{ x _ { i j } : = ( ( i - 1 ) h , ( j - 1 ) h ) | i = 1 , \ldots , m ; j = 1 , \ldots , l \} ,
$$

$$
\Omega _ { h } ^ { 1 } = \{ x _ { i j } : = ( ( i - 0 . 5 ) h , ( j - 1 ) h ) | i = 1 , \ldots , m ; j = 1 , \ldots , l \} ,
$$

$$
\Omega _ { h } ^ { 2 } = \{ x _ { i j } : = ( ( i - 1 ) h , ( j - 0 . 5 ) h ) | i = 1 , \ldots , m ; j = 1 , \ldots , l \} .
$$

and the corresponding spaces of grid functions:

$$
\begin{array} { r } { U _ { h } = \big \{ \mathbf { u } _ { i j } : = u ( x _ { i j } ) | x _ { i j } \in \Omega _ { h } ; \quad u _ { i 0 } = u _ { 0 j } = 0 ; \quad 1 \leq i \leq m , \quad 1 \leq j \leq l \big \} , } \end{array}
$$

$$
\Lambda _ { h } = \{ \lambda _ { i j } : = \lambda ( x _ { i j } ) | x _ { i j } \in \Omega _ { h } ; \quad 1 \leq i \leq m , \quad 1 \leq j \leq l \} ,
$$

$$
D _ { u } ^ { 1 } = \{ \mathbf { v } _ { i j } : = v ( x _ { i j } ) | x _ { i j } \in \Omega _ { h } ^ { 1 } ; \quad 1 \leq i \leq m , \quad 1 \leq j < l \} ,
$$

$$
D _ { u } ^ { 2 } = \{ \mathbf { w } _ { i j } : = w ( x _ { i j } ) | x _ { i j } \in \Omega _ { h } ^ { 2 } ; \quad 1 \leq i < m , \quad 1 \leq j \leq l \} .
$$

Therefore, $\mathbf { u } , \mathbf { p } \in U _ { h } , \boldsymbol { \lambda } \in \Lambda _ { h }$ and $\mathbf { q } , \mathbf { z } \in D _ { u } ^ { 1 } \times D _ { u } ^ { 2 }$ . We define the operator $D _ { h }$ as follows:

$$
D _ { h } : \Lambda _ { h } \longrightarrow D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } , \quad ( D _ { h } \mathbf { v } ) _ { i , j } = \left( ( D _ { h _ { x _ { 1 } } } \mathbf { v } ) _ { i , j } , ( D _ { h _ { x _ { 2 } } } \mathbf { v } ) _ { i , j } \right)
$$

where $D _ { h _ { x _ { 1 } } }$ and $D _ { h _ { x _ { 2 } } }$ are computed by forward differences of the “inner points”

$$
( D _ { h _ { x _ { 1 } } } { \bf v } ) _ { i , j } : = \frac { { \bf v } _ { i + 1 , j } - { \bf v } _ { i , j } } { h } , \quad ( D _ { h _ { x _ { 2 } } } { \bf v } ) _ { i , j } : = \frac { { \bf v } _ { i , j + 1 } - { \bf v } _ { i , j } } { h } , \quad 1 \leq i < m - 1 , 1 \leq j < l - 1 .
$$

The discrete Laplacian $\Delta _ { h } : \Lambda _ { h } \to \Lambda _ { h }$ is computed by using a classical five point stencil. For the homogeneous Neumann boundary conditions for $u , p$ and $\lambda$ we get

$$
\begin{array} { c c c c c c } { \mathbf { u } _ { 0 , j } = \mathbf { u } _ { 2 , j } , } & { \mathbf { u } _ { m + 1 , j } = \mathbf { u } _ { m - 1 , j } } & { ( 1 \leq j \leq l ) ; } & { \mathbf { u } _ { i , 2 } = \mathbf { u } _ { i , 0 } , } & { \mathbf { u } _ { i , l + 1 } = \mathbf { u } _ { i , l - 1 } } & { ( 1 \leq i \leq m ) } \\ { \mathbf { p } _ { 0 , j } = \mathbf { p } _ { 2 , j } , } & { \mathbf { p } _ { m + 1 , j } = \mathbf { p } _ { m - 1 , j } } & { ( 1 \leq j \leq l ) ; } & { \mathbf { p } _ { i , 2 } = \mathbf { p } _ { i , 0 } , } & { \mathbf { p } _ { i , l + 1 } = \mathbf { p } _ { i , l - 1 } } & { ( 1 \leq i \leq m ) } \\ { \lambda _ { 0 , j } = \lambda _ { 2 , j } , } & { \lambda _ { m + 1 , j } = \lambda _ { m - 1 , j } } & { ( 1 \leq j \leq l ) ; } & { \lambda _ { i , 2 } = \lambda _ { i , 0 } , } & { \lambda _ { i , l + 1 } = \lambda _ { i , l - 1 } } & { ( 1 \leq i \leq m ) } \end{array}
$$

The discrete divergence operator $\mathrm { D i v } _ { h } : D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } \to U _ { h }$ is computed by using backward differences on $\mathbf { q } = ( \mathbf { q } ^ { 1 } , \mathbf { q } ^ { 2 } ) \in D _ { u } ^ { 1 } \times D _ { u } ^ { 2 }$

$$
( \mathrm { D i v } _ { h } \mathbf { q } ) _ { i , j } = \frac { \mathbf { q } _ { i , j } ^ { 1 } - \mathbf { q } _ { i - 1 , j } ^ { 1 } } { h } + \frac { \mathbf { q } _ { i , j } ^ { 2 } - \mathbf { q } _ { i , j - 1 } ^ { 2 } } { h } .
$$

Accordingly, we define the approximation operator $F _ { h } : H _ { h } \to H _ { h } ^ { \prime }$ , where $H _ { h } = U _ { h } \times$ $( D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } ) \times U _ { h } \times ( D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } ) \times \Lambda _ { h }$ and $H _ { h } ^ { \prime } = U _ { h } \times ( D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } ) \times U _ { h } \times \overset {  } { ( } D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } ) \times U _ { h }$ , and for $\mathbf { y } = ( \mathbf { u } , \mathbf { q } , \mathbf { p } , \mathbf { z } , \lambda ) \in H _ { h }$ , we obtain the nonlinear system

$$
F _ { h } ( \mathbf { y } ) = \left( \begin{array} { c } { - \mu \Delta _ { h } \mathbf { u } - \mathrm { D i v } _ { h } \mathbf { q } + 2 \lambda ( \mathbf { u } - \mathbf { f } ) } \\ { h _ { \gamma } ( D _ { h } \mathbf { u } ) - \mathbf { q } } \\ { - \mu \Delta _ { h } \mathbf { p } - \mathrm { D i v } _ { h } \mathbf { z } + 2 \lambda \mathbf { p } + 2 ( \mathbf { u } - \mathbf { u } ^ { \dagger } ) } \\ { h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ^ { * } D _ { h } \mathbf { p } - \mathbf { z } } \\ { - \beta \Delta _ { h } \lambda + \beta \lambda + ( \mathbf { u } - \mathbf { f } ) \mathbf { p } - \operatorname* { m a x } \left( 0 , - \beta \Delta _ { h } \lambda + ( \mathbf { u } - \mathbf { f } ) \mathbf { p } \right) } \end{array} \right) = 0 .\tag{3.1}
$$

Above, we used the notation uv to represent the grid function $( { \bf u v } ) _ { i j } = { \bf u } _ { i j } { \bf v } _ { i j }$ for all $\mathbf { u } , \mathbf { v } \in$ $\Lambda _ { h }$ or $\mathbf { u } , \mathbf { v } \in D _ { u } ^ { k } \ ( k = 1 , 2 )$ . Hereafter, the notations $\langle \cdot , \cdot \rangle$ and $\| \cdot \|$ stand for the Euclidian product and norm in $\mathbb { R } ^ { n }$ , respectively. Besides, for $\mathbf { q } = ( \mathbf { \dot { q } } ^ { 1 } , \mathbf { q } ^ { 2 } ) , \mathbf { z } = ( \mathbf { z } ^ { 1 } , \mathbf { z } ^ { 2 } ) \in D _ { u } ^ { 1 } \times D _ { u } ^ { 2 }$ , we denote $( { \bf q } , { \bf z } ) _ { D _ { u } ^ { 1 } \times D _ { u } ^ { 2 } } : = \langle { \bf \bar { q } } ^ { 1 } , { \bf z } ^ { \hat { 1 } } \rangle + \langle { \bf \bar { q } } ^ { 2 } , { \bf z } ^ { 2 } \rangle$

3.2. Schwarz domain decomposition methods. The nonlinear system (3.1), arising from the discretization of (2.24), is of large scale nature, involving the solution of three coupled PDEs per each training pair of images. Even for the case of a single training pair, this task cannot be performed on a standard desktop computer. In the case of larger training sets, the problem becomes much harder, not to mention the increasingly high resolution of the images at hand.

To tackle this problem, we consider the application of Schwarz domain decomposition methods for solving the resulting optimality system. Since our aim is to set up a parallel method based on domain decomposition, we focus on additive Schwarz methods. Once the domain is decomposed, the nonlinear optimality system is solved in each subdomain.

It is well-known that the convergence rate of the Schwarz method is dependent on the size of the overlapping area. In order to improve the convergence rate, a modified version of the method was proposed in [14, 25]. To illustrate the main idea, consider the following coupled linear system with an optimality system type structure:

$$
\begin{array} { l l l } { - \Delta u + \eta u = f + \theta p } & { \mathrm { i n } } & { \Omega , } \\ { - \Delta p + \eta p = - ( u - u _ { d } ) } & { \mathrm { i n } } & { \Omega , } \end{array} \qquad \begin{array} { l l l } { \quad } & { \quad } & { u = 0 \quad \mathrm { o n } \quad \partial \Omega , } \\ { \quad } & { \quad } & { p = 0 \quad \mathrm { o n } \quad \partial \Omega , } \end{array}
$$

where $\theta , \eta > 0$ . The so-called optimized Schwarz method (with two subdomains) works as follows: For $k \geq 0$ and $i , j \in \{ 1 , 2 \} , i \neq j$ , solve

$$
\left\{ \begin{array} { l } { - \Delta u _ { i } ^ { k + 1 } + \eta u _ { i } ^ { k + 1 } = f + \mu p _ { i } ^ { k } \quad \mathrm { i n } \quad \Omega _ { i } , } \\ { u _ { i } ^ { k + 1 } \big | _ { \partial \Omega } = 0 , \quad \big ( \alpha _ { i } + \partial _ { \vec { n } } \big ) u _ { i } ^ { k + 1 } \big | _ { \Gamma _ { i } } = \big ( \alpha _ { i } + \partial _ { \vec { n } } \big ) u _ { j } ^ { k } \big | _ { \Gamma _ { i } } , } \\ { - \Delta p _ { i } ^ { k + 1 } + \eta p _ { i } ^ { k + 1 } = - \big ( u _ { i } ^ { k } - u _ { d } \big ) \quad \mathrm { i n } \quad \Omega _ { i } ; } \\ { p _ { i } ^ { k + 1 } \big | _ { \partial \Omega } = 0 , \quad \big ( \alpha _ { i } + \partial _ { \vec { n } } \big ) p _ { i } ^ { k + 1 } \big | _ { \Gamma _ { i } } = \big ( \alpha _ { i } + \partial _ { \vec { n } } \big ) p _ { j } ^ { k } \big | _ { \Gamma _ { i } } , } \end{array} \right.
$$

where the transmission parameters $\alpha _ { 1 } , \alpha _ { 2 }$ are approximated as follows (by zero order approximations)

$$
\alpha _ { 1 } = \sqrt { \eta } , \quad \alpha _ { 2 } = - \sqrt { \eta } .
$$

For further details on the obtention of $\alpha _ { 1 } , \alpha _ { 2 }$ we refer the reader to [14, 25].

In order to obtain the formulas for the transmission parameters of the optimized Schwarz method for our learning problem, we consider the equations for u and $p$ in the optimality system (in strong form) as a coupled system:

$$
\begin{array} { l } { { - \mu \Delta u - \mathrm { D i v } [ h _ { \gamma } ( D u ) ] + 2 \lambda ( u - f ) = 0 , } } \\ { { - \mu \Delta p - \mathrm { D i v } [ h _ { \gamma } ^ { \prime } ( D u ) ^ { * } D p ] + 2 \lambda p + 2 ( u - u ^ { \dagger } ) = 0 . } } \end{array}
$$

By skipping the terms involving the regularizing function $h _ { \gamma }$ and its derivative, we get again the linear coupled system as in [25]. In addition, we consider the gradient equation

$$
- \beta \Delta \lambda + \beta \lambda + ( u - f ) p = 0
$$

for the functional parameter λ. We use the common forms of transmission conditions on $\Gamma _ { 1 } , \Gamma _ { 2 }$ in the optimized Schwarz method as follows

$$
\begin{array} { r l } & { \bigl ( \displaystyle \frac { \partial } { \partial \vec { n } } + S _ { v _ { 1 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } \bigr ) v _ { 1 } ^ { k + 1 } = \bigl ( \displaystyle \frac { \partial } { \partial \vec { n } } + S _ { v _ { 1 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } \bigr ) v _ { 2 } ^ { k } \quad \mathrm { o n } \quad \Gamma _ { 1 } ; } \\ & { \bigl ( \displaystyle \frac { \partial } { \partial \vec { n } } + S _ { v _ { 2 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } \bigr ) v _ { 2 } ^ { k + 1 } = \bigl ( \displaystyle \frac { \partial } { \partial \vec { n } } + S _ { v _ { 2 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } \bigr ) v _ { 1 } ^ { k } \quad \mathrm { o n } \quad \Gamma _ { 2 } , } \end{array}\tag{3.2}
$$

where the transmission parameters are chosen in a similar way as for the coupled system above (see [25]):

$$
\begin{array} { c } { { S _ { u _ { 1 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } = S _ { p _ { 1 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } = \displaystyle { \sqrt { \frac { 2 \lambda _ { 1 } ^ { n } } { \mu } } } , \quad S _ { u _ { 2 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } = S _ { p _ { 2 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } = - \displaystyle { \sqrt { \frac { 2 \lambda _ { 2 } ^ { k } } { \mu } } } , } } \\ { { S _ { \lambda _ { 1 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } = 1 , \quad S _ { \lambda _ { 2 } } ^ { ( u ^ { k } , p ^ { k } , \lambda ^ { k } ) } = - 1 . } } \end{array}
$$

Although this choice is merely heuristic, obtained by dismissing the importance of the nonlinear terms, the experimental results are promissing (see Section 4 below). A further investigation on the choice of the transmission parameters for optimality systems appears to be of significant interest.

3.3. Semismooth Newton method. The optimality system (3.1) has a nonlinear nonsmooth structure. Because of this, a Newton method cannot be directly applied. However, the nonsmooth functions involved, in particular the max operator, have additional properties, which allow to define a generalized Newton step for the solution of the system.

Definition 3.1. Let X, Z be Banach spaces and $D \subset X$ be an open set. The mapping $F : D  Z$ is called Newton differentiable on an open set $U \subset D$ if there exists a mapping $G : U \to { \mathcal { L } } ( X , Z )$ such that

$$
\operatorname* { l i m } _ { h \to 0 } { \frac { \| F ( x + h ) - F ( x ) - G ( x + h ) h \| _ { Z } } { \| h \| _ { X } } } = 0 , \quad h \in X
$$

for every $x \in U$ . G is called generalized derivative of F .

We also refer to [18, 19] for a chain rule for Newton differentiable functions.

Lemma 3.1. Let $F : Y  Z$ be a Newton differentiable operator with generalized derivative $G ; y ^ { * }$ be a solution of equation $F ( y ) = 0$ and $U \subset Y$ an open neighborhood containing $y ^ { \ast }$ If for every $y \in { U } , \| [ G ( y ) ] ^ { - 1 } \| _ { \mathcal { L } ( X , Z ) }$ is bounded, then the Newton iterations

$$
y _ { k + 1 } = y _ { k } - G ^ { - 1 } ( y _ { k } ) F ( y _ { k } )
$$

converge superlinearly to $y ^ { * }$ , provided that $\| y _ { 0 } - y ^ { * } \| _ { X }$ is sufficiently small.

In particular, it has been proved (see, e.g., [19]) that the mapping max $( 0 , \cdot ) : \mathbb { R } ^ { n }  \mathbb { R } ^ { n }$ is Newton differentiable with generalized derivative $G _ { m } : \mathbb { R } ^ { n }  \mathcal { L } ( \mathbb { R } ^ { n } , \mathbb { R } ^ { n } )$ given by

$$
( G _ { m } ( y ) ) _ { i } = { \left\{ \begin{array} { l l } { 1 } & { { \mathrm { i f } } \quad y _ { i } > 0 , } \\ { 0 } & { { \mathrm { i f } } \quad y _ { i } \leq 0 } \end{array} \right. }
$$

The operator $F _ { h }$ in (3.1) is therefore Newton differentiable and its generalized derivative $\mathcal G _ { F } : H _ { h } \mapsto \mathcal L ( H _ { h } , H _ { h } ^ { \prime } )$ is given by

$$
\begin{array} { r } { \left( \begin{array} { c } { ( 2 \lambda { \mathbf { I } } - \mu \Delta _ { h } ) \delta _ { \mathbf { u } } - \mathrm { D i v } _ { h } \delta _ { \mathbf { q } } + 2 ( \mathbf { u } - \mathbf { f } ) \delta _ { \lambda } } \\ { h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) D _ { h } \delta _ { \mathbf { u } } - \delta _ { \mathbf { q } } } \\ { 2 \delta _ { \mathbf { u } } + ( 2 \lambda { \mathbf { I } } - \mu \Delta _ { h } ) \delta _ { \mathbf { p } } - \mathrm { D i v } _ { h } \delta _ { \mathbf { z } } + 2 \mathbf { p } \delta _ { \lambda } } \\ { h _ { \gamma } ^ { \prime \prime } ( D _ { h } \mathbf { u } ) ^ { * } [ D _ { h } \mathbf { p } , D _ { h } \delta _ { \mathbf { u } } ] + h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ^ { * } D _ { h } \delta _ { \mathbf { p } } - \delta _ { \mathbf { z } } } \\ { \mathbf { p } \delta _ { \mathbf { u } } + ( \mathbf { u } - \mathbf { f } ) \delta _ { \mathbf { p } } + \beta ( \mathbf { I } - \Delta _ { h } ) \delta _ { \lambda } - G _ { m } \big ( ( \mathbf { u } - \mathbf { f } ) \mathbf { p } - \beta \Delta _ { h } \lambda \big ) \big ( \mathbf { p } \delta _ { \mathbf { u } } + ( \mathbf { u } - \mathbf { f } ) \delta _ { \mathbf { p } } - \beta \Delta _ { h } \delta _ { \lambda } \big ) } \end{array} \right) } \end{array}\tag{3.3}
$$

where $\delta _ { \mathbf { y } } = ( \delta _ { \mathbf { u } } , \delta _ { \mathbf { q } } , \delta _ { \mathbf { p } } , \delta _ { \mathbf { z } } , \delta _ { \lambda } )$ and I stands for the identify. The semi-smooth Newton step is then given by

$$
\mathcal { G } _ { F _ { h } } ( \mathbf { y } _ { k } ) \delta _ { \mathbf { y } } = - F _ { h } ( \mathbf { y } _ { k } ) , \quad \mathbf { y } _ { k + 1 } = \mathbf { y } _ { k } + \delta _ { \mathbf { y } } ,\tag{3.4}
$$

where $F$ and $\mathcal { G } _ { F _ { h } }$ are defined in (3.1) and (3.3), respectively.

For the convergence analysis, we assume that there exists an optimal solution $( \mathbf { u } ^ { \ast } , \lambda ^ { \ast } ) \in$ $U _ { h } \times \Lambda _ { h }$ , with $\lambda ^ { * } \geq 0$ on $\Omega _ { h }$ The second order condition in Theorem 2.4 ensures that a solution of the first order system is also solution of the optimization problem. However, to consider the convergence of the semi-smooth Newton method, we need the following stronger assumption: There exists $\rho > 0$ such that

$$
2 \| w \| ^ { 2 } + \beta \big ( \| l \| ^ { 2 } + \| D _ { h } l \| ^ { 2 } \big ) + \big \langle h ^ { \prime \prime } ( D _ { h } \mathbf { u } ^ { * } ) [ D _ { h } w ] ^ { 2 } , D _ { h } \mathbf { p } ^ { * } \big \rangle + 4 \big \langle w l , \mathbf { p } ^ { * } \big \rangle \geq \rho \big ( \| l \| ^ { 2 } + \| D _ { h } l \| ^ { 2 } \big ) ,\tag{3.5}
$$

for every pair $( w , l ) \in U _ { h } \times \Lambda _ { h }$ that satisfies

$$
- \mu \Delta _ { h } w - \mathrm { D i v } _ { h } \big ( h _ { \gamma } ^ { \prime } ( D _ { h } { \mathbf u } ^ { * } ) D _ { h } w \big ) + 2 l ( { \mathbf u } ^ { * } - { \mathbf f } ) + 2 \lambda ^ { * } \ w = 0 .
$$

Now we consider the mapping $e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) \in \mathcal { L } ( U _ { h } , U _ { h } ^ { \prime } )$ defined by

$$
\begin{array} { r } { e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) w = - \mu \Delta _ { h } w - \operatorname { D i v } _ { h } \left( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) D _ { h } w \right) + 2 \lambda w , \quad \forall w \in U _ { h } . } \end{array}
$$

From the properties of $h _ { \gamma } ^ { \prime }$ it can be verified that $\langle e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) w , w \rangle \geq \langle ( 2 \lambda \mathbf { I } - \mu \Delta _ { h } ) w , w \rangle , \forall w \in$ $U _ { h }$ and, hence, $e _ { { \bf u } } ( { \bf u } , \lambda )$ is invertible. Moreover, for $\mathbf { u } \in U _ { h }$ and $\lambda \in { \tilde { \mathcal { K } } }$ , there exists $C > 0$ (independent of u and λ) such that for every $\xi \in U _ { h }$ , the equation

$$
e _ { { \bf u } } ( { \bf u } , \lambda ) w = - \mu \Delta _ { h } w - \mathrm { D i v } _ { h } \big ( h _ { \gamma } ^ { \prime } ( D _ { h } { \bf u } ) D _ { h } w \big ) + 2 \lambda w = \xi
$$

has a unique solution $w \in U _ { h }$ which satisfies $\| w \| \leq C \| \xi \|$ . If a pair $( w , l ) \in U _ { h } \times \Lambda _ { h }$ satisfies the equation

$$
e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) w + e _ { \lambda } ( \mathbf { u } , \lambda ) l = - \mu \Delta _ { h } w - \mathrm { D i v } _ { h } \big ( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) D _ { h } w \big ) + 2 \lambda w + 2 ( \mathbf { u } - \mathbf { f } ) l = 0 ,
$$

then $\| w \| \leq C _ { 1 } ( \mathbf { u } , \pmb { \lambda } ) \| l \|$ , where $C _ { 1 } ( { \bf u } , \lambda ) > 0$ is dependent on (u, λ). If we only consider u in a bounded neighborhood of $\mathbf { u } ^ { * }$ , the last estimate yields

$$
\| w \| \leq C _ { 1 } \| l \| ,\tag{3.6}
$$

for some $C _ { 1 } > 0$ and for all $w \in U _ { h } , l \in \Lambda _ { h }$ satisfying $e _ { \mathbf { u } } ( \mathbf { u } , \pmb { \lambda } ) w + e _ { \lambda } ( \mathbf { u } , \pmb { \lambda } ) l = 0$

Theorem 3.1. If condition (3.5) holds, then the semismooth Newton method applied to (3.1), with generalized derivative $\mathcal { G } _ { F _ { h } }$ defined by (3.3), converges locally superlinearly to a solution ${ \bf y } ^ { * } = ( { \bf u } ^ { * } , { \bf q } ^ { * } , { \bf p } ^ { * } , { \bf z } ^ { * } , \lambda ^ { * } )$ , provided that $\| \mathbf { y } _ { 0 } - \mathbf { y } ^ { * } \|$ is sufficiently small.

Proof. At step $k \geq 0$ , we denote $A _ { k } : = \{ x _ { i j } \in \Omega _ { h } : ( \mathbf { u } - \mathbf { f } ) \mathbf { p } - \beta \Delta _ { h } \pmb { \lambda } > 0 \}$ and $I _ { k } : = \Omega _ { h } \backslash A$ $F _ { h } ^ { i }$ are the components on the right-hand side, $i = 1 , . . , 5$ . The $5 ^ { t h }$ equation of the system (3.4) can be expressed as

$$
\left\{ \begin{array} { l l } { \chi _ { A _ { k } } \beta \delta _ { \mathbf { \lambda } } = \chi _ { A _ { k } } F _ { h } ^ { 5 } } \\ { \chi _ { I _ { k } } \big \{ \mathbf { p } \delta _ { \mathbf { u } } + ( \mathbf { u } - \mathbf { f } ) \delta _ { \mathbf { p } } + \beta ( \mathbf { I } - \Delta _ { h } ) \delta _ { \mathbf { \lambda } } \big \} = \chi _ { I _ { k } } F _ { h } ^ { 5 } . } \end{array} \right.
$$

Moreover, since from the $2 ^ { n d }$ and $4 ^ { t h }$ equations we obtain an explicit expresssion for $\delta _ { \mathbf { q } }$ and $\delta _ { \mathbf { z } }$ , respectively, we may write (3.4) in equivalent form as

(3.7a)

$$
( 2 \lambda _ { k } - \mu \Delta _ { h } ) \delta _ { \mathbf { u } } - \mathrm { D i v } _ { h } ~ h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } _ { k } ) [ D _ { h } \delta _ { \mathbf { u } } ] + 2 ( \mathbf { u } _ { k } - \mathbf { f } ) \delta _ { \lambda } = g _ { 1 } ,\tag{3.7b}
$$

$$
2 \delta _ { \mathbf { u } } - \mathrm { D i v } _ { h } \ h _ { \gamma } ^ { \prime \prime } ( D _ { h } \mathbf { u } _ { k } ) ^ { * } [ D _ { h } \mathbf { p } _ { k } , D _ { h } \delta _ { \mathbf { u } } ]
$$

$$
+ \left( 2 \lambda _ { k } - \mu \Delta _ { h } \right) \delta _ { \bf p } - \mathrm { D i v } _ { h } h _ { \gamma } ^ { \prime } ( { \cal D } _ { h } { \bf u } _ { k } ) [ { \cal D } _ { h } \delta _ { \bf p } ] + 2 { \bf p } _ { k } \delta _ { \lambda } = 2 g _ { 2 } ,\tag{3.7c}
$$

$$
\chi _ { I _ { k } } \big \{ \mathbf { p } _ { k } \delta _ { \mathbf { u } } + ( \mathbf { u } _ { k } - \mathbf { f } ) \delta _ { \mathbf { p } } + \beta ( \mathbf { I } - \Delta _ { h } ) \delta _ { \lambda } \big \} = \chi _ { I _ { k } } \beta ( \mathbf { I } - \Delta _ { h } ) g _ { 3 } ,\tag{3.7d}
$$

$$
\chi _ { A _ { k } } \delta _ { \lambda } = g _ { 4 } ,
$$

where $\begin{array} { r } { g _ { 1 } = F _ { h } ^ { 1 } - \mathrm { D i v } _ { h } F _ { h } ^ { 2 } , g _ { 2 } = \frac { 1 } { 2 } ( F _ { h } ^ { 3 } - \mathrm { D i v } _ { h } F _ { h } ^ { 4 } ) , g _ { 3 } = \beta ^ { - 1 } ( { \bf I } - \Delta _ { h } ) ^ { - 1 } F _ { h } ^ { 5 } } \end{array}$ and $g _ { 4 } = - \chi _ { A _ { k } } \lambda _ { k } .$ Next, we show that there exists a neighborhood $V ( \mathbf { u } ^ { * } , \lambda ^ { * } , \mathbf { p } ^ { * } )$ such that with any $( \mathbf { u } , \lambda , \mathbf { p } ) \in$ $V ( \mathbf { u } ^ { * } , \lambda ^ { * } , \mathbf { p } ^ { * } )$ the system (3.4) is solvable for every right-hand side $F _ { h } ^ { i }$ . To show the existence and uniqueness of a solution to (3.7), let us introduce the following auxiliary problem

$$
\begin{array} { l } { \operatorname* { m i n } \mathcal { I } _ { A } ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) = \| \delta _ { \mathbf { u } } - g _ { 2 } \| ^ { 2 } + \beta \| \chi _ { I _ { k } } ( \delta _ { \lambda } - g _ { 3 } ) \| ^ { 2 } + \beta \| \chi _ { I _ { k } } [ D _ { h } ( \delta _ { \lambda } - g _ { 3 } ) ] \| ^ { 2 } } \\ { \displaystyle ~ + \frac { 1 } { 2 } \langle e _ { \mathbf { u } \mathbf { u } } [ \delta _ { \mathbf { u } } ] ^ { 2 } , \mathbf { p } _ { k } \rangle + \langle e _ { \mathbf { u } \lambda } [ \delta _ { \mathbf { u } } , \delta _ { \lambda } ] , \mathbf { p } _ { k } \rangle } \end{array}\tag{3.8}
$$

subject to

$$
\begin{array} { r l } & { e _ { \mathbf { u } } ( \mathbf { u } _ { k } , \lambda _ { k } ) \delta _ { \mathbf { u } } + e _ { \lambda } ( \mathbf { u } _ { k } , \lambda _ { k } ) \delta _ { \lambda } = g _ { 1 } , } \\ & { \chi _ { A } \delta _ { \lambda } = - \chi _ { A } \lambda _ { k } . } \end{array}
$$

It is not difficult to show that (3.7) corresponds to the optimality condition for problem (3.8). Considering the auxiliary Lagrangian

$$
L ( \delta _ { \mathbf { u } } , \delta _ { \lambda } , \delta _ { \mathbf { p } } , \psi ) = \mathcal { I } _ { A } ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) + \langle \psi , \chi _ { A } ( \delta _ { \lambda } - g _ { 4 } ) \rangle + \langle \delta _ { \mathbf { p } } , e _ { \mathbf { u } } ( \mathbf { u } _ { k } , \lambda _ { k } ) \delta _ { \mathbf { u } } + e _ { \lambda } ( \mathbf { u } _ { k } , \lambda _ { k } ) \delta _ { \lambda } - g _ { 1 } \rangle ,
$$

it can be verified that its second derivative is given by

$$
L _ { ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) } ^ { \prime \prime } [ v , l ] ^ { 2 } = 2 \| v \| ^ { 2 } + 2 \beta ( \| l \| ^ { 2 } + \| D _ { h } l \| ^ { 2 } ) + \langle h _ { \gamma } ^ { \prime \prime } ( D _ { h } \mathbf { u } ) ^ { * } [ D _ { h } v ] ^ { 2 } , D _ { h } \mathbf { p } \rangle + 4 \langle \mathbf { p } v , l \rangle .\tag{3.9}
$$

By Lemma 2.1, it follows that $e _ { \mathbf { u u } } ( \mathbf { u } )$ is Lipschitz continuous. Hence, from (3.5) there exists a neighborhood $V ( \mathbf { u } ^ { * } , \lambda ^ { * } , \mathbf { p } ^ { * } )$ and a constant $\rho > 0$ , such that for all $( \mathbf { u } , \lambda , \mathbf { p } ) \in V ( \mathbf { u } ^ { * } , \lambda ^ { * } , \mathbf { p } ^ { * } )$ ,

$$
L _ { ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) } ^ { \prime \prime } [ v , l ] ^ { 2 } \geq \frac { \rho } { 2 } ( \| l \| ^ { 2 } + \| D _ { h } l \| ^ { 2 } ) ,\tag{3.10}
$$

for all $( v , l ) \in U _ { h } \times \Lambda _ { h }$ satisfying $e _ { \mathbf { u } } ( \mathbf { u } , \pmb { \lambda } ) v + e _ { \lambda } ( \mathbf { u } , \pmb { \lambda } ) l = 0$ Therefore, (3.8) is a linear quadratic optimization problem with convex objective function, which implies the solvability of (3.7).

Multiplying equation (3.7b) by $\delta _ { u }$ we get that

$$
\langle h _ { \gamma } ^ { \prime \prime } ( D _ { h } { \mathbf { u } } _ { k } ) ^ { * } [ D _ { h } { \mathbf { p } } _ { k } , D _ { h } \delta _ { \mathbf { u } } ] , \delta _ { \mathbf { u } } \rangle + 2 \| \delta _ { \mathbf { u } } \| ^ { 2 } + 2 \langle { \mathbf { p } } _ { k } \delta _ { \lambda } , \delta _ { \mathbf { u } } \rangle = - \langle e _ { \mathbf { u } } ( { \mathbf { u } } , \lambda ) \delta _ { \mathbf { p } } , \delta _ { \mathbf { u } } \rangle + 2 \langle g _ { 2 } , \delta _ { \mathbf { u } } \rangle .\tag{3.11}
$$

Plugging the last equation in the second order condition (3.10) and using (3.6), we get that

$$
\begin{array} { r } { \frac { \rho } { 2 } \| ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) \| ^ { 2 } \leq 2 \langle \mathbf { p } _ { k } \delta _ { \lambda } , \delta _ { \mathbf { u } } \rangle + 2 \beta \chi _ { I _ { k } } ( \| \delta _ { \lambda } \| ^ { 2 } + \| D _ { h } \delta _ { \lambda } \| ^ { 2 } ) - \langle e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) \delta _ { \mathbf { p } } , \delta _ { \mathbf { u } } \rangle + 2 \langle g _ { 2 } , \delta _ { \mathbf { u } } \rangle . } \end{array}\tag{3.12}
$$

On the other hand, multiplying (3.7c) by $\delta _ { \lambda }$ we get that

$$
\chi _ { I _ { k } } \left( 2 \beta ( \| \delta _ { \lambda } \| ^ { 2 } + \| D _ { h } \delta _ { \lambda } \| ^ { 2 } ) + \langle \mathbf { p } _ { k } \delta _ { \lambda } , \delta _ { \mathbf { u } } \rangle + 2 \langle ( \mathbf { u } _ { k } - \mathbf { f } ) \delta _ { \mathbf { p } } , \delta _ { \lambda } \rangle \right) \leq C \| g _ { 3 } \| _ { I _ { k } } \| \delta _ { \lambda } \| _ { I _ { k } } .\tag{3.13}
$$

Using the latter in (3.12) we then get that

(3.14)

$$
\frac { \rho } { 2 } \| ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) \| ^ { 2 } \leq 2 \chi _ { A _ { k } } \langle \mathbf { p } _ { k } \delta _ { \lambda } , \delta _ { \mathbf { u } } \rangle - 2 \chi _ { I _ { k } } \langle ( \mathbf { u } _ { k } - \mathbf { f } ) \delta _ { \mathbf { p } } , \delta _ { \lambda } \rangle\tag{3.15}
$$

$$
- \left. e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) ^ { T } \delta _ { \mathbf { p } } , \delta _ { \mathbf { u } } \right. + 2 \langle g _ { 2 } , \delta _ { \mathbf { u } } \rangle + C \| g _ { 3 } \| _ { I _ { k } } \| \delta _ { \lambda } \| _ { I _ { k } }\tag{3.16}
$$

$$
\leq 2 \| \mathbf { p } _ { k } \| _ { A _ { k } } \| \delta _ { \mathbf { u } } \| \| g _ { 4 } \| + 2 \| g _ { 2 } \| \| \delta _ { \mathbf { u } } \| + C \| g _ { 3 } \| _ { I _ { k } } \| \delta _ { \boldsymbol { \lambda } } \| _ { I _ { k } }\tag{3.17}
$$

$$
- \mathbf { \nabla } \langle \delta _ { \mathbf { p } } , e _ { \mathbf { u } } ( \mathbf { u } , \lambda ) \delta _ { \mathbf { u } } + 2 ( \mathbf { u } _ { k } - \mathbf { f } ) \delta _ { \lambda } \rangle + 2 \chi _ { A _ { k } } \langle ( \mathbf { u } _ { k } - \mathbf { f } ) \delta _ { \mathbf { p } } , \delta _ { \lambda } \rangle ,
$$

where we used the bound $\| \delta _ { \lambda } \| _ { A _ { k } } \leq \| g _ { 4 } \|$ obtained from equation (3.7d). Since $e _ { \lambda } ( { \bf u } , \lambda ) \delta _ { \lambda } =$ $2 ( { \mathbf { u } } _ { k } - { \mathbf { f } } ) \delta _ { \lambda }$ we obtain from equation (3.7a) that

$$
\begin{array} { r l } & { \frac { \rho } { 2 } \| ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) \| ^ { 2 } \leq 2 \left( \| \mathbf { p } _ { k } \| _ { A _ { k } } \| g _ { 4 } \| + \| g _ { 2 } \| \right) \| \delta _ { \mathbf { u } } \| } \\ & { \qquad + C \| g _ { 3 } \| \| \delta _ { \lambda } \| + \| g _ { 1 } \| \| \delta _ { \mathbf { p } } \| + 2 \| \mathbf { u } _ { k } - \mathbf { f } \| \| g _ { 4 } \| \| \delta _ { \mathbf { p } } \| . } \end{array}\tag{3.18}
$$

From the uniform invertibility of $e _ { { \bf u } } ( { \bf u } , \lambda )$ and equation (3.7b) we get that

$$
\left\| { \delta _ { \mathbf { p } } } \right\| \leq K \left( \left\| { \bf p } _ { k } \right\| \left\| { \delta _ { \lambda } } \right\| + \left\| { \delta _ { \mathbf { u } } } \right\| + \left\| { g _ { 2 } } \right\| + \left\| { D _ { h } } { \bf u } _ { k } \right\| \left\| { D _ { h } } { \bf p } _ { k } \right\| \left\| { D _ { h } } { \delta _ { \mathbf { u } } } \right\| \right) .\tag{3.19}
$$

Using Young’s inequality for the term $\| g _ { 2 } \| \| \delta _ { \mathbf { u } } \|$ we get that

$$
\| g _ { 2 } \| \| \delta _ { \mathbf { u } } \| \leq C \| g _ { 2 } \| ^ { 2 } + \frac { \rho } { 1 6 } \| ( \delta _ { \mathbf { u } } , \delta _ { \mathbf { \lambda } } ) \| ^ { 2 } .\tag{3.20}
$$

A similar bound is obtained for the terms $\| g _ { 4 } \| \| \delta _ { \mathbf { u } } \|$ and $\| g _ { 3 } \| \| \delta _ { \lambda } \|$ . For the term $\| \delta _ { \mathbf { p } }$ kkg1k we get that

$$
\lVert \delta _ { \mathbf { p } } \rVert \lVert g _ { 1 } \rVert \leq K \lVert g _ { 1 } \rVert ^ { 2 } + \tilde { K } \lVert g _ { 2 } \rVert ^ { 2 } + \frac { \rho } { 1 6 } \lVert ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) \rVert ^ { 2 } .\tag{3.21}
$$

Altogether we obtain that

$$
\| ( \delta _ { \mathbf { u } } , \delta _ { \lambda } ) \| ^ { 2 } \leq C \left( \| g _ { 1 } \| ^ { 2 } + \| g _ { 2 } \| ^ { 2 } + \| g _ { 3 } \| ^ { 2 } + \| g _ { 4 } \| ^ { 2 } \right) ,\tag{3.22}
$$

which implies the result.

3.4. Globalization. The semismooth Newton method (3.4) typically exhibits a very small convergence neighbourhood for high values of $\gamma .$ . In order to globalize the semismooth Newton method, instead of using a line-search strategy, we consider a modified Jacobi matrix in each iteration. The main idea consists in reinforcing feasibility of the dual quantities (with suitable projections) in the building of the Jacobian and, in that manner, obtain a global convergent behaviour of the resulting algorithm.

To describe the modification, let us first introduce the following notation:

$$
\begin{array} { l } { { \displaystyle P _ { 1 } ( { \bf u } ) = \frac { 2 \gamma - 1 } { 4 \gamma } + \frac { \gamma \vert D _ { h } { \bf u } \vert } { 2 } - \frac { \gamma } { 2 } t _ { 1 } ( { \bf u } ) t _ { 2 } ( { \bf u } ) + \frac { \gamma ^ { 3 } } { 2 } t _ { 1 } ^ { 2 } ( { \bf u } ) t _ { 2 } ^ { 2 } ( { \bf u } ) } , } \\ { { \displaystyle P _ { 2 } ( { \bf u } ) = \frac { \gamma } { 2 } - \frac { \gamma ^ { 2 } } { 2 } \big [ t _ { 1 } ( { \bf u } ) + t _ { 2 } ( { \bf u } ) \big ] + \gamma ^ { 3 } \big [ t _ { 1 } ( { \bf u } ) + t _ { 2 } ( { \bf u } ) \big ] t _ { 1 } ( { \bf u } ) t _ { 2 } ( { \bf u } ) } . } \end{array}
$$

The proposed building process is based on the properties of the stationary point we look for. Indeed, at the solution $\mathbf { y } ^ { * }$ , we know the following:

• On $\begin{array} { r } { \mathcal { A } _ { \gamma } \colon ~ q = h _ { \gamma } ( D _ { h } \mathbf { u } ^ { * } ) = \frac { D _ { h } { \mathbf { u } } ^ { * } } { | D _ { h } \mathbf { u } ^ { * } | } } \end{array}$ . On the other hand, $\begin{array} { r } { h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ^ { * } D _ { h } \mathbf { z } \ = \ \frac { D _ { h } \mathbf { z } } { | D _ { h } \mathbf { u } | } } \end{array}$ $\frac { \langle D _ { h } \mathbf u , D _ { h } \mathbf z \rangle } { | D _ { h } \mathbf u | ^ { 2 } } \frac { D _ { h } \mathbf u } { | D _ { h } \mathbf u | }$ . Since $\begin{array} { r } { \left| \frac { D _ { h } \mathbf { u } ^ { * } } { \left| D _ { h } \mathbf { u } ^ { * } \right| } \right| \leq 1 } \end{array}$ , by projecting onto the feasible set, we have an approximation of $h _ { \gamma } ^ { \prime } ( \dot { D _ { h } } \mathbf u ) D _ { h }$ on $\mathcal { A } _ { \gamma }$ :

$$
( h _ { \gamma } ^ { \prime } ( D _ { h } { \mathbf u } ) ) ^ { \dagger } D _ { h } : = \frac { D _ { h } } { | D _ { h } { \mathbf u } | } - \frac { \langle D _ { h } { \mathbf u } , D _ { h } \rangle } { | D _ { h } { \mathbf u } | ^ { 2 } } \frac { \mathbf q } { \operatorname* { m a x } \{ 1 , | \mathbf q | \} } .
$$

$$
\begin{array} { r } { \bullet \mathrm { ~ O n ~ } \mathcal { S } _ { \gamma } \colon \mathbf { q } = h _ { \gamma } ( D _ { h } \mathbf { u } ^ { * } ) = P _ { 1 } ( \mathbf { u } ^ { * } ) \frac { D _ { h } \mathbf { u } ^ { * } } { | D _ { h } \mathbf { u } ^ { * } | } , 1 - \frac { 1 } { 2 \gamma } \leq P _ { 1 } ( \mathbf { u } ) \leq 1 \mathrm { ~ a n d ~ } } \end{array}
$$

$$
\begin{array} { r l r } & { } & { h _ { \gamma } ^ { \prime } ( D _ { h } { \bf u } ) ^ { * } D _ { h } { \bf z } = P _ { 1 } ( { \bf u } ) \bigg ( \displaystyle \frac { D _ { h } { \bf z } } { | D _ { h } { \bf u } | } - \frac { \langle D _ { h } { \bf u } , D _ { h } { \bf z } \rangle } { | D _ { h } { \bf u } | ^ { 3 } } D _ { h } { \bf u } \bigg ) + P _ { 2 } ( { u } ) \displaystyle \frac { \langle D _ { h } { \bf u } , D _ { h } { \bf z } \rangle } { | D _ { h } { \bf u } | ^ { 2 } } D _ { h } { \bf u } } \\ & { } & { = \bigg ( \displaystyle \frac { \langle D _ { h } { \bf z } D { \bf u } ^ { T } \rangle } { | D _ { h } { \bf u } | ^ { 2 } } - \frac { \langle D _ { h } { \bf u } , D _ { h } { \bf z } \rangle } { | D _ { h } { \bf u } | ^ { 2 } } \bigg ) P _ { 1 } ( { \bf u } ) \frac { D _ { h } { \bf u } } { | D _ { h } { \bf u } | } + P _ { 2 } ( { \bf u } ) \frac { \langle D _ { h } { \bf u } , D _ { h } { \bf z } \rangle } { | D _ { h } { \bf u } | ^ { 2 } } D _ { h } { \bf u } . } \end{array}
$$

Hence, similar to the above consideration, we obtain:

$$
( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ) ^ { \dagger } D _ { h } : = \left\{ \frac { ( D _ { h } \mathbf { z } D \mathbf { u } ^ { T } ) } { | D _ { h } \mathbf { u } | ^ { 2 } } + \left[ \frac { P _ { 2 } ( \mathbf { u } ) } { P _ { 1 } ( \mathbf { u } ) } - \frac { 1 } { | D _ { h } \mathbf { u } | } \right] \frac { \langle D _ { h } \mathbf { u } , D _ { h } \rangle } { | D _ { h } \mathbf { u } | } \right\} \frac { \mathbf { q } } { \operatorname* { m a x } \{ 1 , | \mathbf { q } | \} } .
$$

By replacing $\left( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) \right)$ by $( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ) ^ { \dagger }$ , we get a modified generalized derivative of $F _ { h }$ :

(3.23) $\mathcal { G } _ { F _ { h } } ^ { \dagger } ( \mathbf { y } ) ( \delta _ { \mathbf { u } } , \delta _ { \mathbf { q } } , \delta _ { \mathbf { p } } , \delta _ { \mathbf { z } } , \delta _ { \lambda } ) ^ { T } =$

$$
\begin{array} { r } { \left( \begin{array} { c } { ( 2 \lambda { \mathbf { I } } - \mu \Delta _ { h } ) \delta _ { \mathbf { u } } - \mathrm { D i v } _ { h } \delta _ { \mathbf { q } } + 2 ( \mathbf { u } - \mathbf { f } ) \delta _ { \lambda } } \\ { ( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ) ^ { \dagger } \delta _ { \mathbf { u } } - \delta _ { \mathbf { q } } } \\ { 2 \delta _ { \mathbf { u } } + ( 2 \lambda { \mathbf { I } } - \mu \Delta _ { h } ) \delta _ { \mathbf { p } } - \mathrm { D i v } _ { h } \delta _ { \mathbf { z } } + 2 p \delta _ { \lambda } } \\ { \left( h _ { \gamma } ^ { \prime \prime } ( D _ { h } \mathbf { u } ) ^ { \ast } [ D _ { h } \mathbf { p } , D _ { h } \delta _ { \mathbf { u } } ] + ( h _ { \gamma } ^ { \prime } ( D _ { h } \mathbf { u } ) ) ^ { \dagger } \delta _ { \mathbf { p } } - \delta _ { \mathbf { z } } \right. } \\ { \left. p \delta _ { \mathbf { u } } + ( \mathbf { u } - \mathbf { f } ) \delta _ { \mathbf { p } } + \beta ( { \mathbf { I } } - \Delta _ { h } ) \delta _ { \lambda } - G _ { m } \left( ( \mathbf { u } - \mathbf { f } ) p - \beta \Delta _ { h } \lambda \right) \left( p \delta _ { \mathbf { u } } + ( \mathbf { u } - \mathbf { f } ) \delta _ { \mathbf { p } } - \beta \Delta _ { h } \delta _ { \lambda } \right) \right) } \end{array} \right) } \end{array}
$$

and the corresponding modified iteration for solving of $F _ { h } ( \mathbf { y } ) = 0$ with $F _ { h }$ in (3.1):

$$
\mathcal { G } _ { F _ { h } } ^ { \dagger } ( { \bf y } _ { k } ) \big ( { \bf y } _ { k + 1 } - { \bf y } _ { k } \big ) = - F _ { h } ( { \bf y } _ { k } ) .\tag{3.24}
$$

## 4. Computational experiments

All schemes developed previously were implemented in MATLAB and run in a HP Blade multiprocessor system. The overall used algorithm is given through the following steps:

Algorithm 4.1 (Domain Decomposition-Semismooth Newton Algorithm).

0. Initialize ${ \bf y } _ { 0 } = ( { \bf u } _ { 0 } , { \bf q } _ { 0 } , { \bf p } _ { 0 } , { \bf z } _ { 0 } , \lambda _ { 0 } ) ^ { T }$ , choose the number of subdomains M, the number of intersecting pixels L and set $k = 0$

1. In each subdomain $j \in \{ 1 , \dots , M \}$ , solve iteratively (3.24):

$$
\mathcal { G } _ { F _ { h } } ^ { \dagger } ( \mathbf { y } _ { k } ^ { j } ) \delta _ { \mathbf { y } } ^ { j } = - F _ { h } ( \mathbf { y } _ { k } ^ { j } ) ,
$$

until $\| \delta _ { \mathbf { y } } ^ { j } \| \leq t o l$ , and update $\mathbf { y } _ { k + 1 } ^ { j } = \mathbf { y } _ { k } ^ { j } + \delta _ { \mathbf { y } } ^ { j }$

2. Merge the subdomain solutions $\mathbf { y } _ { k + 1 } ^ { j }$ into one solution $\mathbf { y } _ { k + 1 }$ on the whole image domain.

3. Stop if the domain-decomposition stopping criteria is satisfied. Otherwise, update $k \gets k + 1$ and go to 1.

Since the computations in each subdomain are independent from each other, these may run simultaneously in parallel processors. We implemented a standard for-loop for iteration k of the domain decomposition method and, within each k, a parallel MATLAB parfor-loop for computing the solution on each subdomain.

For the numerical experimentation we introduce some notation and several quantities of interest, which are described next:

L Number of overlapping pixels between 2 neighboring subdomains

$M _ { N o n D D C }$ Semismooth Newton method on the whole domain Ω

$M _ { o r g D D C }$ Original Schwarz-Semismooth Newton method

$M _ { o p t D D C }$ Optimized Schwarz-Semismooth Newton method $\begin{array} { r l r l } { e r _ { \lambda } } & { { } } & { \| \lambda _ { D D } - \lambda \| } \end{array}$ , where $\lambda _ { D D }$ is obtained by $M _ { o r g D D C }$ or $M _ { o p t D D C }$ , and λ by $M _ { N o n D D C }$ $e r _ { u } \qquad \left\| \mathbf { u } _ { D D } - \mathbf { u } \right\|$ , where $\mathbf { u } _ { D D }$ is obtained by $M _ { o r g D D C }$ or $M _ { o p t D D C }$ , and u by $M _ { N o n D D C }$ $k _ { \mathrm { m a x } }$ Maximum number of subdomain SSN-iterations in all DD iterations

SSNR $\begin{array} { r } { \sum _ { i } \| F _ { h } ^ { i } ( \mathbf { y } _ { k _ { \operatorname* { m a x } } } ) \| } \end{array}$ on $\Omega _ { i } \subset \Omega$

$T _ { p }$ Performing time (in seconds).

We also use the structural similarity measure (SSIM) (see [31]) to compare the obtained images with the original one.

4.1. Uniform Gaussian noise. In this first experiment, we consider the denoising problem with brain scan images. The first set consists of images of $2 5 6 \times 2 5 6$ pixels and Gaussian noise with zero mean and variance $\sigma = 0 . 0 0 7 5$ . The original and noisy images are shown in Figure 4.1. The domain decomposition-semismooth Newton algorithms run with the parameter values $\gamma = 5 0 , \mu = 1 0 ^ { - 1 3 } , \beta = 1 0 ^ { - 9 }$ and $h = 0 . 0 1$ The results are shown in Figure 4.2. From the surface representation of $\lambda ,$ we can observe that λ is continuous and its shape is related to the one of the original image. In particular, the regularization is stronger in homogeneous regions in the image, and weaker where the image intensity undergoes variations on a smaller scale.

![](images/48f3f62278ddcc2c351a0f8a3769033479911a9954a1f925528fb4f83b4976fc.jpg)

![](images/309fbb949f7bfffa6f0bd3c8522183dd896fb949afcca7a699f7dbce8cbf06c1.jpg)  
Figure 4.1. The first experiment: Original (left) and noisy (right) images.

In Table 4.1 the performance of the different methods is compared. For all of them, only the first 2 domain decomposition iterations were considered. The total number of SSN iterations differ at most by one. The impact of the domain decomposition method becomes clear when comparing the computing times of the methods, corresponding to one, two and four subdomains. The computing time is significantly reduced. The effect of the optimized transmission conditions can be realized when comparing the gap between

![](images/13da3a55be9e2e184bef20ecfebb051adea63bf4d54263981e8a213630cfb4b8.jpg)

![](images/f4b93650c73451f15c950a2b765f2424f218cd873c14cb73a0eb1dbffffa0354.jpg)

![](images/85803ead10b0afd792e7305d4cfbbc14609c2352eabafeb3bb930a70abadc715.jpg)

![](images/e5b7df257b4bf2bc6c6f7d51ec5bbe3d3558e079609884d2417742a65b6805d2.jpg)

![](images/c3afb3423032c1f9b5bf20e16299205ae7503728d535f6315c9b553c630a4e85.jpg)

![](images/28fc3dce4af6e5b67d279ba560000ec9111f5cde4379ab9fd22669164363197a.jpg)

![](images/ff16da3e128935d4ef0102a3d555abaeefed79b6a3539904e0b513439f5a1ec1.jpg)

![](images/82a12e4318fa446e437a499c9a3f9a1a7600df9095dd1cc90f7fa3876512a595.jpg)

![](images/fde560570a09747cb000590ff5a9772fd69d68efae332172189691dd5506cfc6.jpg)  
Figure 4.2. Using the training set in Figure 4.1 the optimally denoised images are shown (left), surface plots of λ (center) and images of λ (right). The first row corresponds to the result achieved without domain decomposition $M _ { N o n D D C } ;$ the second and third row correspond to the results using domain decomposition (2 iterations) without $( M _ { o r g D D C } )$ and with $( M _ { o p t D D C } )$ optimized transmission condition, respectively. Here we used 2 subdomains with an overlap of L = 40 pixels.

subdomains, which is much lower in the case of optimized transmission conditions $( M _ { o p t D D C } )$ than in the standard Schwarz method $( M _ { o r g D D C } )$ .
<table><tr><td rowspan=2 colspan=1>Method</td><td rowspan=2 colspan=1> $k _ { \mathrm { m a x } }$ </td><td rowspan=1 colspan=4> $L = 2 0$ </td><td rowspan=1 colspan=4> $\overline { { L = 4 0 } }$ </td></tr><tr><td rowspan=1 colspan=1>(1)</td><td rowspan=1 colspan=1>②</td><td rowspan=1 colspan=1>③</td><td rowspan=1 colspan=1>（4</td><td rowspan=1 colspan=1>(1)</td><td rowspan=1 colspan=1>(2）</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>(4</td></tr><tr><td rowspan=1 colspan=1> $M _ { N o n D D C }$ </td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=8> $\overbrace { S S I M } ^ { } = 0 . 8 9 4$   $\overline { { T _ { p } = 8 3 . 7 1 } }$ </td></tr><tr><td rowspan=2 colspan=1> $M _ { o r g D D C }$ </td><td rowspan=1 colspan=1>(a)11</td><td rowspan=1 colspan=1>0.851</td><td rowspan=1 colspan=1>5.3</td><td rowspan=1 colspan=1>2.71</td><td rowspan=1 colspan=1>28.11</td><td rowspan=1 colspan=1>0.861</td><td rowspan=1 colspan=1>3.1</td><td rowspan=1 colspan=1>1.76</td><td rowspan=1 colspan=1>38.01</td></tr><tr><td rowspan=1 colspan=1>(b)11</td><td rowspan=1 colspan=1>0.853</td><td rowspan=1 colspan=1>5.9</td><td rowspan=1 colspan=1>3.60</td><td rowspan=1 colspan=1>10.09</td><td rowspan=1 colspan=1>0.858</td><td rowspan=1 colspan=1>3.7</td><td rowspan=1 colspan=1>2.05</td><td rowspan=1 colspan=1>19.99</td></tr><tr><td rowspan=2 colspan=1> $M _ { o p t D D C }$ </td><td rowspan=1 colspan=1>(a)11</td><td rowspan=1 colspan=1>0.869</td><td rowspan=1 colspan=1>3.2</td><td rowspan=1 colspan=1>0.99</td><td rowspan=1 colspan=1>29.85</td><td rowspan=1 colspan=1>0.881</td><td rowspan=1 colspan=1>1.9</td><td rowspan=1 colspan=1>1.01</td><td rowspan=1 colspan=1>39.92</td></tr><tr><td rowspan=1 colspan=1>(b）10</td><td rowspan=1 colspan=1>0.865</td><td rowspan=1 colspan=1>3.6</td><td rowspan=1 colspan=1>1.22</td><td rowspan=1 colspan=1>11.03</td><td rowspan=1 colspan=1>0.877</td><td rowspan=1 colspan=1>2.3</td><td rowspan=1 colspan=1>1.09</td><td rowspan=1 colspan=1>23.81</td></tr></table>

Table 4.1. Numerical results for the first experiment after one domain decomposition iterations. Rows (a): 2 subdomains; (b): 4 subdomains. Columns (1): SSIM ; (2): $e r _ { u } \ ( \times 1 0 ^ { - 3 } )$ ; (3): erλ; (4): $T _ { p } .$

4.2. Non-uniform Gaussian noise. For this experiment we consider input images of size $5 1 2 \times 5 1 2$ , with a Gaussian noise of $\sigma = 0 . 0 1 4$ on the whole domain and an additional Gaussian noise component of $\sigma = 0 . 0 1 6$ on some areas which are marked in red (see Figure 4.3). The parameter values used are µ = 0, β = 10−10, γ = 100 and $h = 0 . 0 0 2$ . The shape of λ is shown in Figure 4.4.

![](images/4f61af3b3c58818c403505f7877afc775dae00a155f22f35861644de52a31dc1.jpg)

![](images/c83d8b01c6c370a881fcf06e6623cdf8b80e45be68266e01b8e030981b44ea33.jpg)

Figure 4.3. The input images for the non-uniform noise experiment: original (left) and noisy (right) images.  
![](images/67b071f85191e6403705b14306117fd053e5b3bd8a1d54a14beb1918d41a63c6.jpg)

![](images/c9f8c9878f570297134aa6894e29dccab519788ed0909b644317d178cf4e0d38.jpg)  
Figure 4.4. Denoised image (left) and image of λ (right).

The semismooth Newton method, on the whole domain, takes $k _ { \operatorname* { m a x } } = 1 4$ iterations and $T _ { p } = 1 3 9 8 . 1 ( s )$ to converge. The denoised image has an $S S I M = 0 . 7 9 1$ . Meanwhile, one iteration of $M _ { o r g D D C }$ with $L = 3 0$ takes $k _ { \operatorname* { m a x } } = 1 5$ iterations and $T _ { p } = 4 1 1 . 7 ( s )$ to converge, and yields $S S I \bar { M } = 0 . 7 6 9$ . The error with respect to λ is given by $e r _ { \lambda } = 0 . 9 7$ . With the same value $L = 3 0$ , the $M _ { o p t D D C }$ stops after $k _ { \operatorname* { m a x } } = 1 5$ and ${ T _ { p } } = 4 3 3 . 9 ( s )$ . The similarity measure is $S S I M = 0 . 7 8 5$ and the error with respect to λ is given by $e r _ { \lambda } = 0 . 5 1$ . The corresponding images for all three methods are given in Figures 4.4, 4.5 and 4.6, respectively.

From Figures 4.4, 4.5 and 4.6 we can observe that the areas with higher noise level result in smaller pointwise values of λ. Moreover, from the tabulated results, one can realize that, in order to get good results for $M _ { o r g D C C }$ , a sufficiently large value of L is required. This has of course an increasing effect in the total computing time.

![](images/7bc86f0f7a63346222a6a3f751c6e987e2e72f2e6ab91707d1f32ca566b28c0c.jpg)

![](images/d3d4664fb5a9c55d9f70d315b8c9d4758241730d82f7b5daf8a8feb4aaef9291.jpg)  
Figure 4.5. $M _ { o r g D D C }$ with $L = 3 0 \colon$ Denoised image (left) and λ (right).

![](images/6fcabd432c76e2f46b91a6be2143efbcd84f93202c67f45a29fb03da2ea1b665.jpg)

![](images/5710132618869a453079faa27d1c6093e46c2d04223088447c68ee421a52ebcb.jpg)  
Figure 4.6. $M _ { o p t D D C }$ with $L = 3 0 \colon$ Denoised image (left) and λ (right).

4.3. Large training set. As can be seen in the experiments with one training image, the spatially adapted λ does not only capture inhomogeneities in the noise, but also adapts to the scale of structures in the underlying image. Learning one fixed parameter, therefore, for more than one image seems counterintuitive since these local adaptions will change in each image. In the following experiment we argue, however, that if the training set features images with sufficiently similar content as well as with similar and heterogenous noise properties, as might be the case for MRI scans of brains, then the learned, spatially-adapted λ still outperforms a learned λ that is constant. To verify this, we compute the optimal functional parameter λ from a training set of 10 pairs $( u _ { j } ^ { \dag } , f _ { j } ) , j = 1 , \dotsc , 1 0$ . The images (of size $2 5 6 \times 2 5 6 )$ were taken from the OASIS online database. A Gaussian noise with $\sigma = 0 . 0 2 5$ was distributed on the images, and in the areas marked by red, additional noise with $\sigma = 0 . 1$ was imposed (to all noisy images at the same location).

The parameter values used for this experiment were $\gamma = 5 0 , \mu = 1 0 ^ { - 1 5 } , \beta = 1 0 ^ { - 1 2 }$ and $h = 1 / 2 5 6$ We utilized the optimized Schwarz method $M _ { o p t D D C }$ , with overlapping size $L = 5$ , and stop after two iterates. A total amount of 24 subdomains were considered and the computations were carried out in parallel. The semismooth Newton method, within each step of $M _ { o p t D D C }$ , stops whenever $e r r < 0 . 0 1$ . The results are shown in Figure 4.7.

The performance of the overall algorithm for the cases of 4 and 24 subdomains is registered in Table 4.2. It becomes clear from the data, that there is a significant decrease in the total computing time, when an increasing number of subdomains is considered. This, on the other hand, does not significantly affect the quality of the obtained image, measured by SSIM. We denote $\begin{array} { r } { A V G _ { G a p _ { \lambda } } : = \frac { 1 } { 1 0 } \displaystyle \sum _ { i = j } ^ { 1 0 } \| \lambda _ { j } ^ { m } - \lambda _ { j } ^ { n } \| _ { \Omega _ { m } \cap \Omega _ { n } } , j = 1 , \dots , 1 0 , \lambda _ { j } ^ { l } = \lambda _ { j } \big | _ { \Omega _ { l } \cap \Omega _ { n } } \mathrm { , } } \end{array}$ and $\Omega _ { m } , \Omega _ { n }$ are subdomains.

![](images/310f9923d3bdadbf327392ea01276997d4f149bc84c83245bdd15714d37e41e5.jpg)

Figure 4.7. Results of learning the spatial parameter λ for a training set $( u _ { k } ^ { \dagger } , f _ { k } )$ : (a) Original images, (b) Noisy images, (c) Denoised images with $M _ { o p t D D C }$ (24 subdomains).  
![](images/1124c208f54017664487cefed4199aea8da7e6766b98fe97bf16c20820a91830.jpg)  
Figure 4.8. Optimal parameter λ for the experiment in Figure 4.7 after 2 Schwarz iterations.

<table><tr><td rowspan=1 colspan=1>#2i</td><td rowspan=1 colspan=1> $\overline { { k _ { \mathrm { m a x } } } }$ </td><td rowspan=1 colspan=1> $\overline { { T _ { p } } }$ </td><td rowspan=1 colspan=1> $\overline { { S S I M _ { \mathrm { m i n } } } }$ </td><td rowspan=1 colspan=1> $\overline { { S S I M _ { \mathrm { m a x } } } }$ </td><td rowspan=1 colspan=1> $\overline { { S S I M _ { a v g } } }$ </td><td rowspan=1 colspan=1> $\overline { { A V G _ { G a p _ { \lambda } } } }$ </td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>17</td><td rowspan=1 colspan=1>2098.42</td><td rowspan=1 colspan=1>0.826</td><td rowspan=1 colspan=1>0.878</td><td rowspan=1 colspan=1>0.856</td><td rowspan=1 colspan=1>3.072</td></tr><tr><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>14</td><td rowspan=1 colspan=1>179.01</td><td rowspan=1 colspan=1>0.821</td><td rowspan=1 colspan=1>0.883</td><td rowspan=1 colspan=1>0.863</td><td rowspan=1 colspan=1>2.785</td></tr></table>

Table 4.2. Numerical results for $M _ { o p t D D C }$ $S S I M _ { \operatorname* { m i n } }$ ， $S S I M _ { \mathrm { m a x } }$ , $S S I M _ { a v g } \mathrm { : }$ min, max and average SSIM of the optimal subdomain images with respect to $u _ { j } ^ { \dag }$ $j = 1 \ldots 1 0$

4.4. Performance compared to other spatially-dependent approaches. In the last experiment we compare the results of our optimal learning approach with the ones obtained with the spatially adapted total variation method (SA-TV) proposed in [10]. For the comparison, we apply the optimal spatially-dependent parameter computed in the previous experiment (see Figure 4.8) to a different brain scan, not included in the training set.

The chosen parameters for SA-TV are $\mu = 1 e - 6 , \beta = 1 0 ^ { - 3 } , \lambda _ { 0 } = 2 , 5 , w = 1 1$ and $z = 2$ We use the stopping rule as in [10], i.e., $\| u _ { k } - f \| \leq \sigma$ We should remark that the obtained results are very sensitive with respect to the choice of the algorithmic parameters. A lot of trial and error has to be carried out to get proper parameters. This time-consuming preprocessing step should also been taken into account when judging the overall SA-TV performance.

![](images/336f6dac4dc6f9c081aee516c1461a51ae3830b34b9236a6e2d2e6ec29feebcf.jpg)

![](images/f52f9d0b44a5b1ae6546b3274adfdf2fbc90a32f15555dc4b9330b6255ae0250.jpg)

![](images/28be031f4b3a3254af816c6549aaf5c7fabc2eae180734a7c0c626f613b501af.jpg)  
(c)

(b)  
![](images/6496dbf5628c40da80a0fe28a42eec5b2a16f1c2de2217021640617a98c235fc.jpg)  
(d)  
Figure 4.9. Comparison of SA-TV and the optimal learning approach: (a) Original image, (b) Noisy image, (c) Denoised image with SA-TV, (d) Denoised image with learned λ

We compare our optimal learning method with SA-TV by means of two well-known quality measures: the peak signal-to-noise ratio (PSNR) and the structural similarity measure (SSIM). The results of the two approaches are reported in Table 4.3, where it can be observed that our approach outperforms SA-TV for the tested image, with respect to both quality measures.

<table><tr><td rowspan=1 colspan=1>Method</td><td rowspan=1 colspan=1>PSNR</td><td rowspan=1 colspan=1>SSIM</td></tr><tr><td rowspan=1 colspan=1>SA-TV</td><td rowspan=1 colspan=1>25.31</td><td rowspan=1 colspan=1>0.799</td></tr><tr><td rowspan=1 colspan=1>Learning</td><td rowspan=1 colspan=1>27.51</td><td rowspan=1 colspan=1>0.822</td></tr></table>

Table 4.3. Comparison of our optimal learning approach and SA-TV for the brain scan image with non-uniform gaussian noise

## 5. Appendix

Proof of Lemma 2.1. For $z , \xi , \tau \in \mathbb { R } ^ { 2 }$ , by setting $\begin{array} { r } { t _ { 1 } ^ { z } = \frac { \gamma } { 2 } \big ( \gamma | z | - 1 + \frac { 1 } { 2 \gamma } \big ) , t _ { 2 } ^ { z } = \gamma | z | - 1 - \frac { 3 } { 2 \gamma } . } \end{array}$

$$
\chi _ { 4 z } = \left\{ \begin{array} { l l } { { 1 } } & { { \mathrm { i f } \quad \gamma | z | \geq b } } \\ { { 0 } } & { { \mathrm { o t h e r w i s e } } } \end{array} \right. ; \chi _ { S _ { z } } = \left\{ \begin{array} { l l } { { 1 } } & { { \mathrm { i f } \quad a \leq \gamma | z | < b } } \\ { { 0 } } & { { \mathrm { o t h e r w i s e } } } \end{array} \right. \mathrm { a n d } \quad \chi _ { T _ { z } } = \left\{ \begin{array} { l l } { { 1 } } & { { \mathrm { i f } \quad \gamma | z | < a } } \\ { { 0 } } & { { \mathrm { o t h e r w i s e } } } \end{array} \right.
$$

we get

$$
\begin{array} { r l } & { h _ { \gamma } ^ { \prime } ( z ) [ \xi ] = \chi _ { \mathcal { A } _ { z } } \left[ \displaystyle \frac { \xi } { | z | } - \displaystyle \frac { \langle z , \xi \rangle } { | z | ^ { 3 } } z \right] + \chi _ { \mathcal { S } _ { z } } \left\{ \displaystyle \frac { \gamma } { 2 } \xi + \gamma ^ { 2 } \big ( \gamma | z | - 1 \big ) \left( 2 \gamma ^ { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } - 1 \right) \displaystyle \frac { \langle z , \xi \rangle } { | z | ^ { 2 } } z \right. } \\ & { \qquad \left. + \left[ \displaystyle \frac { 2 \gamma - 1 } { 4 \gamma } - \displaystyle \frac { \gamma t _ { 1 } ^ { z } t _ { 2 } ^ { z } } { 2 } + \frac { \gamma ^ { 3 } \big ( t _ { 1 } ^ { z } t _ { 2 } ^ { z } \big ) ^ { 2 } } { 2 } \right] \left( \displaystyle \frac { \xi } { | z | } - \displaystyle \frac { \langle z , \xi \rangle } { | z | ^ { 3 } } z \right) \right\} + \chi _ { \mathcal { T } _ { z } } \big ( \gamma \xi \big ) . } \end{array}
$$

Moreover, by setting $\begin{array} { r } { \phi ( z , \xi ) = - \biggl \{ \frac { ( \xi z ^ { T } ) } { | z | ^ { 3 } } + \frac { ( z \xi ^ { T } ) } { | z | ^ { 3 } } - 3 \frac { \langle z , \xi \rangle ( z z ^ { T } ) } { | z | ^ { 5 } } + \frac { \langle z , \xi \rangle } { | z | ^ { 3 } } \biggr \} } \end{array}$ , we get

$$
\begin{array} { r l } & { h _ { \gamma } ^ { \prime \prime } ( z ) [ \xi , \tau ] = \chi _ { A _ { z } } \phi ( z , \xi ) \tau + \chi _ { S _ { z } } \bigg \{ \phi ( z , \xi ) \tau \bigg [ \frac { \gamma } { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } \bigg ( 4 \gamma ^ { 3 } | z | \big ( \gamma | z | - 1 \big ) - \gamma ^ { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } + 1 \bigg ) } \\ & { \qquad - \bigg ( \gamma ^ { 3 } | z | ^ { 2 } - \gamma ^ { 2 } | z | + \frac { 1 } { 2 } - \frac { 1 } { 4 \gamma } \bigg ) \bigg ] + 6 \gamma ^ { 5 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } \frac { \langle z , \xi \rangle \big ( z z ^ { T } \big ) } { | z | ^ { 3 } } \tau \bigg \} . } \end{array}
$$

a) We first consider the case $z , \hat { z } , \xi , \tau \in \mathbb { R } ^ { 2 }$ . Indeed,

(a1) $\begin{array} { r } { \mathrm { I f } \ | z | < \frac { a } { \gamma } } \end{array}$ and $\begin{array} { r } { | \hat { z } | < \frac { a } { \gamma } } \end{array}$ , we have $| R ( z , \hat { z } , \xi , \tau ) | : = | h _ { \gamma } ^ { \prime \prime } ( z ) [ \xi ] [ \tau ] - h _ { \gamma } ^ { \prime \prime } ( \hat { z } ) [ \xi ] [ \tau ] | = 0 .$

(a2) $\begin{array} { r } { \mathrm { I f } \ | z | > \ \frac { \dot { b } } { \gamma } } \end{array}$ and $\begin{array} { r } { | \hat { z } | < \frac { a } { \gamma } } \end{array}$ , by a straight computation, we find $\begin{array} { r } { | z - \hat { z } | \ge \left| | z | - | \hat { z } | \right| \ge \frac { 1 } { 2 \gamma ^ { 2 } } } \end{array}$ and $\begin{array} { r } { \left| R ( z , \hat { z } , \xi , \tau ) \right| = \left| \phi ( z , \xi ) \tau \right| \leq \frac { 2 4 \gamma ^ { 4 } } { ( 2 \gamma + 1 ) ^ { 2 } } | \xi | | \tau | } \end{array}$ . This yields (??).

(a3) If $\begin{array} { r } { | z | , | \hat { z } | > \frac { b } { \gamma } } \end{array}$ , we have $\begin{array} { r } { \frac { 1 } { | \hat { z } | ^ { 3 } } , \frac { 1 } { | z | ^ { 3 } } \le \big ( \frac 1 \gamma + \frac 1 { 2 \gamma ^ { 2 } } \big ) ^ { - 3 } } \end{array}$ and

$$
\begin{array} { r } { R ( z , \hat { z } , \xi , \tau ) = \left\{ 3 \left[ \frac { \langle z , \xi \rangle \left( z z ^ { T } \right) } { | z | ^ { 5 } } - \frac { \langle \hat { z } , \xi \rangle \left( \hat { z } \hat { z } ^ { T } \right) } { | \hat { z } | ^ { 5 } } \right] - \left[ \frac { \left( \xi z ^ { T } \right) } { | z | ^ { 3 } } - \frac { \left( \xi \hat { z } ^ { T } \right) } { | \hat { z } | ^ { 3 } } \right] - \left[ \frac { \left( z \xi ^ { T } \right) } { | z | ^ { 3 } } - \frac { \left( \hat { z } \hat { \xi } ^ { T } \right) } { | \hat { z } | ^ { 3 } } \right] \right\} } \\ { - \left[ \frac { \langle z , \xi \rangle } { | z | ^ { 3 } } - \frac { \langle \hat { z } , \xi \rangle } { | \hat { z } | ^ { 3 } } \right] \Biggr \} \tau = : ( 3 S _ { 0 } - S _ { 1 } - S _ { 2 } - S _ { 3 } ) \tau . ~ } \end{array}
$$

One gets $\begin{array} { r } { | S _ { 1 } | = \big | \frac { \langle z , \xi \rangle } { | z | ^ { 3 } } - \frac { \langle \hat { z } , \xi \rangle } { | \hat { z } | ^ { 3 } } \big | \leq \big [ \frac { 1 } { | \hat { z } | ^ { 3 } } + \frac { 1 } { | z | ^ { 3 } } \big ] \big | \langle z - \hat { z } , \xi \rangle \big | + \frac { \big | | z | ^ { 3 } \langle z , \xi \rangle - | \hat { z } | ^ { 3 } \langle \hat { z } , \xi \rangle } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } \big | } \end{array}$ . We find for the first term $\begin{array} { r } { \left[ \frac { 1 } { | \hat { z } | ^ { 3 } } + \frac { 1 } { | z | ^ { 3 } } \right] \left| \langle z - \hat { z } , \xi \rangle \right| \leq \frac { 1 6 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | } \end{array}$ and for the second

$$
\begin{array} { r l } & { \frac { \left| | z | ^ { 3 } \langle z , \xi \rangle - | \hat { z } | ^ { 3 } \langle \hat { z } , \xi \rangle \right| } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } \leq \frac { | \xi | } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } | | z | ^ { 3 } z - | \hat { z } | ^ { 3 } \hat { z } | } \\ & { \qquad = \frac { | \xi | } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } \bigl | | \hat { z } | ^ { 3 } ( z - \hat { z } ) + z \bigl [ | z | ^ { 3 } - | \hat { z } | ^ { 3 } \bigr ] \bigr | } \\ & { \qquad \leq | \xi | . | z - \hat { z } | \bigl [ \frac { 1 } { | z | ^ { 3 } } + \frac { 1 } { | \hat { z } | ^ { 3 } } + \frac { 1 } { | z | . | \hat { z } | ^ { 2 } } + \frac { 1 } { | z | ^ { 2 } | \hat { z } | } \bigr ] \leq \frac { 3 2 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | . } \end{array}
$$

Hence, $\begin{array} { r } { | S _ { 1 } \tau | \le \frac { 4 8 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | | \tau | . } \end{array}$

We also have $\begin{array} { r } { | S _ { 2 } \tau | = \frac { \big | ( | \hat { z } | ^ { 3 } z - | z | ^ { 3 } \hat { z } ) \langle \xi , \tau \rangle \big | } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } \leq \big [ \frac { 1 } { | \hat { z } | ^ { 3 } } + \frac { 1 } { | z | ^ { 3 } } \big ] \big | z - \hat { z } \big | | \xi | | \tau | + \frac { \big | | z | ^ { 3 } z - | \hat { z } | ^ { 3 } \hat { z } \big | } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } | \xi | | \tau | } \end{array}$ and $\begin{array} { r } { | S _ { 3 } \tau | = | \frac { \xi \langle z , \tau \rangle } { | z | ^ { 3 } } - \frac { \xi \langle \hat { z } , \tau \rangle } { | \hat { z } | ^ { 3 } } | = | \xi \langle \frac { | \hat { z } | ^ { 3 } z - | z | ^ { 3 } \hat { z } } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } , \tau \rangle | \leq | \xi | | \frac { | \hat { z } | ^ { 3 } z - | z | ^ { 3 } \hat { z } } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } | | \tau | . } \end{array}$

Similarly, we have $\begin{array} { r } { | S _ { 2 } \tau | \le \frac { 4 8 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | | \tau | , | S _ { 3 } \tau | \le \frac { 3 2 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | | \tau | . } \end{array}$

We $\begin{array} { r } { \mathrm { ~ g e t ~ } | S _ { 0 } \tau | \le | \xi | | \tau | \Big [ \Big | \frac { | \hat { z } | ^ { 3 } z - | z | ^ { 3 } \hat { z } } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } \Big | + \Big | \frac { ( z _ { 1 } z _ { 2 } ) z } { | z | ^ { 5 } } - \frac { ( \hat { z } _ { 1 } \hat { z } _ { 2 } ) \hat { z } } { | \hat { z } | ^ { 5 } } \Big | \Big ] } \end{array}$ , where $z = ( z _ { 1 } , z _ { 2 } ) , \hat { z } = ( \hat { z } _ { 1 } , \hat { z } _ { 2 } )$ Similar to $S _ { 3 } \tau$ , we have $\begin{array} { r } { \Big | \frac { \cdot \vert \hat { z } \vert ^ { 3 } z - \vert z \vert ^ { 3 } \hat { z } } { \vert z \vert ^ { 3 } \vert \hat { z } \vert ^ { 3 } } \Big | \le \frac { 3 2 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } \vert z - \hat { z } \vert } \end{array}$ . By setting $\begin{array} { r } { \bar { z } = ( \bar { z } _ { 1 } , \bar { z } _ { 2 } ) = \frac { z } { | z | } } \end{array}$ and $\begin{array} { r } { { \bf z } = ( { \bf z } _ { 1 } , { \bf z } _ { 2 } ) = \frac { \hat { z } } { | \hat { z } | } } \end{array}$ one gets $\begin{array} { r } { | \frac { ( z _ { 1 } z _ { 2 } ) z } { | z | ^ { 5 } } - \frac { ( \hat { z } _ { 1 } \hat { z } _ { 2 } ) \hat { z } } { | \hat { z } | ^ { 5 } } | \leq \left[ \frac { 1 } { | \hat { z } | ^ { 3 } } + \frac { 1 } { | z | ^ { 3 } } \right] | z - \hat { z } | + | \frac { | z | ^ { 3 } ( \mathbf z _ { 1 } \mathbf z _ { 2 } ) z - | \hat { z } | ^ { 3 } ( \bar { z } _ { 1 } \bar { z } _ { 2 } ) \hat { z } } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } | } \end{array}$ We find $\begin{array} { r l r } & { } & { { \frac { | z | ^ { 3 } ( { \bf z } _ { 1 } { \bf z } _ { 2 } ) z - | \hat { z } | ^ { 3 } ( \bar { z } _ { 1 } \bar { z } _ { 2 } ) \hat { z } } { | z | ^ { 3 } | \hat { z } | ^ { 3 } } } | \ \leq \ { \frac { | ( { \bf z } _ { 1 } { \bf z } _ { 2 } ) z - ( \bar { z } _ { 1 } \bar { z } _ { 2 } ) \hat { z } | } { | \hat { z } | ^ { 3 } } } + | z - \hat { z } | \big [ { \frac { 1 } { | z | | \hat { z } | | ^ { 2 } } } + { \frac { 1 } { | z | ^ { 2 } | \hat { z } | } } + { \frac { 1 } { | z | ^ { 3 } } } \big ] } \end{array}$ . Without loss of generality, we assume that $| z | \leq | { \hat { z } } |$ . One can verify that $| ( \mathbf { z } _ { 1 } \mathbf { z } _ { 2 } ) z - ( \bar { z } _ { 1 } \bar { z } _ { 2 } ) \hat { z } | \ \leq$ $\begin{array} { r } { \frac { | { z } - { \hat { z } } | } { 2 } + \frac { | { \hat { z } } | } { 2 } | { \bf z } - { \bar { z } } | | { \bf z } + { \bar { z } } | } \end{array}$ and $| \mathbf { z } - \bar { z } | \leq \frac { 2 | \hat { z } - z | } { | z | }$ . It follows $\begin{array} { r } { \frac { \left| ( \mathbf { z } _ { 1 } \mathbf { z } _ { 2 } ) z - ( \bar { z } _ { 1 } \bar { z } _ { 2 } ) \hat { z } \right| } { | \hat { z } | ^ { 3 } } \leq \frac { 5 | z - \hat { z } | } { 2 | \hat { z } | ^ { 3 } } } \end{array}$ . Hence, we have $\begin{array} { r } { | S _ { 0 } \tau | \le | \xi | | \tau | | z - \hat { z } | \{ \frac { 3 2 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } + \frac { 2 } { | z | ^ { 3 } } + \frac { 7 } { 2 | \hat { z } | ^ { 3 } } + \frac { 1 } { | z | | \hat { z } | ^ { 2 } } + \frac { 1 } { | z | ^ { 2 } | \hat { z } | } \} \le \frac { 9 6 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | | \tau | } \end{array}$ and therefore, $\begin{array} { r } { | R ( z , \hat { z } , \xi , \tau ) | \le \frac { 2 2 0 \gamma ^ { 6 } } { ( 2 \gamma + 1 ) ^ { 3 } } | z - \hat { z } | | \xi | | \tau | } \end{array}$

(a4) If $a \leq \gamma | z | , \gamma | \hat { z } | \leq b$ then $0 \leq t _ { 1 } ^ { z } , t _ { 1 } ^ { \hat { z } } \leq \frac { 1 } { \gamma } ; - \frac { 1 } { \gamma } \leq t _ { 2 } ^ { z } , t _ { 2 } ^ { \hat { z } } \leq 0$ and $\begin{array} { r } { | \phi ( z , \xi ) | , | \phi ( \hat { z } , \xi ) | \le \frac { 2 4 \gamma ^ { 4 } | \xi | } { ( 2 \gamma - 1 ) ^ { 2 } } } \end{array}$ By setting $\begin{array} { r } { q ( z ) = \frac { \gamma } { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } \big [ 4 \gamma ^ { 3 } | z | \big ( \gamma | z | - 1 \big ) - \gamma ^ { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } + 1 \big ] - \big [ \gamma ^ { 3 } | z | ^ { 2 } - \gamma ^ { 2 } | z | + \frac { 1 } { 2 } - \frac { 1 } { 4 \gamma } \big ] } \end{array}$ we have

$$
R ( z , \hat { z } , \xi , \tau ) = \bigg \{ \big [ q ( z ) \phi ( z , \xi ) - q ( \hat { z } ) \phi ( \hat { z } , \xi ) \big ] + 6 \gamma ^ { 5 } \bigg [ \frac { t _ { 1 } ^ { z } t _ { 2 } ^ { z } \langle z , \xi \rangle ( z { z } ^ { T } ) } { | z | ^ { 3 } } - \frac { t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \langle \hat { z } , \xi \rangle ( \hat { z } \hat { z } ^ { T } ) } { | \hat { z } | ^ { 3 } } \bigg ] \bigg \} \tau ,
$$

and $\begin{array} { r } { | q ( z ) | , | q ( \hat { z } ) | \leq \gamma ( 1 + \frac { 1 } { 2 \gamma } ) ( 2 + \frac { 1 } { 2 \gamma } ) + \frac { 6 \gamma + 5 } { 4 \gamma } } \end{array}$ . We now analyze each term.

$$
\left| \big [ q ( z ) \phi ( z , \xi ) - q ( \hat { z } ) \phi ( \hat { z } , \xi ) \big ] \tau \right| \leq \left| q ( z ) - q ( \hat { z } ) \right| \left| \phi ( z , \xi ) \right| \left| \tau \right| + \left| q ( \hat { z } ) \right| \left| \phi ( z , \xi ) - \phi ( \hat { z } , \xi ) \right| \left| \tau \right| .
$$

Similarly for (a3), we get $\begin{array} { r } { \big | \big [ \phi ( z , \xi ) - \phi ( \hat { z } , \xi ) \big ] \tau \big | \leq \frac { 2 2 0 \gamma ^ { 6 } } { ( 2 \gamma - 1 ) ^ { 3 } } | z - \hat { z } | | \xi | | \tau | } \end{array}$ . Besides,

$$
\begin{array} { c } { { \left| q ( z ) - q ( \hat { z } ) \right| \leq \displaystyle \frac { \gamma } { 2 } \left| t _ { 1 } ^ { z } t _ { 2 } ^ { z } - t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \right| \left| 4 \gamma ^ { 3 } | z | \left( \gamma | z | - 1 \right) - \gamma ^ { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } + 1 \right| } } \\ { { + \displaystyle \frac { \gamma } { 2 } \left| t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \right| \left[ 4 \gamma ^ { 4 } \left| | z | ^ { 2 } - | \hat { z } | ^ { 2 } \right| + \gamma ^ { 3 } \left| | z | - | \hat { z } | \right| + \gamma ^ { 2 } \left| t _ { 1 } ^ { z } t _ { 2 } ^ { z } - t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \right| \right] + \gamma ^ { 3 } \left| | z | ^ { 2 } - | \hat { z } | ^ { 2 } \right| + \gamma ^ { 2 } \left| | z | - | \hat { z } | \right| . } } \end{array}
$$

From $t _ { 1 } ^ { z } t _ { 2 } ^ { z } = \gamma ^ { 2 } | z | ^ { 2 } - ( a + b ) | z | + a b$ , it follows $\left| t _ { 1 } ^ { z } t _ { 2 } ^ { z } - t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \right| \leq \gamma ^ { 2 } \big | | z | ^ { 2 } - | \hat { z } | ^ { 2 } \big | + | a + b | \big | | z | - | \hat { z } | \big |$ Note that $\begin{array} { r } { \left| | z | ^ { 2 } - | \hat { z } | ^ { 2 } \right| = \left| ( | z | - | \hat { z } | ) ( | z | + | \hat { z } | ) \right| \leq \frac { 2 \gamma + 1 } { \gamma ^ { 2 } } | z - \hat { z } | } \end{array}$ . Hence, there exists constant $m _ { 1 } ( \gamma ) > 0$ only dependent on $\gamma _ { : }$ , such that $\left| \left[ q ( z ) \phi ( z , \xi ) - q ( \hat { z } ) \phi ( \hat { z } , \xi ) \right] \tau \right| \leq m _ { 1 } ( \gamma ) | z - \hat { z } | | \xi | | \tau |$ For the second term $\begin{array} { r } { \vert \frac { t _ { 1 } ^ { z } t _ { 2 } ^ { z } \langle z , \xi \rangle ( z z ^ { T } ) } { \vert z \vert ^ { 3 } } - \frac { t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \langle \hat { z } , \xi \rangle ( \hat { z } \hat { z } ^ { T } ) } { \vert \hat { z } \vert ^ { 3 } } \vert = : T _ { 2 } ( z , \hat { z } , \xi ) } \end{array}$ , we have

$$
T _ { 2 } ( z , \hat { z } , \xi ) \leq \frac { \vert t _ { 1 } ^ { \bar { z } } t _ { 2 } ^ { \bar { z } } - t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \vert \big \vert \langle z , \xi \rangle ( z z ^ { T } ) \big \vert } { \vert z \vert ^ { 3 } } + \vert t _ { 1 } ^ { \hat { z } } t _ { 2 } ^ { \hat { z } } \vert \bigg \vert \frac { \langle z , \xi \rangle ( z z ^ { T } ) } { \vert z \vert ^ { 3 } } - \frac { \langle \hat { z } , \xi \rangle ( \hat { z } \hat { z } ^ { T } ) } { \vert \hat { z } \vert ^ { 3 } } \bigg \vert .
$$

We get again the expressions as in the first term and case (a3). Hence, there exists a constant $m _ { 2 } ( \gamma ) > 0$ only depending in $\gamma _ { : }$ , such that $| R ( z , \hat { z } , \xi , \tau ) | \leq m _ { 2 } ( \gamma ) | z - \hat { z } | | \xi | | \tau |$ (a5) If (a5)If $a \leq \gamma | z | \leq b$ and and $\gamma | \hat { z } | < a$ then then $h ^ { \prime \prime } ( \hat { z } ) [ \xi ] [ \tau ] = 0$ and hence and hence $| R ( z , \hat { z } , \xi , \tau ) | = | h ^ { \prime \prime } ( z ) [ \xi ] [ \tau ] |$

Similarly to cases (a3) and (a4), we have $\begin{array} { r } { | \phi ( z , \xi ) | | \tau | \leq \frac { 2 4 \gamma ^ { 4 } | \xi | | \tau | } { ( 2 \gamma - 1 ) ^ { 2 } } } \end{array}$ and $\frac { \left| \langle z , \xi \rangle ( z z ^ { T } ) \tau \right| } { | z | ^ { 3 } } \leq | \xi | | \tau |$ From $| t _ { 1 } ^ { z } | , | t _ { 2 } ^ { z } | \le \frac { 1 } { \gamma }$ it follows that $\begin{array} { r } { \frac { \gamma } { 2 } | t _ { 1 } ^ { z } t _ { 2 } ^ { z } | \big | 4 \gamma ^ { 3 } | z | \big ( \gamma | z | - 1 \big ) - \gamma ^ { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } + 1 \big | \leq ( \gamma + \frac { 3 } { 2 } ) | t _ { 1 } ^ { z } | } \end{array}$ and $6 \gamma ^ { 5 } | t _ { 1 } ^ { z } t _ { 2 } ^ { z } | \bigg | \frac { \langle z , \xi \rangle ( z z ^ { T } ) } { | z | ^ { 3 } } \bigg | \leq 6 \gamma ^ { 4 } | t _ { 1 } ^ { z } | | \xi | .$

Note that $0 \overset { \cdot } { \leq } \gamma | \hat { z } | ^ { \cdot } \leq a \leq \gamma | z |$ , hence $0 \leq t _ { 1 } ^ { z } = \gamma | z | - a \leq \gamma | z | - \gamma | \hat { z } |$ and therefore $| t _ { 1 } ^ { z } | \leq \gamma ( | z | - | \hat { z } | ) \leq \gamma | z - \hat { z } |$ . Besides, $\begin{array} { r } { \left| \gamma ^ { 3 } | z | ^ { 2 } - \gamma ^ { 2 } | \dot { z } | + \frac { 1 } { 2 } - \frac { \dot { 1 } } { 4 \gamma } \right| = \gamma \left| \left( \gamma | z | - \frac { 1 } { 2 \gamma } \right) \left( \gamma | z | - 1 + \frac { 1 } { 2 \gamma } \right) \right| = } \end{array}$ $\begin{array} { r } { \gamma \vert \gamma \vert z \vert - \frac { 1 } { 2 \gamma } \vert \vert t _ { 1 } ^ { z } \vert \le \gamma ^ { 2 } \vert z - \hat { z } \vert } \end{array}$ . Hence there exists constant $m _ { 3 } ( \gamma ) > 0$ only dependent on $\gamma$ such that $| R ( z , \hat { z } , \xi , \tau ) | \leq m _ { 3 } ( \gamma ) | z - \hat { z } | | \xi | | \tau |$

(a6) If $a \leq \gamma | \hat { z } | \leq b$ and $\gamma | { \boldsymbol { z } } | > b$ then

$$
\begin{array} { r l } & { R ( z , \hat { z } , \xi , \tau ) = \big [ \phi ( z , \xi ) - \phi ( \hat { z } , \xi ) \big ] \tau + \bigg \{ 6 \gamma ^ { 5 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } \frac { \langle z , \xi \rangle ( z , \xi ) } { | z | ^ { 3 } } } \\ & { + \displaystyle \frac { \gamma } { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } \big [ 4 \gamma ^ { 3 } | z | \big ( \gamma | z | - 1 \big ) - \gamma ^ { 2 } t _ { 1 } ^ { z } t _ { 2 } ^ { z } + 1 \big ] \phi ( z , \xi ) + \bigg [ \gamma ^ { 3 } | z | ^ { 2 } - \gamma ^ { 2 } | z | - \frac { 1 } { 2 } - \frac { 1 } { 4 \gamma } \bigg ] \phi ( z , \xi ) \bigg \} \tau . } \end{array}
$$

We proceed as in case (a4) and get $\begin{array} { r } { | \phi ( z , \xi ) - \phi ( \hat { z } , \xi ) | | \tau | \leq m _ { 4 } ( \gamma ) | z - \hat { z } | | \xi | | \tau | } \end{array}$ for some constant $m _ { 4 } ( \gamma ) > 0$ . For the remaining terms, from $\gamma | { \hat { z } } | \geq b \geq \gamma | z | \geq a$ it follows $0 \leq$ $| t _ { 2 } ^ { z } | = | \gamma | z | - b | = b - \gamma | z | \leq \gamma | \hat { z } | - \gamma | z | \leq \gamma | \hat { z } - z |$ . Besides, $\begin{array} { r } { \gamma ^ { 3 } | z | ^ { 2 } - \gamma ^ { 2 } | z | - \frac { 1 } { 2 } - \frac { 1 } { 4 \gamma } = } \end{array}$ $\begin{array} { r } { \gamma \big [ \gamma | z | + \frac { 1 } { 2 \gamma } \big ] \left[ \gamma | z | - 1 - \frac { 1 } { 2 \gamma } \right] = \gamma \big [ \gamma | z | + \frac { 1 } { 2 \gamma } \big ] t _ { 2 } ^ { z } } \end{array}$ . We process similarly in case (a5) and have

$$
\begin{array} { r } { | R ( z , \hat { z } , \xi , \tau ) | \leq m _ { 4 } ( \gamma ) | z - \hat { z } | | \xi | | \tau | + m _ { 5 } ( \gamma ) | t _ { 2 } ^ { z } | | \xi | | \tau | \leq m _ { 6 } ( \gamma ) | z - \hat { z } | | \xi | | \tau | } \end{array}
$$

where $m _ { 4 } ( \gamma ) , m _ { 5 } ( \gamma ) , m _ { 6 } ( \gamma )$ are positive constants only dependent on γ.

All other cases can be deduced from the previous ones, by an exchanging the roles of z and zˆ. It is easy to see that the above result also holds in case $z , \hat { z } , \xi , \tau \in \mathbb { R } ^ { N } \times \mathbb { R } ^ { N } \ ( N \in \mathbb { N } ^ { * } )$

## References

[1] Kristian Bredies, Yiqiu Dong, and Michael Hintermüller. Spatially dependent regularization parameter selection in total generalized variation models for image restoration. International Journal of Computer Mathematics, 90(1):109–123, 2013.

[2] Luca Calatroni, Cao Chung, Juan Carlos De Los Reyes, Carola-Bibiane Schönlieb, and Tuomo Valkonen. Bilevel approaches for learning of variational imaging models. arXiv preprint arXiv:1505.02120, 2015.

[3] Juan Carlos De los Reyes. Optimization of mixed variational inequalities arising in flow of viscoplastic materials. Computational Optimization and Applications, 52:757–784, 2012.

[4] Juan Carlos De Los Reyes. Numerical PDE-Constrained Optimization. Springer Verlag, 2015.

[5] Juan Carlos De los Reyes and Vili Dhamo. Error estimates for optimal control problems of a class of quasilinear equations arising in variable viscosity fluid flow. Numerische Mathematik, 2015.

[6] Juan Carlos De los Reyes and Karl Kunisch. On some nonlinear optimal control problems with vectorvalued affine control constraints. in: Optimal control of coupled systems of pde. International Series on Numerical Mathematics, 158:105–122, 2009.

[7] Juan Carlos De los Reyes and Karl Kunisch. Optimal control of partial differential equations with affine control constraints. Control and Cybernetics, 38:1217–1250, 2009.

[8] Juan Carlos De los Reyes, C-B Schönlieb, and Tuomo Valkonen. The structure of optimal parameters for image restoration problems. Journal of Mathematical Analysis and Applications, 434(1):464–500, 2016.

[9] Juan Carlos De los Reyes and Carola-Bibiane Schonlieb. Image denoising: learning the noise model via nonsmooth PDE-constrained optimization. Inverse Problems and Imaging, 7(4):1183 – 1214, 2013.

[10] Yiqiu Dong, Michael Hintermüller, and M Monserrat Rincon-Camacho. Automated regularization parameter selection in multi-scale total variation models for image restoration. Journal of Mathematical Imaging and Vision, 40(1):82–104, 2011.

[11] K. Frick, P. Marnizt, and A. Munk. Shape constrained regularization by statistical multiresolution for inverse problems. Inverse Problems, 28(6):065006, 2012.

[12] K. Frick, P. Marnizt, and A. Munk. Statistical multiresolution dantzig estimation in imaging: Fundamental concepts and algorithmic framework. Electron. J. Stat., 6:231–268, 2012.

[13] K. Frick, P. Marnizt, and A. Munk. Statistical multiresolution estimation for variational imaging: With an application in poisson-biophotonics. Journal of Mathematical Imaging and Vision, 46:370–387, 2013.

[14] M. J. Gander. Optimized schwarz methods. SIAM J. Numer. Anal, 44(2):1699–1731, 2006.

[15] G. Gilboa, N. Sochen, and Y. Y. Zeevi. Estimation of optimal PDE-based denoising in the snr sense. IEEE Transactions on Image Processing, 15:2269–2280, 2006.

[16] K. Gröger. A W 1,p-estimate for solutions to mixed boundary value problems for second order elliptic differential equations. Math. Ann., 283(4):679–687, 1989.

[17] Michael Hintermüller and Georg Stadler. An infeasible primal-dual algorithm for total bounded variation–based inf-convolution-type image restoration. SIAM Journal on Scientific Computing, 28(1):1–23, 2006.

[18] K. Ito and Karl Kunisch. Lagrange multiplier approach to variational problems and applications. Society for Industrial and Applied Mathematics (SIAM), Philadelphia, PA, 2008.

[19] M. Hinterműller K. Ito and K. Kunisch. The primal dual active set strategy as a semi-smooth newton method. SIAM Journal on Optimization, 13:865–888, 2003.

[20] Karl Kunisch and Thomas Pock. A bilevel optimization approach for parameter learning in variational models. SIAM Journal on Imaging Sciences, 6(2):938–983, 2013.

[21] Pascal Thériault Lauzier, Jie Tang, and Guang-Hong Chen. Non-uniform noise spatial distribution in ct myocardial perfusion and a potential solution: statistical image reconstruction. In SPIE Medical Imaging, pages 831338–831338. International Society for Optics and Photonics, 2012.

[22] Pascal Thériault Lauzier, Jie Tang, Michael A Speidel, and Guang-Hong Chen. Noise spatial nonuniformity and the impact of statistical image reconstruction in ct myocardial perfusion imaging. Medical physics, 39(7):4079–4092, 2012.

[23] E. A. Muravleva and M. A. Olshanskii. Two finite-difference schemes for calculation of bingham fluid flows in a cavity. Russ. J. Numer. Anal. Math. Model., 23(6):615–634, 2008.

[24] Peter Ochs, René Ranftl, Thomas Brox, and Thomas Pock. Bilevel optimization with nonsmooth lower level problems. In International Conference on Scale Space and Variational Methods in Computer Vision, pages 654–665. Springer, 2015.

[25] Eric Okyere. Optimized Schwarz Methods for Elliptic Optimal Control Problems. Erlangung des akademischen Grades, 2009.

[26] A. Quarteroni and A. Valli. Domain Decomposition Methods for Partial Diferential Equations. Numerical Mathematics and Scientific Computation, Oxford Science Publications, Oxford, second edition, 1999.

[27] D. Strong, J.−F. Aujol, and T. Chan. Scale recognition, regularization parameter selection, and Meyers G−norm in total variation regularization. SIAM Journal on Multiscale Modeling and Simulation, 5:273– 303, 2006.

[28] Eitan Tadmor, Suzanne Nezzar, and Luminita Vese. A multiscale image representation using hierarchical (bv, l 2) decompositions. Multiscale Modeling & Simulation, 2(4):554–579, 2004.

[29] G. M. Troianiello. Elliptic differential equations and obstacle problems. The University Series in Mathematics. Plenum Press, New York, 1987.

[30] C. R. Vogel. Computational Methods for Inverse Problems. SIAM, vol. 10, 2002.

[31] Wang Z., Bovik A., Sheikh H.R, and Simoncelli. E.P. Image quality assessment: From error visibility to structural similarity. IEEE Transactions on Image Processing, 13:600–612, 2004.

†Research Center on Mathematical Modelling (MODEMAT), EPN Quito, Quito, Ecuador E-mail address: cao.vanchung@epn.edu.ec E-mail address: juan.delosreyes@epn.edu.ec

‡Department of Applied Mathematics and Theoretical Physics, University of Cambridge, Cambridge, United Kingdom. E-mail address: cbs31@cam.ac.uk