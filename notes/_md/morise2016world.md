# Lattice Designs in Standard and Simple Implicit Multi-linear Regression

Rebecca D. Wooten

Department of Mathematics and Statistics, University of South Florida, Tampa 33620

## Abstract:

Statisticians generally use ordinary least squares to minimize the random error in a subject response with respect to independent explanatory variable. However, Wooten shows illustrates how ordinary least squares can be used to minimize the random error in the system without defining a subject response. Using lattice design Wooten shows that non-response analysis is a superior alternative rotation of the pyramidal relationship between random variables and parameter estimates in multilinear regression. Non-Response Analysis for simple linear co-linearity and Rotational Analysis in Simple Linear Regression challenge the notion of fixed effects; unity is included as a random measure (variable). The illustrations using lattice designs a mean operator that generates the standard mean and the selfweighing mean, among other point estimates with random weights; and a join that illustrates variance and covariance; and develops the measures of variance referred to as internal co-variance and base variance. These concepts are used to illustrate how these measures are used to evaluate parameter estimates in standard simple linear regression and simple implicit regression (non-response and rotational). The resulting analysis of these lattice designs show standard simple linear regression limits the relationship by consider the variance in one direction as relating to the two adjacent co-variances (standard and internal) whereas nonresponse analysis defines the relationship in terms of the internal co-variances and the base variance.

Keywords: Regression Analysis, Weighted Means, Kramer’s Rule, Operators, Measures of Variance

## 1. Introduction to Simple Linear Regression in Rotation and Non-response Analysis

Lattice Design I & II will be used to address the solutions to the standard univariate model

$$
y = \beta
$$

and the non-response model

$$
1 = \alpha y ,
$$

where $\begin{array} { r } { \alpha = \frac { 1 } { \beta } ; } \end{array}$ and the simple linear regression model in standard form

$$
y = \beta _ { 0 } + \beta _ { 1 } x ,
$$

the rotation of variables to

$$
x = \gamma _ { 0 } + \gamma _ { 1 } y
$$

and the non-response model

$$
1 = \alpha _ { 1 } x + \alpha _ { 2 } y .
$$

The measures associated with these systems include two variables and unity (1); that is, the general form of these equations require two variables $\{ x , y \}$ with constant coefficients and a constant coefficient without movement, {1}.

Using these three measures, $\{ 1 , x , y \}$ , the solutions to these equations can be illustrated using lattice designs; first relating the measures in Lattice Design I and then for a set of data in Lattice Design II.

## 2. Introduction to Lattice Design I & II and the Mean Operator

Consider Lattice Design I for three measures (unity and two variables): $\{ 1 , x , y \}$ where ?? and ?? are positive measures. To construct this lattice design, starting with unity in the base level, Figure 1; moving down the lattice by multiply by ?? if you veer to the left and multiply by ?? if you veer to the right to create the levels of the lattice.

![](images/623ade5ce713491c4e39ddfca266400e4c978f8594ed9f9654203908a82ccea8.jpg)  
Figure 1: Lattice Design I depicting random variables x and y through level two.

The above lattice represents a single observation. To extend this to a number of observations, let the product operator be defined as

$$
\prod ( a , b ) = a \times b
$$

and the additive operator be defined by

$$
\sum ( a ) = \sum _ { i = 1 } ^ { n } a _ { i } ;
$$

then we can defined the vertices in the lattice space to be

$$
V ( a , b ) = \sum \prod ( a , b ) .
$$

Over a set of data, $\{ x _ { i } \}$ , this creates Lattice Design II: the base level $V ( 1 , 1 ) = n$ is the sample without variables; the first level or the first order variables: $\begin{array} { r } { V ( 1 , x ) = \sum } \end{array}$ ?? and $\begin{array} { r } { V ( { 1 } , { y } ) = \sum { y } ; } \end{array}$ and finally the second level with second order terms: $\begin{array} { r } { V ( x , x ) = \sum x ^ { 2 } , V ( x , y ) = \sum x y } \end{array}$ and $V ( y , y ) =$ $\textstyle \sum y ^ { 2 }$

Graphically, this lattice has three levels and six vertices, Figure 2.

![](images/a5835fa62c5b50baf5a4d6f096099a8657e93e35742167edb4f15f01d4c6e626.jpg)  
Figure 2: Lattice Design II depicting a random set of measures $x _ { i }$ and $y _ { i }$ through level two.

The means operation in the direction ?? from the specified vertex $W = V ( a , b )$ is

$$
\hat { \mu } _ { d } = M _ { A d } = \frac { \sum a b d } { \sum a b } = \frac { \sum W d } { \sum W } .
$$

Steps in computing the means operator:

Step 1: Select a starting vertex (weights to be used)

Step 2: Designate a direction (variable to be estimated)

Step 3: Use the mean operator to estimate the central tendency of the variable

Level-one means are the standard means: ??̅ and ??̅ with ??̅ given by

$$
\hat { \mu } _ { x } = \frac { \sum 1 \times x } { \sum 1 } = \frac { \sum x } { n } = \bar { x }
$$

as shown in red, Figure 3.

![](images/238dea7084df3fa3746427c4370a5d0b26f056a2138700c854e7439d9ccdf016.jpg)  
Figure 3: Lattice Design II depicting connects made in computing the standard mean.

Level-two means in the same direction are the non-response means:

$$
\hat { \mu } _ { x } = \frac { \sum x \times x } { \sum x } = \frac { \sum x ^ { 2 } } { \sum x } = \hat { \alpha }
$$

the self-weighting mean as shown in the illustration below.

![](images/2fe78f0fe892c7d7d84e1aeb779e3ac95ec9f01ded9fbb3c9d22e9836af2eeea.jpg)  
Figure 4: Lattice Design II depicting connects made in computing the self-weighting mean.

However, using this construct, Figure 5, estimates of $\mu _ { x }$ include randomly weighted means using the measures of ?? as the weights:

$$
{ \hat { \mu } } _ { x } = { \frac { \sum x \times y } { \sum y } } = { \frac { \sum x y } { \sum y } }
$$

![](images/b51db9814e878d69cda4aa9ec13c9314166ae2058f71f2c79a7cd34468cc5b07.jpg)  
Figure 5: Lattice Design II depicting connects made in computing a randomly weighted mean.

When ?? is a normally distributed random variable, any random set of weights will give a comparable measure and for low variance, converge to the standard mean as $\mu _ { x } $ ∞ irrespective of the sample size n.

## 3. Joins and measures of Variance

Let the product operator be defined as $\Pi ( a , b ) = a \times b$ and the additive operator be defined by $\textstyle \sum ( a ) = \sum _ { i = 1 } ^ { n } a _ { i } ;$ ; then we can defined the vertices in a lattice space to be $\begin{array} { r } { V ( a , b ) = \sum \Pi ( a , b ) } \end{array}$ and the join between two vertices in two-dimensional space to be

$$
W _ { a b c d } = \Big \vert \Big \vert [ V ( a , b ) , V ( c , d ) ] ,
$$

where $a , b , c , d \in \{ 1 , x , y \}$

Then the determinates then take the form of

$$
\Delta _ { a b c d } { = } W _ { a b c d } - W _ { a d c b } .
$$

Steps in computing the join:

Step 1: Select two vertices with at least two edges between them

Step 2: Designate a direction (variable to be estimated)

Step 3: Use the mean operator to estimate the central tendency of the variable

Lattice Design II also generates variances, covariance and other measures of deviations by taking the produce of the endpoints and subtracting the middle term squared or subtracting the product of the terms perpendicular to the center.

The first variance, $\sigma _ { x } ^ { 2 } ,$ , is measured in one direction, Figure 6, is centered around ?? or $\Sigma { } x$ and is considered a level one measure of variance:

$$
\Delta _ { 1 1 x x } = W [ ( 1 , 1 ) , ( x , x ) ] - W [ ( 1 , x ) , ( 1 , x ) ] = n \sum x ^ { 2 } - \left( \sum x \right) ^ { 2 } = n ^ { 2 } \sigma _ { x } ^ { 2 } = n ^ { 2 } \sigma _ { 1 1 x x } ^ { 2 }
$$

![](images/18bae45486c70aa5cc23e4b391b6dca9b2a71e556b4fdb3b6e6ee8821f852db8.jpg)  
Figure 6: Lattice Design II depicting connections made in computing the variance of ??.

The second variance, $\sigma _ { y } ^ { 2 } .$ , is measured in one direction, Figure 7, is centered around ?? or $\Sigma ^ { y }$ and is considered a level one measure of variance:

$$
\Delta _ { 1 1 y y } = W [ ( 1 . 1 ) , ( y , y ) ] - W [ ( 1 , y ) , ( 1 , y ) ] = n \sum y ^ { 2 } - \left( \sum y \right) ^ { 2 } = n ^ { 2 } \sigma _ { y } ^ { 2 } = n ^ { 2 } \sigma _ { 1 1 y y } ^ { 2 }
$$

![](images/99c47c5b6469db5017f4c3809bb21c6900958ca66c5aceb385f40760761bf764.jpg)  
Figure 7: Lattice Design II depicting connections made in computing the variance of ??.

The third variance is referred to a covariance, $\sigma _ { x y }$ , is measured between the two directions, Figure 8, is centered between $\Sigma { } x$ and $\Sigma ^ { y }$ and is considered a level one measure of variance:

$$
\Delta _ { 1 1 x y } = W [ ( 1 . 1 ) , ( x , y ) ] - W [ ( 1 , x ) , ( 1 , y ) ] = n \sum x y - \sum x \sum y = n ^ { 2 } \sigma _ { x y } = n ^ { 2 } \sigma _ { 1 1 x y } ^ { 2 }
$$

![](images/d1edd81319660c74cf540856fe97bf8dc0d5eebbecd9db5049f27c2917627dbc.jpg)  
Figure 8: Lattice Design II depicting connections made in computing the co-variance.

Additional determinates used in standard regression include the following internal covariance(s), Figure 9.

![](images/e6e4917d37e898117a56c8806ffa0f995738b10619d00c0b836bfe93f940108b.jpg)  
Fig. 9(a)

![](images/1dc8c8095a1565fd2de2e384378174a35510f78433718b036a212a886e12fece.jpg)  
Fig. 9(b)

$$
\Delta _ { 1 y x 1 } = W [ ( 1 . y ) , ( x , 1 ) ] - W [ ( 1 , 1 ) , ( x , y ) ] = \sum x \sum y - n \sum x y = - \Delta _ { 1 1 x y }
$$

![](images/942a8fbc3b626d0c0da9227c71652d776ccfc10f6cb70d63ed91fcc2b511c5f1.jpg)  
Fig. 9(c)  
Figure 9: Lattice Design II depicting connections made in computing the internal covariances.

TheType equation here. determinates are used in standard regression are as follows:

![](images/d1a9525a7e404468ee5afd393ec44cebb4a074c1eeef4b7fafc41013eaf108d2.jpg)

For the standard regression model

$$
y = \beta _ { 0 } + \beta _ { 1 } x ,
$$

the parameter estimates are given by the

![](images/6047b84d8b12d59173da454206f9d6fd99ff778bd9c88ea624ab034c78969b0f.jpg)

and

![](images/050f880c86080a240160343bd53748a5d192d2d626c0718b88f7f44a1a54af76.jpg)

For the standard regression model with rotation of variables

$$
x = \gamma _ { 0 } + \gamma _ { 1 } y
$$

the parameter estimates are given by the

![](images/fe7ac70552a4216487b9dfd88493a9095a23dd2feb70da478752ba6396e9391e.jpg)

and

![](images/badc372fa577eae957d5a03a957f9784c37ebc91685facc993f8529a8ed14d66.jpg)

In the first set of parameter estimates for $y = \beta _ { 0 } + \beta _ { 1 } x .$ , the solutions (parameter estimates) depend on the sample size, ??, and $\textstyle \sum y ^ { 2 }$ . In the second set of parameter estimates for $x = \gamma _ { 0 } +$ $\gamma _ { 1 } y ,$ , depends on the sample size, ??, and in this rotation, $\textstyle \sum x ^ { 2 }$ . That is, standard regression limits the relationship by consider the variance in one direction as related to the two adjacent covariances.

The remaining determinate is the base variance, $\omega _ { x y } ^ { 2 }$ , or second order covariance; a measure of the variance in level two, Figure 10, is given by

$$
\Delta _ { x x y y } = W [ ( x . x ) , ( y , y ) ] - W [ ( x , y ) , ( y , x ) ] = \sum x ^ { 2 } \sum y ^ { 2 } - \left( \sum x y \right) ^ { 2 } .
$$

![](images/05e28044676452e47175e8da6bb7ea28313e0c106bc932b2b03f2eac8606cb4b.jpg)  
Figure 10: Lattice Design II depicting connects made in computing the base variance.

This determinate is used in non-response analysis to estimate the coefficients that drive the relationship between ?? and ?? irrespective of the sample size, ??:

![](images/0913662b01e41b4f8a8bd7e6a67ebf54011c419f7e511c1a550d758d8bcea3f2.jpg)

For the non-response model

$$
1 = \alpha _ { 1 } x + \alpha _ { 2 } y
$$

the parameter estimates are given by the

![](images/0afe29421189a0b593c071fd990025e224bbaec523e5378487c11ee82648b966.jpg)

and

![](images/ca35e95a3e26d15becc37e9b3ea7a205c17de26512ce72a1df6587492ec68ff0.jpg)

These solutions are not defined in terms of the sample size ??, but rather depends on $\textstyle \sum y ^ { 2 }$ and $\textstyle \sum x ^ { 2 }$ That is, using ordinary least squares and regression to the means, non-response analysis defines the relationship by considering the base variance between the two directions as related to the two adjacent internal co-variances.

## 4. Rotational analysis in three dimensional planes

Rotational analysis uses ordinary least squares and standard regression methods to test the relationship among a set of terms by rotating the terms into the response variable one at a time.

Consider the three-dimensional plane defined by

$$
d = \alpha _ { 1 } a + \alpha _ { 2 } b + \alpha _ { 3 } c ,
$$

where $a , b , c , d$ are unique elements from the observed space and unity; $a , b , c , d \in \left\{ 1 , x , y , z \right\}$

$$
{ \overset { \lceil d _ { 1 } \rceil } { \vdots } } = { \left[ \begin{array} { l l l } { a _ { 1 } } & { b _ { 1 } } & { c _ { 1 } } \\ { \vdots } & { \vdots } & { \vdots } \\ { a _ { n } } & { b _ { n } } & { c _ { n } } \end{array} \right] } { \mathord { \left[ \begin{array} { l } { \alpha _ { 1 } } \\ { \alpha _ { 2 } } \\ { \alpha _ { 3 } } \end{array} \right] } }
$$

The first three rotations are standard regression and if $d = 1$ , then this is non-response analysis; however, the solutions to the normal equations are all related to the determinants as defined by Cramer's rule.

Give the following normal equations:

$$
[ \sum _ { \alpha { \pmb { a } } } a ^ { 2 } \sum _ { b c } b a \sum _ { c } c a ] _ { [ \alpha _ { 3 } ] } = [ \sum _ { b d ] } a d ] _ { [ \alpha _ { 1 } ] } ,
$$

then define the main matrix and three augmented matrixes to be

$$
W = \left[ \sum _ { \alpha { \boldsymbol { b } } } a ^ { 2 } \sum b a \sum c a \right]
$$

$$
W _ { 1 } = \left[ { \begin{array} { r r r } { \sum a d } & { \sum b a } & { \sum c a } \\ { \sum a d } & { \sum b ^ { 2 } } & { \sum c b } \\ { \sum a d } & { \sum b c } & { \sum c ^ { 2 } } \end{array} } \right] , W _ { 2 } = \left[ { \begin{array} { r r r } { \sum a ^ { 2 } } & { \sum a d } & { \sum c a } \\ { \sum a b } & { \sum b d } & { \sum c b } \\ { \sum a c } & { \sum c d } & { \sum c ^ { 2 } } \end{array} } \right] { \mathrm { ~ a n d ~ } } W _ { 3 } = \left[ { \begin{array} { r r r } { \sum a ^ { 2 } } & { \sum b a } & { \sum a d } \\ { \sum a b } & { \sum b ^ { 2 } } & { \sum b d } \\ { \sum a c } & { \sum b c } & { \sum c d } \end{array} } \right] .
$$

Then the parameter estimates can be determined using determinates: $\begin{array} { r } { \alpha _ { i } = \frac { | W _ { i } | } { | W | } . } \end{array}$

Consider an extension of Lattice Design II to Lattice Design III, illustrated in Figure 11, to include $\{ 1 , x , y , z \}$ . This construct is equivalent to a pyramid that can be rotated to focus in on variable at a time where unity (1) is held fixed at the top in standard regression and the focus is on ??, Figure 11.

This figure contains all the variances, co-variances (level one and level two) as well as ternaryvariances for second-order interactions.

![](images/2b76d20139afb20266d37fb3303f114fdcba5bbc299f566ded8e715dc2884101.jpg)  
Figure 11: Lattice Design III depicting random set of measures $x _ { i } , y _ { i }$ and $z _ { i }$ through level two.

There are four rotations which can be generalize using arbitrary directions $\{ a , b , c , d \}$ over the fixed view of $\{ 1 , x , y , z \}$ . Recall the product operator be defined as $\Pi ( a , b ) = a \times b$ and the additive operator be defined by $\begin{array} { r } { \sum ( a ) = \sum _ { i = 1 } ^ { n } a _ { i } ; } \end{array}$ then we can defined the vertices in a lattice space to be $\begin{array} { r } { V ( a , b ) = \sum \Pi ( a , b ) = a b } \end{array}$ ; and define the join between three vertices in three-dimensional space to be

$$
W [ ( a , b ) , ( c , d ) , ( e , f ) ] = \prod { } \left[ [ V ( a , b ) , V ( c , d ) , V ( e , f ) ] , \right.
$$

where $a , b , c , d , e , f \in \{ 1 , x , y , z \}$

Then the determinates used to evaluate the parameter estimates take the form of

$$
\begin{array} { r l } & { \Delta _ { a b c d e f } = W [ ( a , b ) , ( c , d ) , ( e , f ) ] - W [ ( a , b ) , ( c , f ) , ( e , d ) ] } \\ & { ~ - W [ ( a , d ) , ( c , b ) , ( e , f ) ] + W [ ( a , d ) , ( c , b ) , ( e , f ) ] } \\ & { ~ + W [ ( a , b ) , ( c , f ) , ( e , d ) ] - W [ ( a , b ) , ( c , d ) , ( e , f ) ] . } \end{array}
$$

![](images/4bad37f931eaf96c8c62fbbe6198e463876ae4184ad75a24440b195ed2664b8f.jpg)  
Figure 12: Lattice Design III depicting random set of measures $\{ a , b , c , d \}$ over the fixed view of $\{ 1 , x , y , z \}$ through level two.

Determinates needed to estimate the parameters in the rotational model $d = \alpha _ { 1 } a + \alpha _ { 2 } b + \alpha _ { 3 } c$ take the following form:

<table><tr><td>Focus: Denominator (Δ) =</td><td>y  $\Delta _ { 1 1 x x z z }$ </td><td>X △11yyzz</td><td>Z △11xxyy</td><td>1 Axxyzz</td></tr><tr><td>Numerator (△α) ↓</td><td></td><td></td><td></td><td></td></tr><tr><td>0=△a1 =△a</td><td> $\Delta _ { 1 y x x z z }$   $\Delta _ { 1 1 x y z z }$ </td><td>△1xyyzz</td><td>△1zxxyy</td><td>△x1yyzz △xxy1zz</td></tr><tr><td>=△a</td><td></td><td>△11yxz Δ11yzx</td><td>△11xzyy △11xxyz</td><td>△xxyyz1</td></tr><tr><td></td><td> $\Delta _ { 1 1 x x z y }$ </td><td></td><td></td><td></td></tr></table>

The determinant in the denominator and numerator take one of two distinct forms, Form I and Form II, respectively.

Form 1:

$$
\begin{array} { r l r } & { } & { \Delta _ { a a b b c c } = W [ ( a , a ) , ( b , b ) , ( c , c ) ] - W [ ( a , a ) , ( b , c ) , ( c , b ) ] } \\ & { } & { - W [ ( b , a ) , ( b , a ) , ( c , c ) ] + W [ ( b , a ) , ( b , c ) , ( c , a ) ] } \\ & { } & { + W [ ( c , a ) , ( b , a ) , ( c , b ) ] - W [ ( c , a ) , ( b , b ) , ( c , b ) ] . } \end{array}
$$

Representative joins for the positive terms in Form I:

$$
W [ ( a , a ) , ( b , b ) , ( c , c ) ]
$$

![](images/0e25f72ef43f83daf15f4c8cc4ab03e4b03cec73a0db4bf5e41aa1846fe9968c.jpg)  
Fig.13(a)

$$
W [ ( b , a ) , ( b , c ) , ( c , a ) ]
$$

![](images/7f0ec3b2795c39adeec57ebdf622954e018716ecc69b3bdcd23e1fc0c68c3cc9.jpg)  
Fig.13(b)

$$
W [ ( c , a ) , ( b , a ) , ( c , b ) ]
$$

![](images/8670f13dd4d2b47d9f291cef121a254039d780a4d1ff34973890c58214268c86.jpg)  
Fig.13(c)

$$
W [ ( a , a ) , ( b , c ) , ( c , b ) ]
$$

![](images/b89502f3e5009b72ae12e88106a6294f3807065261b1750f6000552d197f3c26.jpg)

$$
W [ ( b , a ) , ( b , a ) , ( c , c ) ]
$$

![](images/420fff43ee18cbcbe151f2f3e35e654abd898b09b00bb35d845e0475b84ec533.jpg)

$$
W [ ( c , a ) , ( b , b ) , ( c , b ) ]
$$

![](images/8d9c01f065cc937e290b5e4df64bc2fcc8bf7466d232a73d31a621c744efc63c.jpg)  
Figure 13: Lattice Design III depicting connects made in computing the determinate of the form $\Delta _ { a a b b c c }$ ·

FORM II:

$$
\begin{array} { r l r } & { } & { \Delta _ { a d b b c c } = W [ ( a , d ) , ( b , b ) , ( c , c ) ] - W [ ( a , d ) , ( b , c ) , ( c , b ) ] } \\ & { } & { - W [ ( b , a ) , ( b , d ) , ( c , c ) ] + W [ ( b , a ) , ( b , c ) , ( c , d ) ] } \\ & { } & { + W [ ( c , a ) , ( b , d ) , ( c , b ) ] - W [ ( c , a ) , ( b , b ) , ( c , d ) ] . } \end{array}
$$

Representative joins for the positive terms in Form II:

![](images/44ef99de17b6cca093ef23a7965f9529fb20f96b40ad05f08ed1516c5d1d492b.jpg)

![](images/13690b226b336eb5159e60342bcb188bd99f0b7d3d753ded24c11c5f9661e347.jpg)  
Figure 14: Lattice Design III depicting connects made in computing the determinate of the form $\Delta _ { a d b b c c }$

Form II is Form I suppressed in the ?? direction. Therefore, there is a close relationship between standard multi-linear regression and non-response analysis in construction, differing only by the focus ??, ??, ?? or unity.

## 5. Conclusion

There are many common weighted means; using non-response analysis we obtain the selfweighting mean and using the mean operator we can also define the randomly weighted mean. Using Cramer’s Rule, we can solve the system of equation resulting for rotating each variable term

into the subject response position including unity as a random variable in order to hone in on the true linear relationship and focus in on the error in the system in each direction and to the plane.

Non-response analysis focuses in on the error in the system and not in any one direction; treating unity, the constant in the system, as a random effect.

This type of analysis can be extended into such statistical models as

$$
1 = \alpha _ { 1 } x + \alpha _ { 2 } y + \alpha _ { 3 } x y
$$

and other implicit functions including higher order terms. The usefulness of which is subject to the tractability of the variable measures.

## References

Cramer, G. (1750), Intr. à l'analyse de lignes courbes algébriques. Geneva, 657-659, 1750.

Jamison, B., Orey, S., and Pruitt, W., Convergence of Weighted Averages of Independent Random Variables, Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete, 1965, Volume 4, Issue 1, pp 40-44

Muir, T. The Theory of Determinants in the Historical Order of Development, Vol. 1. New York: Dover, pp. 11-14, 1960.

Nasrollah Etemadi, Convergence of Weighted Averages of Random Variables Revisited, Proceedings of the American Mathematical Society, Volume 134, Number 9, September 2006, Pages 2739–2744, S 0002-9939(06)08296-7 Article electronically published on April 10, 2006

Norman L. Johnson & Samuel Kotzb, Randomly Weighted Averages: Some Aspects and Extensions, The American Statistician, Volume 44, Issue 3, 1990, pages 245-249, DOI:10.1080/00031305.1990.10475730

Weisstein, Eric W. "Cramer's Rule." From MathWorld--A Wolfram Web Resource, 1999-2015, http://mathworld.wolfram.com/CramersRule.html

Wooten, R. D., Baah, K., DAndrea, J. (2015) Implicit Regression: Detecting Constants and Inverse Relationships with Bivariate Random Error, Cornell University Library, arXiv:1512.05307

Wooten, R. D., (2016) An Introduction to Implicit Regression: Extending Standard Regression to Rotational Analysis and Non-Response Analysis, Cornell University Library, arXiv:1602.00158

Wooten, R. D., Statistical Analysis of the Relationship between Wind Speed, Pressure and Temperature, Journal of Applied Sciences, 2011, ISSN 1812-5654 / DOI: 10.3923/jas.2011., Asian Network for Science Information