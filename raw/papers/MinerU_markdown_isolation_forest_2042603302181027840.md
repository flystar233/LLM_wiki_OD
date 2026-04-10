# Isolation-Based Anomaly Detection

FEI TONY LIU and KAI MING TING, Monash University ZHI-HUA ZHOU, Nanjing University 

Anomalies are data points that are few and different. As a result of these properties, we show that, anomalies are susceptible to a mechanism called isolation. This article proposes a method called Isolation Forest (iForest), which detects anomalies purely based on the concept of isolation without employing any distance or density measure—fundamentally different from all existing methods. 

As a result, iForest is able to exploit subsampling (i) to achieve a low linear time-complexity and a small memory-requirement and (ii) to deal with the effects of swamping and masking effectively. Our empirical evaluation shows that iForest outperforms ORCA, one-class SVM, LOF and Random Forests in terms of AUC, processing time, and it is robust against masking and swamping effects. iForest also works well in high dimensional problems containing a large number of irrelevant attributes, and when anomalies are not available in training sample. 

Categories and Subject Descriptors: H.2.8 [Database Management]: Database Applications—Data mining; I.2.6 [Artificial Intelligence]: Learning 

General Terms: Algorithms, Design, Experimentation 

Additional Key Words and Phrases: Anomaly detection, outlier detection, ensemble methods, binary tree, random tree ensemble, isolation, isolation forest 

# ACM Reference Format:

Liu, F. T., Ting, K. M., and Zhou, Z.-H. 2012. Isolation-based anomaly detection. ACM Trans. Knowl. Discov. Data 6, 1, Article 3 (March 2012), 39 pages. 

DOI = 10.1145/2133360.2133363 http://doi.acm.org/10.1145/2133360.2133363 

# 1. INTRODUCTION

Anomalies are data patterns that have different data characteristics from normal instances. The ability to detect anomalies has significant relevance, and anomalies often provides critical and actionable information in various application domains. For example, anomalies in credit card transactions could signify fraudulent use of credit cards. An anomalous spot in an astronomy image could indicate the discovery of a new star. An unusual computer network traffic pattern could stand for an unauthorized access. 

A preliminary version of this article appears in Proceedings of the 2008 IEEE International Conference on Data Mining (ICDM’08) [Liu et al. 2008a]. It also won the Runner-up Best Theoretical/Algorithms Paper Award in that conference. 

This research was supported by the Australian Postgraduate Awards (APA) and the Information and Communications Technologies (ICT) Postgraduate Research Scholarships, the National Science Foundation of China (61073097, 61021062), the National Fundamental Research Program of China (2010CB327903) and the Jiangsu Science Foundation (BK2008018). 

Authors’ addresses: F. T. Liu and K. M. Ting, Monash University, Gippsland Campus, Churchill, Victoria, 3842, Australia; email: feitony.liu@gmail.com, kaiming.ting@monash.edu; Z.-H. Zhou, National Key Laboratory for Novel Software Technology, Nanjing University, 22 Hankou Road, Nanjing 210093, China; email: zhouzh@lamda.nju.edu.cn. 

Permission to make digital or hard copies of part or all of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies show this notice on the first page or initial screen of a display along with the full citation. Copyrights for components of this work owned by others than ACM must be honored. Abstracting with credit is permitted. To copy otherwise, to republish, to post on servers, to redistribute to lists, or to use any component of this work in other works requires prior specific permission and/or a fee. Permission may be requested from Publications Dept., ACM, Inc., 2 Penn Plaza, Suite 701, New York, NY 10121-0701, USA, fax $^ { + 1 }$ (212) 869-0481, or permissions@acm.org. 

$\circledcirc$ 2012 ACM 1556-4681/2012/03-ART3 $10.00 

DOI 10.1145/2133360.2133363 http://doi.acm.org/10.1145/2133360.2133363 

These applications demand anomaly detection algorithms with high-detection accuracy and fast execution. 

Most existing anomaly detection approaches, including classification-based methods [Abe et al. 2006; Shi and Horvath 2006], Replicator Neural Network (RNN) [Williams et al. 2002], one-class SVM [Tax and Duin 2004] and clustering-based methods [He et al. 2003], construct a profile of normal instances, then identify anomalies as those that do not conform to the normal profile. Their anomaly detection abilities are usually a “side-effect” or by-product of an algorithm originally designed for a purpose other than anomaly detection (such as classification or clustering). This leads to two major drawbacks: (i) these approaches are not optimized to detect anomalies, and as a consequence, these approaches often underperform resulting in too many false alarms (having normal instances identified as anomalies) or too few anomalies being detected; (ii) many existing methods are constrained to low dimensional data and small data size because of the legacy of their original algorithms. 

This article proposes a different approach that detects anomalies by isolating instances, without relying on any distance or density measure. To achieve this, our proposed method takes advantage of two quantitative properties of anomalies: (i) they are the minority consisting of few instances, and (ii) they have attribute-values that are very different from those of normal instances. In other words, anomalies are “few and different”, which make them more susceptible to a mechanism we called Isolation. Isolation can be implemented by any means that separates instances. We opt to use a binary tree structure called isolation tree (iTree), which can be constructed effectively to isolate instances. Because of the susceptibility to isolation, anomalies are more likely to be isolated closer to the root of an iTree; whereas normal points are more likely to be isolated at the deeper end of an iTree. This forms the basis of our method to detect anomalies. Although this is a very simple mechanism, we show in this article that it is both effective and efficient in detecting anomalies. 

The proposed method, called Isolation Forest (iForest), builds an ensemble of iTrees for a given dataset; anomalies are those instances which have short average path lengths on the iTrees. There are two training parameters and one evaluation parameter in this method: the training parameters are the number of trees to build and subsampling size; the evaluation parameter is the tree height limit during evaluation. We show that iForest’s detection accuracy converges quickly with a very small number of trees; it only requires a small subsampling size to achieve high detection accuracy with high efficiency; and the different height limits are used to cater for anomaly clusters of different density. 

Apart from the key difference in using isolation as the means to detect anomalies, iForest is distinguished from existing model-based (e.g., Abe et al. [2006] and He et al. [2003]), link-based (e.g., Ghoting et al. [2004]), depth-based (e.g., Rousseeuw and Leroy [1987]), distance-based (e.g., Knorr and Ng [1998]) and density-based methods (e.g., Breunig et al. [2000]) in the follow ways. 

I The characteristic of isolation trees enables them to exploit subsampling to an extent that is not feasible in existing methods (more details are provided in Section 5.5). 

II iForest utilizes no distance or density measures to detect anomalies. This eliminates a major computational cost of distance calculation in all distance-based and density-based methods. 

III iForest has a linear time complexity with a small constant and a minimal memory requirement; it is an algorithm with constant training time and space complexities. To the best of our knowledge, the best performing existing method achieves only approximate linear time and space complexities [Angiulli and Fassetti 2009]. 

IV iForest has the capacity to scale up to handle extremely large data size and highdimensional problems with a large number of irrelevant attributes (Section 5.6). 

This article only concerns with unsupervised, nonparametric approaches for multivariate data anomaly detection and we focus on continuous-valued data only. We assume that all attributes in a dataset contribute equally to the anomaly detection and we do not deal with conditional anomalies [Song et al. 2007] in this article. 

This article is organized as follows: In Section 2, we demonstrate isolation at work using an iTree that recursively partitions data. In Section 3, we compare isolation, density and distance measures to understand their fundamental differences. In Section 4, we provide the algorithms to construct iTrees and iForest. A new anomaly score based on iTrees is also proposed. We utilize the subsampling size and evaluation height-limit to tackle the problems of swamping and masking. Section 5 empirically compares iForest with four state-of-the-art anomaly detectors; we also analyze iForest’s detection performance (i) under different parameter settings, (ii) with increasing number of dense anomalies (masking effect), (iii) when the distance between anomalies and normal points reduces (swamping effect), (iv) high dimensionality in data, and (v) when anomalies are not available in training sample. Section 6 surveys the related work, Section 7 describes possible future work, and Section 8 concludes this article. Extending from the preliminary version of this article [Liu et al. 2008a], we have enriched Section 2 with extra illustrations and new materials can be found in Sections 3, 4.5, 5.2, 5.3, 5.4, 5.5, 5.7, 6, 7, and Appendices A, B, C, D and E. 

# 2. ISOLATION AND ISOLATION TREES

In this article, the term, isolation, means “separating an instance from the rest of the instances”. In general, an isolation-based method measures individual instances’ susceptibility to be isolated; and anomalies are those that have the highest susceptibility. To realize the idea of isolation, we turn to a data structure that naturally isolates data. In randomly generated binary trees where instances are recursively partitioned, these trees produce noticeable shorter paths for anomalies since (a) in the regions occupied by anomalies, less anomalies result in a smaller number of partitions – shorter paths in a tree structure, and (b) instances with distinguishable attribute-values are more likely to be separated early in the partitioning process. Hence, when a forest of random trees collectively produce shorter path lengths for some particular points, they are highly likely to be anomalies. 

In Figures 1(a) and 1(b), we observe that a normal point, $x _ { i }$ , generally requires more partitions to be isolated. The opposite is also true for an anomaly, $x _ { o }$ , which generally requires less partitions to be isolated. In this example, partitions are generated by randomly selecting an attribute and then randomly selecting a split value between the maximum and minimum values of the selected attribute. Since recursive partitioning can be represented by a tree structure, the number of partitions required to isolate a point is equivalent to the traversal of path length from the root node to a terminating node. In this example, the path length of $x _ { i }$ is greater than the path length of $x _ { o }$ . 

Since each partition is randomly generated, individual trees are generated with different sets of partitions. We average path lengths over a number of trees to find the expected path length. Figure 1(c) shows that the average path lengths of $x _ { o }$ and $x _ { i }$ converge when the number of trees increases. Using 1000 trees, the average path lengths of $x _ { o }$ and $x _ { i }$ converge to 4.0 and 12.8, respectively. It shows that anomalies have path lengths shorter than normal instances. 

In addition to detecting scattered outliers as shown in Figure 2, iForest is also capable of detecting anomalies surrounded by normal points. Figure 2 illustrates such a scenario in which normal points form a ring shape and anomalies are at the ‘centre’ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/0871369fdc067d7d0a58f33843441f4422c2f69aaf02c4c496bd5f8152b3105f.jpg)



(a) Isolating $x _ { i }$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/9e5705b21a08d4bf99a15fa626e5b600b36bb875396fd8546ba7c6e8ad7da225.jpg)



(b) Isolating $x _ { o }$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/21c856208ab847f717f0a9645ba51562136ff13e24a49024044dbac5ec29d932.jpg)



(c) Average path lengths converge



Fig. 1. Anomalies are more susceptible to isolation and hence have short path lengths. Given a Gaussian distribution (135 points), (a) a normal point $x _ { i }$ requires twelve random partitions to be isolated; (b) an anomaly $x _ { o }$ requires only four partitions to be isolated. (c) averaged path lengths of $x _ { i }$ and $x _ { o }$ converge when the number of trees increases.


of the ring rather than on the outside. An anomaly score contour with two contour lines of 0.7 from an iForest is shown in the figure. The anomalies have anomaly scores above 0.7 and normal points under 0.7. Anomaly score formulation will be detailed in Section 4.3. 

Definition 1 (Isolation Tree). Let $T$ be a node of an isolation tree. $T$ is either an external-node with no child, or an internal-node with one test and exactly two daughter nodes $( T _ { l } , T _ { r } )$ . A test at node $T$ consists of an attribute $q$ and a split value $p$ such that the test $q < p$ determines the traversal of a data point to either $T _ { l }$ or $T _ { r }$ . 

Let $X \ = \ \{ x _ { 1 } , . . . , x _ { n } \}$ be the given dataset of a d-variate distribution. A sample of $\psi$ instances $X ^ { \prime } \subset X$ is used to build an isolation tree (iTree). We recursively divide 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/d3b90fd17d09a11fac20a0becad7e4a9a4368954f5fdb40cb719883eb6e3593a.jpg)



Fig. 2. iForest is able to detect not only outlying scattered points, it can also detect anomalies surrounded by normal points as shown above. Thirteen anomalies are separated from surrounding normal points by high anomaly scores $( > 0 . 7 )$ . Anomaly score ranges from 0 to 1 and it will be introduced in Section 4.3.



Table I. Symbols and Notations


<table><tr><td>x</td><td>a data point</td></tr><tr><td>X</td><td>a dataset of n instances</td></tr><tr><td>n</td><td>number of data points in a dataset, n = |X|</td></tr><tr><td>m</td><td>index of data point xm, m ∈ {0,..., n-1}</td></tr><tr><td>Q</td><td>a set of attributes</td></tr><tr><td>d</td><td>number of attributes, d = |Q|</td></tr><tr><td>q</td><td>an attribute</td></tr><tr><td>T</td><td>a tree or a node</td></tr><tr><td>t</td><td>number of trees</td></tr><tr><td>h(x)</td><td>returns the path length of x</td></tr><tr><td>hlim</td><td>evaluation height limit</td></tr><tr><td>ψ</td><td>subsampling size</td></tr><tr><td>l</td><td>a possible path length</td></tr><tr><td>s</td><td>an anomaly score or function that returns an anomaly score</td></tr><tr><td>k</td><td>the number of nearest neighbors</td></tr><tr><td>a</td><td>contamination level of anomalies in a dataset</td></tr><tr><td>cl</td><td>number of anomaly clusters</td></tr></table>

$X ^ { \prime }$ by randomly selecting an attribute $q$ and a split value $p$ , until either: (i) the node has only one instance or (ii) all data at the node have the same values. An iTree is a proper binary tree, where each node in the tree has exactly zero or two daughter nodes. Assuming all instances are distinct, each instance is isolated to an external node when an iTree is fully grown, in which case the number of external nodes is $\psi$ and the number of internal nodes is $\psi - 1$ ; the total number of nodes of an iTrees is $2 \psi - 1$ ; and thus the memory requirement is bounded and only grows linearly with $\psi$ . For the definitions of symbols and notations, please refer to Table I for details. 

The task of anomaly detection is to provide a ranking that reflects the degree of anomaly. Using iTrees, the way to detect anomalies is to sort data points according to 

their average path lengths; and anomalies are points that are ranked at the top of the list. We define path length as follows: 

Definition 2 (Path Length h(x) of a point x). Measured by the number of edges $_ x$ traverses an iTree from the root node until the traversal is terminated at an external node. 

We employ path length as a measure of the degree of susceptibility to isolation. 

— Short path length means high susceptibility to isolation, 

— Long path length means low susceptibility to isolation. 

A probabilistic explanation of iTree can be found in Appendix A. 

# 3. ISOLATION, DENSITY AND DISTANCE MEASURES

In this article, we assert that path-length-based isolation is more appropriate for the task of anomaly detection than the basic density and distance measures. 

Using basic density measures, the assumption is that “Normal points occur in dense regions, while anomalies occur in sparse regions”. Using basic distance measures, the basic assumption is that “Normal point is close to its neighbors and anomaly is far from its neighbors” [Chandola et al. 2009]. 

There are violations to these assumptions, for example, high density and short distance do not always imply normal instances; likewise low density and long distance do not always imply anomalies. When density or distance is measured in a local context, which is often the case, points with high density or short distance could be anomalies in the global context of the entire dataset. However, there is no ambiguity in pathlength-based isolation and we demonstrate that in the following three paragraphs. 

In density-based anomaly detection, anomalies are defined to be data points in regions of low density. Density is commonly measured as (a) the reciprocal of the average distance to the $k$ -nearest neighbors (the inverse distance) and (b) the count of points within a given fixed radius [Tan et al. 2005]. 

In distance-based anomaly detection, anomalies are defined to be data points that are distant from all other points. Two common ways to define distance-based anomaly score are (i) the distance to kth nearest neighbor and (ii) the average distance to $k$ - nearest neighbors [Tan et al. 2005]. One of the weaknesses in these density and distance measures is their inability to handle datasets with regions of different densities.1 Also, for these methods to detect dense anomaly clusters, $k$ has to be larger than the size of the largest anomaly cluster. This creates a search problem: finding an appropriate $k$ to use. Note that a large $k$ increases the computation substantially. 

On the surface, the function of an isolation measure is similar to a density measure or a distance measure, that is, isolation ranks scattered outlying points higher than normal points. However, we find that path-length-based isolation behaves differently from a density or distance measure, under data with different distributions. In Figure 3, dense points on the left (anomalies) are at the fringe of a normal cluster on the right. The path length, density (k-nn) and kthnn distance are plotted in Figures 3(a) and 3(b). We use $k = 1 0$ in both density and distance calculations. In Figure 3(a), density reports a high density for the anomaly points and low density for the normal cluster. In Figure 3(b), kthnn distance reports a small distance for the anomaly points and a slightly larger distance for the normal cluster. These results based on distance and density measures are counter-intuitive. Path length, however is 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/a794e7609c85715a618eb8a784fcabea89c4cbb8a286dc5606de8d1653cbe5d9.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/938523f2bed221e93d343b2a6fd6136f9a305368053f0686b7161895eef0c985.jpg)



(b)



Fig. 3. This example show that points with high density and short distance (dense points on the left) could well be anomalies. On the other hand, low-density points and points with long distance (the normal distribution) could also be normal instances. Note that path length is able to correctly detect the dense cluster as anomalies, by giving it shorter path length. Using a normal distribution of a dense cluster of twenty (on the left) and a thousand points (on the right), we compare path length with (a) density (k-nn) and (b) kthnn distance, $k = 1 0$ .


able to address this situation by giving the isolated dense points shorter path lengths. The main reason for this is that path length is grown in adaptive context, in which the context of each partitioning is different, from the first partition (the root node) in the context of the entire dataset, to the last partition (the leaf node) in the context of local data-points. However, density (k-nn) and kthnn distance only concern with k neighbors (local context) and fail to take the context of the entire dataset into consideration. 

In summary, we have compared three fundamental approaches to detect anomalies; they are isolation, density and distance. We find that the isolation measure (path length) is able to detect both clustered and scattered anomalies; whereas both distance and density measures can only detect scattered anomalies. While there are many ways to enhance the basic distance and density measures, the isolation measure is better because no further “adjustment” to the basic measure is required to detect both clustered and scattered anomalies. 

# 4. ANOMALY DETECTION USING IFOREST

In this section, we describe the detail mechanism of iForest and formulate an anomaly score that is meaningful for anomaly detection. Also, we explain why using small subsamples brings about better isolation models and examine the changes of detection behavior by adjusting the evaluation height-limit. 

Anomaly detection using iForest is a two-stage process. The first (training) stage builds isolation trees using subsamples of the given training set. The second (evaluation) stage passes test instances through isolation trees to obtain an anomaly score for each instance. 

# 4.1 Training Stage

In the training stage, iTrees are constructed by recursively partitioning a subsample $X ^ { \prime }$ until all instances are isolated. Details of the training stage can be found in Algorithms 1 and 2. Each iTree is constructed using a subsample $X ^ { \prime }$ randomly selected without replacement from $X$ , $X ^ { \prime } \subset X$ . 


Algorithm 1 : iForest(X , t, ψ)


Inputs: $X$ - input data, $t$ - number of trees, $\psi$ - subsampling size  
Output: a set of $t$ iTrees  
1: Initialize Forest  
2: for $i = 1$ to $t$ do  
3: $X' \gets \text{sample}(X, \psi)$ 4: Forest $\leftarrow$ Forest $\cup$ iTree(X')  
5: end for  
6: return Forest 

There are two input parameters to the iForest algorithm in Algorithm 1. They are the subsampling size $\psi$ and the number of trees $t ;$ and the effects of the parameters are given as follows. 

Subsampling Size. $\psi$ controls the training data size. We find that when $\psi$ increases to a desired value, iForest detects reliably and there is no need to increase $\psi$ further because it increases processing time and memory size without any gain in detection accuracy. As we assume that anomalies are “few” and “different”, normal points are also assumed to be “many” and “similar”. Under these assumptions, a small subsampling size is enough for iForest to distinguish anomalies from normal points. 

Algorithm 2: iTree(X')  
Inputs: $X'$ - input data  
Output: an iTree  
1: if $X'$ cannot be divided then  
2: return exNode{Size <- |X'|}  
3: else  
4: let $Q$ be a list of attributes in $X'$ 5: randomly select an attribute $q \in Q$ 6: randomly select a split point $p$ between the max and min values of attribute $q$ in $X'$ 7: $X_{l} \gets filter(X', q < p)$ 8: $X_{r} \gets filter(X', q \geq p)$ 9: return inNode{Left <- iTree(X_{l}), Right <- iTree(X_{r}), SplitAtt <- q, SplitValue <- p}  
10: end if 

Empirically, we also find that setting $\psi$ to $2 ^ { 8 }$ or 256 generally is enough to perform anomaly detection across a wide range of data. Unless otherwise specified, we use $\psi =$ 256 as the default value for our experiment. An analysis on the effect of subsampling size can be found in Section 5.5, which shows that the detection performance is near optimal at this default setting and insensitive to a wide range of $\psi$ . 

Number of Trees t controls the ensemble size. We find that path lengths usually converge well before $t = 1 0 0$ . Unless otherwise specified, we use $t = 1 0 0$ as the default value in our experiment. 

At the end of the training process, a collection of trees is returned and is ready for evaluation. The worse-case time complexity of training an iForest is $O ( t \psi ^ { 2 } )$ and the space complexity is $O ( t \psi )$ . 

# 4.2 Evaluation Stage

Algorithm 3: PathLength(x, T, hlim, e)  
Inputs: x - an instance, T - an iTree, hlim - height limit, e - current path length; to be initialized to zero when first called  
Output: path length of x  
1: if T is an external node or e ≥ hlim then  
2: return e + c(T.size) {c(.) is defined in Equation 1}  
3: end if  
4: a ← T.splitAtt  
5: if $x_a < T.\text{splitValue}$ then  
6: return PathLength(x, T.left, hlim, e + 1)  
7: else {x_a ≥ T.splitValue}  
8: return PathLength(x, T.right, hlim, e + 1)  
9: end if 

In the evaluation stage, as implemented in Algorithm 2, a single path length $h ( x )$ i s derived by counting the number of edges e from the root node to an external node as instance $_ x$ traverses through an iTree. When the traversal reaches a predefined height 


Table II. List of Equivalent Structure and Operations in iTree and Binary Search Tree (BST)


<table><tr><td>iTree</td><td>BST</td></tr><tr><td>Proper binary trees</td><td>Proper binary trees</td></tr><tr><td>External node termination</td><td>Unsuccessful search</td></tr><tr><td>Not applicable</td><td>Successful search</td></tr></table>

limit hlim, the return value is $e$ plus an adjustment $c ( S i z e )$ . This adjustment accounts for estimating an average path length of a random subtree that could be constructed using data of Size beyond the tree height limit. When $h ( x )$ is obtained for each tree of the ensemble, an anomaly score is computed. The anomaly score and the adjustment $c ( S i z e )$ are to be defined in the next subsection. The worse-case time complexity of the evaluation process is $O ( n t \psi )$ , where $n$ is the testing data size. Details of the evaluation stage can be found in Algorithm 3. 

# 4.3 Anomaly Score

An anomaly score is required for any anomaly detection method. The difficulty in deriving such a score from $h ( x )$ is that while the maximum possible height of iTree grows in the order of $\psi$ , the average height grows in the order of log $\psi$ . When required to visualize or compare path lengths from models of different subsampling sizes, normalization of $h ( x )$ by any of these terms either is not bounded or cannot be directly compared. Thus, a normalized anomaly score is needed for the aforementioned purposes. 

Since iTrees have an equivalent structure to Binary Search Tree or BST (see Table II), the estimation of average $h ( x )$ for external node terminations is the same as that of the unsuccessful searches in BST. We borrow the analysis from BST to estimate the average path length of iTree. Given a sample set of $\psi$ instances, Section 10.3.3 of Preiss [1999] gives the average path length of unsuccessful searches in BST as: 

$$
c (\psi) = \left\{ \begin{array}{l l} 2 H (\psi - 1) - 2 (\psi - 1) / \psi & \text {f o r} \psi > 2, \\ 1 & \text {f o r} \psi = 2, \\ 0 & \text {o t h e r w i s e}, \end{array} \right. \tag {1}
$$

where $H ( i )$ is the harmonic number and it can be estimated by ln(i) + 0.5772156649 (Euler’s constant). As $c ( \psi )$ is the average of $h ( x )$ given $\psi$ , we use it to normalize $h ( x )$ . The anomaly score s of an instance $_ x$ is defined as: 

$$
s (x, \psi) = 2 ^ {- \frac {E (h (x))}{c (\psi)}}, \tag {2}
$$

where $E ( h ( x ) )$ is the average of $h ( x )$ from a collection of iTrees. The following conditions provide three special values of the anomaly score: 

(a) when $E ( h ( x ) ) \to 0$ , $s \to 1$ ; 

(b) when $E ( h ( x ) ) \to \psi - 1$ , $s \to 0$ ; and 

(c) when $E ( h ( x ) ) \to c ( \psi )$ , $s \to 0 . 5$ . 

Figure 4 illustrates the relationship between $E ( h ( x ) )$ and s, and the range of values are $0 < s \leq 1$ and $0 < h ( x ) \leq \psi - 1$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/20002f635baa118aac1b1a6340e8a2519e87f1c7ae35ecef695efdae49f0697f.jpg)



E((x))



Fig. 4. The relationship of expected path length $E ( h ( x ) )$ and anomaly score s. $c ( \psi )$ is the average path length as defined in Eq. (1). If the expected path length $E ( h ( x ) )$ is equal to the average path length $c ( \psi )$ , then $s = 0 . 5$ , regardless of the value of $\psi$ .


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/0bf1104ac53481440b4c696109c68ab057f4526f190c486bdded1d17af8d7b9e.jpg)



Fig. 5. Anomaly score contour of iForest for a Gaussian distribution of sixty-four points. Contour lines for s = 0.5, 0.6, 0.7 are illustrated. Potential anomalies can be identified as points where $s > 0 . 6$ .


Using the anomaly score s, we are able to make the following assessment: 

(i) If instances return s very close to 1, then they are definitely anomalies, 

(ii) If instances have s much smaller than 0.5, then they are quite safe to be regarded as normal instances, and 

(iii) If all the instances return $s \approx 0 . 5$ , then the entire sample does not really have any distinct anomaly. 

A contour of the anomaly score can be produced by passing a lattice sample through iForest, facilitating a detailed analysis of the detection result. Figure 5 shows an example of such a contour, in order to visualize and identify anomalies in the instance 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/066a8fef40219cf342eb9e48fa26e5e65e1b46a38550743fd51a31951394608a.jpg)



(a) Original sample



(4096 instances)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/fc610af177fb22f0ff9745cc293425818ee3a4b73323f5cc4dedc3365146ef7e.jpg)



(b) Sub-sample



(128 instances)



Fig. 6. Using an artificially generated dataset to demonstrate the effects of swamping and masking. Figure 6(a) shows the original data generated by Mulcross $( n = 4 0 9 6$ , $a = 0 . 1$ , $c l = 2$ , D = 0.8, d = 2) and Figure 6(b) shows a subsample of the original data. Circles (◦) denote normal instances and triangles $( \triangle )$ denote anomalies.


space. Using the contour, we can clearly identify three points, where $s > 0 . 6$ , which are the potential anomalies. 

# 4.4 Small Subsamples Build Better Isolation Models

The problems of swamping and masking have been studied extensively in anomaly detection [Murphy 1951]. Swamping refers to situations where normal instances are wrongly identifying as anomalies. It happens when the number of normal instances increases or they become more scattered. Masking, on the other hand, is the existence of too many anomalies concealing their own presence. It happens when anomaly clusters become large and dense. Under these circumstances, many anomaly detectors break down. Note that both swamping and masking effects are results of too many data for the purpose of anomaly detection. 

iForest is able to build a model by using multiple subsamples to reduce the effects of swamping and masking. We find that each subsample of a small size builds a better performing iTree than that from the entire dataset. This is because subsamples have fewer normal points “interfering” with anomalies; thus, making anomalies easier to isolate. 

To illustrate how subsampling reduces the effects of masking and swamping, Figure 6(a) shows a dataset of 4096 instances generated by Mulcross data generator [Rocke and Woodruff 1996]. We deliberately set two rather large and dense anomaly clusters close to a large cluster of normal points to illustrate the effects of masking and swamping. There are interfering normal points surrounding the anomaly clusters, and the anomaly clusters are denser than the normal cluster. Figure 6(b) shows a subsample of 128 instances of the original data. The anomaly clusters are clearly identifiable in the subsample. Those “spurious” normal instances surrounding the two anomaly clusters, which causes the swamping effect, have been cleared out; and the data size of anomaly clusters in Figure 6(a), which causes the masking effect, becomes smaller as shown in Figure 6(b). The net effect is that they make the anomaly clusters easier to isolate. When using the entire set in Figure 6(a), iForest reports an AUC of 0.67. When using a subsampling size of 128 and 256, iForest achieves an AUC of 0.91 and 0.83, respectively. The result shows that iForest is excellent in handling the effects swamping 

and masking through significantly reduced subsamples. Note that anomalies are still denser than normal points even under subsampling as shown in Figure 6(b); and they still evade detection from distance- and density-based methods. In the next section, we will see how iForest can make use of the evaluation height limit to further handle dense anomaly clusters. 

# 4.5 Adjusting the Granularity of Anomaly Scores

In anomaly detection, a decision needs to be made to decide whether an isolated data cluster is abnormal or its surrounding points are. We show in this section that Isolation Forest is able to detect in either case by changing the tree height limit parameter at the evaluation stage. Note that adjusting the height limit at evaluation stage does not alter the trained model and it does not require a retraining of the model. Using a dataset generated by Mulcross data generator, in Figure 7, two anomaly score contours are illustrated with different height limits, that is, $h l i m = 1$ and 6. The data generated has a sparse cluster much larger than a small dense cluster. It can be noticed that at a higher height limit, that is, hlim = 6, scattered points surrounding the large and small clusters have higher anomaly scores than those of the core points of both clusters. In this setting, scatter points surrounding both large and small clusters are considered as anomalies. When $h l i m = 1$ , the entire small dense cluster have higher anomaly scores, leading them to be identified as anomalies. The effect of using a lower height limit can be described as lowering the granularity of anomaly scores, which higher height limit provides higher granularity to detect scatter points that surround data clusters. This change of granularity brings about an advantage in detecting dense anomalies, which we shall see in Section 5.3. 

In the normal usage of iForest, the default value of evaluation height limit is set to maximum, that is, $\psi - 1$ , so that the anomaly score has the highest granularity. Unless otherwise specified, the evaluation tree height is set to the maximum by default throughout this article. 

Summary. We have described the process of anomaly detection using iForest, a realization of anomaly detection by isolation, and provided a meaningful anomaly score formulation based on path length. We also have analyzed and explained why iForest produces a better performing model using a small subsampling size and provides different levels of detection granularity by adjusting the tree height limit during the evaluation stage. 

# 5. EMPIRICAL EVALUATION

This section presents the detailed results for seven sets of experiment designed to evaluate iForest and also compare with four stat-of-the-art anomaly detectors. Section 5.1 presents the datasets used in this section. In Section 5.2, we present two experiments for benchmark evaluation. In the first experiment, two well-known statistical datasets are used to verify the anomaly detection ability of each of the detectors. This experiment demonstrates the behaviors of these detectors. In the second experiment, we compare iForest with other detectors using twelve datasets that are previously used to evaluate anomaly detectors in the literature. In Section 5.3, the third experiment examines the breakdown characteristic of all anomaly detectors, due to masking, under size-increasing dense anomaly clusters. We also examine the different evaluation height limits and their effects on the breakdown characteristic of iForest. In Section 5.4, the fourth experiment examines the breakdown characteristic, due to swamping, when anomalies come close to normal points (swamping effect). In Section 5.5, the fifth experiment examines the impact of different subsampling sizes on iForest. The results provide insights as to what subsampling size should be used 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/9ed187f909c17d835c2adc9d5623d48fbf1a70a391f040877e66a52e17b33cbc.jpg)



(a) $h l i m = 6$



points surrounding both clusters are treated as anomalies.



Note that there is a contour line of O.55 inside the small dense cluster.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/2c7837d37487f7aab3cfb80fd8cd5156cc2dd45d60100044d977553c933b4827.jpg)



(b) $h l i m = 1$



the small isolated cluster and the surrounding points of the large cluster are treated as anomalies.



Fig. 7. Adjusting the evaluation height limit changes the granularity of the anomaly score s, which helps to modify the detection behavior of Isolation Forest. Using a dataset generated by Mulcross $n = 4 0 9 6$ , $a =$ $0 . 0 6 , c l = 1 , D = 1 , d = 2 )$ , (a) when the evaluation height limit is set to $h l i m = 6$ , both the large sparse cluster (normal instances) and small dense cluster (anomalies) are encircled by contour line $s = 0 . 5 5$ . Under this setting, scatter points surrounding both clusters are considered anomalies (having $s < 0 . 5 5 )$ . (b) When $h l i m = 1$ , only the sparse large cluster (normal instances) has a contour line of $s = 0 . 5$ and there is no contour line in the small dense cluster. The small dense cluster is now considered as anomalies.


and its effects on detection performance. We also demonstrate that the training time complexity is constant when the subsampling size and ensemble size are fixed. In Section 5.6, the sixth experiment investigates iForest’s ability to handle highdimensional data; we reduce the attribute space before the tree construction by 

using a simple uni-variate test. We aim to find out whether this simple mechanism is able to improve iForest’s detection performance in high dimensional spaces. In many situations, anomaly data are hard to obtain; in Section 5.7, the seventh experiment examines iForest’s performance when only normal instances are available for training. 

For all the experiments, actual CPU time and Area Under Curve (AUC) are reported. Anomaly scores from all data points are used in AUC calculation. AUC is equivalent to the probability of an anomaly detector in scoring anomalies higher than normal points. Since AUC is cutoff independent, it measures detection accuracy regardless of the number of anomalies in datasets. AUC in our experiments are calculated by a standard performance analysis package “ROCR” [Sing et al. 2005] in $\mathrm { R ^ { 2 } }$ . The procedure to calculate AUC for anomaly detection is provided in Appendix E. All experiments are conducted as single-threaded jobs processed at 2.3 GHz in a Linux cluster3. 

The four state-of-the-art anomaly detectors used in experiments are ORCA [Bay and Schwabacher 2003], one-class SVM [Scholkopf et al. 2001], LOF [Breunig et al. 2000] ¨ and Random Forests (RF) [Shi and Horvath 2006]. 

ORCA is a $k$ -Nearest Neighbor (k-nn) based method, where the largest demand of processing time comes from the distance calculation of $k$ nearest neighbors. Using sample randomization together with a simple pruning rule, ORCA is able to cut down the complexity of $O ( n ^ { 2 } )$ to near linear time [Bay and Schwabacher 2003]. 

In ORCA, the parameter $k$ determines the number of nearest neighbors, increasing $k$ also increases the runtime. We use ORCA’s default setting of $k = 5$ in our experiments unless otherwise specified. The parameter $N$ determines how many anomalies are to be reported. If $N$ is small, ORCA increases the running cut-off rapidly and pruning off more searches, resulting in a much faster runtime. However, it would be unreasonable to set $N$ below the number of anomalies due to AUC’s requirement to report anomaly scores for every instances. Since choosing $N$ has an effect on runtime and the number of anomalies is not supposed to be known in the training stage, we will use a reasonable value $\begin{array} { r } { N = \frac { n } { 8 } } \end{array}$ unless otherwise specified.4 In reporting processing time, we report the total training and testing time, but omit the pre-processing time “dprep” from ORCA. 

For one-class SVM, we use the commonly used Radial Basis Function kernel and inverse width parameter estimated by the method suggested in Caputo et al. [2002]. For LOF, a well-known density-based method, we use a commonly used setting of $k =$ 10 in our experiments. We also include RF, since this is also a tree ensemble algorithm. For RF, we use $t = 1 0 0$ and other parameters in their default values. Because RF is a supervised learner, we follow the exact instruction as in Shi and Horvath [2006] to generate synthetic data as the alternative class. The instances for the alternative class are generated by uniformly sampling random points valued between the maximum and minimum of every attribute. A proximity measure between every pair of instances is calculated after decision trees are being constructed, and anomalies are instances whose proximities to all other instances in the data are small. 

For algorithms that have random elements, their results are reported using an average of ten runs. Such algorithms are ORCA, Random Forest and iForest. 


Table III. Properties of the Data Used in the Experiments


<table><tr><td></td><td>n</td><td>d</td><td>anomaly class</td></tr><tr><td>Http (KDDCUP99)</td><td>567497</td><td>3</td><td>attack (0.4%)</td></tr><tr><td>ForestCover</td><td>286048</td><td>10</td><td>class 4 (0.9%) vs. class 2</td></tr><tr><td>Mulcross</td><td>262144</td><td>4</td><td>2 clusters (10%)</td></tr><tr><td>Smtp (KDDCUP99)</td><td>95156</td><td>3</td><td>attack (0.03%)</td></tr><tr><td>Shuttle</td><td>49097</td><td>9</td><td>classes 2,3,5,6,7 (7%)</td></tr><tr><td>Mammography</td><td>11183</td><td>6</td><td>class 1 (2%)</td></tr><tr><td>Anthyroid</td><td>6832</td><td>6</td><td>classes 1, 2 (7%)</td></tr><tr><td>Satellite</td><td>6435</td><td>36</td><td>3 smallest classes (32%)</td></tr><tr><td>Pima</td><td>768</td><td>8</td><td>pos (35%)</td></tr><tr><td>Breastw</td><td>683</td><td>9</td><td>malignant (35%)</td></tr><tr><td>Arrhythmia</td><td>452</td><td>274</td><td>classes 03,04,05,07, 08,09,14,15 (15%)</td></tr><tr><td>Ionosphere</td><td>351</td><td>32</td><td>bad (36%)</td></tr><tr><td>hbk</td><td>75</td><td>4</td><td>14 points (19%)</td></tr><tr><td>wood</td><td>20</td><td>6</td><td>6 instances (30%)</td></tr></table>


$n$ is the number of instances, and $d$ is the number of dimensions, and the percentage in bracket indicates the percentage of anomalies. 


# 5.1 Datasets

We use two statistical datasets hbk and wood [Rousseeuw and Leroy 1987] for the first experiment. As for other performance analysis and evaluation, eleven natural datasets plus a synthetic dataset are used. They are selected because they contain known anomaly classes that will be used as the ground truth; and these datasets have been used in the literature to evaluate anomaly detectors in similar settings. They include: the two biggest data subsets (Http and Smtp) of KDD CUP 99 network intrusion data as used in Yamanishi et al. [2000], Annthyroid, Arrhythmia, Wisconsin Breast Cancer (Breastw), Forest Cover Type (ForestCover), Ionosphere, Pima, Satellite, Shuttle [Asuncion and Newman 2007], Mammography5 and Mulcross [Rocke and Woodruff 1996]. Their previous usages can be found in [Abe et al. 2006; Bay and Schwabacher 2003; He et al. 2005; Lazarevic and Kumar 2005; Williams et al. 2002; Yamanishi et al. 2000]. Since we are only interested in continuous-valued attributes in this article, all nominal and binary attributes are removed. The synthetic data generator, Mulcross generates a multivariate normal distribution with a user-specified number of anomaly clusters. In our experiments, the basic setting for Mulcross is as following: number of points $n = 2 6 2 1 4 4$ , contamination ratio $a = 1 0 \%$ (the number of anomalies over the total number of points), distance factor $D = 2$ (distance between the center of normal cluster and the centers of anomaly clusters), the number of dimensions $d = 4$ , and number of anomaly clusters $c l = 2$ . This setting is used unless otherwise stated. An example of the Mulcross data can be found in Figure 6. Table III provides the properties of all datasets and information on anomaly classes sorted by the size of data in descending order. The treatment of using minor classes as anomalies is adopted from previous works in a similar setting, for example, Abe et al. [2006]. 

<table><tr><td>rank#</td><td>iForest</td><td>Orca</td><td>SVM</td><td>LOF</td><td>RF</td></tr><tr><td>1</td><td>14</td><td>14</td><td>1</td><td>14</td><td>12</td></tr><tr><td>2</td><td>12</td><td>12</td><td>3</td><td>47</td><td>14</td></tr><tr><td>3</td><td>13</td><td>11</td><td>4</td><td>68</td><td>13</td></tr><tr><td>4</td><td>11</td><td>13</td><td>7</td><td>16</td><td>11</td></tr><tr><td>5</td><td>10</td><td>7</td><td>10</td><td>61</td><td>4</td></tr><tr><td>6</td><td>4</td><td>47</td><td>11</td><td>34</td><td>9</td></tr><tr><td>7</td><td>7</td><td>4</td><td>12</td><td>53</td><td>1</td></tr><tr><td>8</td><td>1</td><td>3</td><td>13</td><td>12</td><td>10</td></tr><tr><td>9</td><td>2</td><td>1</td><td>14</td><td>52</td><td>7</td></tr><tr><td>10</td><td>8</td><td>10</td><td>16</td><td>42</td><td>6</td></tr><tr><td>11</td><td>9</td><td>6</td><td>43</td><td>37</td><td>3</td></tr><tr><td>12</td><td>3</td><td>70</td><td>44</td><td>75</td><td>8</td></tr><tr><td>13</td><td>5</td><td>53</td><td>47</td><td>44</td><td>2</td></tr><tr><td>14</td><td>6</td><td>25</td><td>49</td><td>36</td><td>5</td></tr><tr><td>15</td><td>47</td><td>68</td><td>60</td><td>31</td><td>43</td></tr><tr><td>16</td><td>52</td><td>43</td><td>68</td><td>70</td><td>22</td></tr><tr><td>17</td><td>68</td><td>8</td><td>2</td><td>62</td><td>61</td></tr><tr><td>18</td><td>53</td><td>2</td><td>5</td><td>30</td><td>20</td></tr><tr><td>19</td><td>43</td><td>62</td><td>6</td><td>35</td><td>38</td></tr><tr><td>20</td><td>60</td><td>5</td><td>8</td><td>43</td><td>74</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/1552b9efd9a6b83ea2025a455c1f65c50343af0d6974e1fca80cb1f0dc493d20.jpg)



Fig. 8. (left) Anomaly ranking of the hbk dataset, bold-faced datum indexes are actual anomalies. (right) Visualization of hbk data with its first two principle components, datum 1 to 10 are located at the bottom right corner as a dense cluster, datum 11 to 14 are located top right corner as scattered points.


It is assumed that anomaly labels are unavailable in the training stage. Anomaly labels are only used to compute the performance measure AUC after the evaluation stage. 

# 5.2 Empirical Comparison of iForest, ORCA, SVM, LOF and Random Forests

This section consists of two experiments. In the first experiment, using two previously used statistical datasets, hbk and wood [Rousseeuw and Leroy 1987], we examine the basic behavior of each anomaly detector. In the second experiment, we evaluate the performance of each detector in terms of AUC and processing time. 

Statistical Datasets. Our first statistical dataset is the hbk dataset, it consists of 75 instances of which 14 are anomalies. Anomalies comprises of two small clusters with one more scattered than the other. Figure 8 shows the top 20 anomalies from five anomaly detectors and a plot of the first two principle components6 established from the original four attributes. The result shows that iForest and RF are the only two detectors that have ranked all the anomalies at the top of the list. 

Our second statistical dataset is the wood dataset, it consists of 20 instances of which 6 are anomalies. Anomalies are all in a smaller cluster. Figure 9 shows the top 10 instances ranked by all anomaly detectors and a two dimensional plot of two principle components of the original 6 dimensions. ORCA and LOF identify all four anomalies correctly, while iForest has misranked one instance and RF performs poorly in this dataset. 

Overall, iForest is the only anomaly detector that performs equally well in these two statistical datasets. 

<table><tr><td>rank#</td><td>iForest</td><td>Orca</td><td>SVM</td><td>LOF</td><td>RF</td></tr><tr><td>1</td><td>19</td><td>19</td><td>10</td><td>19</td><td>11</td></tr><tr><td>2</td><td>8</td><td>8</td><td>11</td><td>8</td><td>10</td></tr><tr><td>3</td><td>10</td><td>6</td><td>12</td><td>6</td><td>13</td></tr><tr><td>4</td><td>4</td><td>4</td><td>19</td><td>4</td><td>8</td></tr><tr><td>5</td><td>6</td><td>10</td><td>1</td><td>7</td><td>7</td></tr><tr><td>6</td><td>20</td><td>7</td><td>2</td><td>10</td><td>4</td></tr><tr><td>7</td><td>12</td><td>12</td><td>3</td><td>12</td><td>12</td></tr><tr><td>8</td><td>7</td><td>11</td><td>4</td><td>18</td><td>9</td></tr><tr><td>9</td><td>11</td><td>9</td><td>5</td><td>13</td><td>19</td></tr><tr><td>10</td><td>13</td><td>13</td><td>6</td><td>11</td><td>6</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/557c2cb56b061181d351ef215c883984b7e16e10b16b10326f596eb55e4f436b.jpg)



Fig. 9. (left) Anomaly ranking of the wood dataset, bold-faced datum indexes are actual anomalies. (right) Visualization of the wood data with its two principle components, datum 4, 6, 8, 19 are located on the right-hand side as dense points.


Performance Evaluation. The aim of the second experiment is to compare iForest with ORCA, LOF, SVM, and RF in terms of AUC and processing time. Table IV reports the AUC score and the actual runtime for all methods. From the table, we observe that iForest compares favorably to all the other methods in terms of AUC and processing time. In particular, iForest is fastest and the most accurate for datasets larger than one thousand points. The only exception is the ForestCover dataset as shown in Table IV(a) in which SVM has a slightly better AUC compared to iForest(0.03 difference in AUC). 

Note that the difference in execution time is huge between iForest, ORCA, SVM and LOF, especially in large datasets; this is due to the fact that iForest is not required to compute pair-wise distances as in ORCA and LOF and kernel optimization as in SVM. Note that LOF has an extended runtime and RF has high memory requirements; they fail to run on large datasets. 

In terms of AUC, iForest compares favorably to ORCA in nine out of the twelve datasets, SVM eleven out of twelve, LOF seven out of eight, and RF four out of four. In terms of processing time, iForest is superior in datasets larger than one thousand points as compared with ORCA and SVM and iForest is better in all the datasets as compared to LOF and RF. 

The performance of iForest is stable in a wide range of t. Using the two datasets of the greatest dimensionality, Figure 10 shows that AUC converges at a small t. The full result is available at Appendix B. Since increasing $t$ also increases processing time, the early convergence of AUC suggests that iForest’s execution time reported earlier can be further reduced if $t$ is tuned to a dataset. 

As for the Http and Mulcross datasets, due to the large anomaly-cluster size and the fact that anomaly clusters have an equal or higher density as compared to the normal instances (i.e., the masking effect), ORCA reports a result poorer than random guessing on these datasets. We also experiment ORCA on these datasets using a much higher value of $k$ (where $k = 1 5 0 _ { , }$ ), however the detection performance is similar. This highlights a problematic assumption in ORCA and the other similar $k$ -nn-based methods: they can only detect low-density anomaly clusters of data size smaller than $k$ . Increasing $k$ may solve the problem, but it is not practical in highvolume setting due to the increase in the processing time and the need to find an appropriate $k$ . 

# Table IV.

iForest performs favorably to ORCA and SVM in terms of (a) AUC and (b) processing time, especially for those large datasets where $n > 1 0 0 0$ . Boldfaced are best performance. iForest is significantly faster than ORCA and SVM for large datasets where $n > 1 0 0 0$ . We do not have the full results for LOF and RF because: (1) LOF has a high computation complexity and is unable to complete the largest dataset within two weeks; (2) RF has a huge memory requirement, which requires system memory of $( 2 \breve { n } ) ^ { 2 }$ to produce proximity matrix in unsupervised learning settings. 

<table><tr><td rowspan="2"></td><td colspan="5">AUC</td></tr><tr><td>iForest</td><td>ORCA</td><td>SVM</td><td>LOF</td><td>RF</td></tr><tr><td>Http (KDDCUP99)</td><td>1.00</td><td>0.36</td><td>0.90</td><td>*</td><td>**</td></tr><tr><td>ForestCover</td><td>0.87</td><td>0.83</td><td>0.90</td><td>0.57</td><td>**</td></tr><tr><td>Mulcross</td><td>0.96</td><td>0.33</td><td>0.59</td><td>0.59</td><td>**</td></tr><tr><td>Smtp (KDDCUP99)</td><td>0.89</td><td>0.80</td><td>0.78</td><td>0.32</td><td>**</td></tr><tr><td>Shuttle</td><td>1.00</td><td>0.60</td><td>0.79</td><td>0.55</td><td>**</td></tr><tr><td>Mammography</td><td>0.84</td><td>0.77</td><td>0.65</td><td>0.67</td><td>**</td></tr><tr><td>Anthyroid</td><td>0.84</td><td>0.68</td><td>0.63</td><td>0.72</td><td>**</td></tr><tr><td>Satellite</td><td>0.73</td><td>0.65</td><td>0.61</td><td>0.52</td><td>**</td></tr><tr><td>Pima</td><td>0.67</td><td>0.71</td><td>0.55</td><td>0.49</td><td>0.65</td></tr><tr><td>Breastw</td><td>0.98</td><td>0.98</td><td>0.66</td><td>0.37</td><td>0.97</td></tr><tr><td>Arrhythmia</td><td>0.81</td><td>0.78</td><td>0.71</td><td>0.73</td><td>0.60</td></tr><tr><td>Ionosphere</td><td>0.83</td><td>0.92</td><td>0.71</td><td>0.89</td><td>0.85</td></tr></table>


(a) AUC performance


<table><tr><td rowspan="3"></td><td colspan="7">Time (seconds)</td></tr><tr><td colspan="3">iForest</td><td>ORCA</td><td>SVM</td><td>LOF</td><td>RF</td></tr><tr><td>Train</td><td>Eval.</td><td>Total</td><td></td><td></td><td></td><td></td></tr><tr><td>Http</td><td>0.25</td><td>15.33</td><td>15.58</td><td>9487.47</td><td>35872.09</td><td>*</td><td>**</td></tr><tr><td>ForestCover</td><td>0.76</td><td>15.57</td><td>16.33</td><td>6995.17</td><td>9737.81</td><td>224380.19</td><td>**</td></tr><tr><td>Mulcross</td><td>0.26</td><td>12.26</td><td>12.52</td><td>2512.20</td><td>7342.54</td><td>156044.13</td><td>**</td></tr><tr><td>Smtp</td><td>0.14</td><td>2.58</td><td>2.72</td><td>267.45</td><td>986.84</td><td>24280.65</td><td>**</td></tr><tr><td>Shuttle</td><td>0.30</td><td>2.83</td><td>3.13</td><td>156.66</td><td>332.09</td><td>7489.74</td><td>**</td></tr><tr><td>Mammography</td><td>0.16</td><td>0.50</td><td>0.66</td><td>4.49</td><td>10.8</td><td>14647.00</td><td>**</td></tr><tr><td>Anththyroid</td><td>0.15</td><td>0.36</td><td>0.51</td><td>2.32</td><td>4.18</td><td>72.02</td><td>**</td></tr><tr><td>Satellite</td><td>0.46</td><td>1.17</td><td>1.63</td><td>8.51</td><td>8.97</td><td>217.39</td><td>**</td></tr><tr><td>Pima</td><td>0.17</td><td>0.11</td><td>0.28</td><td>0.06</td><td>0.06</td><td>1.14</td><td>4.98</td></tr><tr><td>Breastw</td><td>0.17</td><td>0.11</td><td>0.28</td><td>0.04</td><td>0.07</td><td>1.77</td><td>3.10</td></tr><tr><td>Arrhythmia</td><td>2.12</td><td>0.86</td><td>2.98</td><td>0.49</td><td>0.15</td><td>6.35</td><td>2.32</td></tr><tr><td>Ionosphere</td><td>0.33</td><td>0.15</td><td>0.48</td><td>0.04</td><td>0.04</td><td>0.64</td><td>0.83</td></tr></table>


(b) Actual processing time 



* Execution time takes more than two weeks 



** Out of memory 


# 5.3 Breakdown Analysis with Data-Size-Increasing Anomaly Clusters (Masking Effect)

In this section, we examine iForest’s breakdown characteristic in conjunction with its ability to alter the detection behavior by setting different evaluation height limits. For comparison, we also examine the breakdown characteristics of the four anomaly detectors introduced in the beginning of this section. 

Using the Mulcross data generator to generate 4096 normal instances with anomalies of different contamination levels and different numbers of anomaly clusters, we examine the detection accuracy (AUC) of all the detectors. AUC generally drops as the contamination level increases—the rate the AUC drops indicates how quickly an 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/9cc5576236c35b7d51c6dbc73acd76e914157aac26d8d8b73f3e963442d4d20b.jpg)



(a)Arrhythmia


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/70dbdf2b9f1ef0ba18baf3ab2429a4364ff3bb24546bdc70eaef709793439a8e.jpg)



(b) Satellite



Fig. 10. Detection performance AUC (y-axis) converges at a small t (x-axis).


anomaly detector breaks down under the condition. The contamination level ranges between $a = 0 . 0 2$ and $a = 0 . 5$ . 

In Figure 11(a), all the other four anomaly detectors have significantly lower detection performance than iForest throughout the entire range of contamination, though some hold up better than the others as the contamination level increases. The dense anomaly clusters mislead the other anomaly detectors more than iForest—most of them break down with very low detection performance before the contamination level even reaches $a = 0 . 1$ ; iForest is more robust and it breaks downs more gradually as the contamination level increases. Note that the problem with ten anomaly clusters is an easier problem than the one with only one anomaly cluster. It is because the same number of anomalies are now grouped into ten clusters rather than concentrated on the one cluster at the same contamination level. iForest almost maintains its detection performance for the entire contamination range. However, this only has a marginal effect on the other four detectors, the high volume and high density of the anomaly clusters still pose difficulties. 

For iForest, in Figure 11(b), we find that setting a lower evaluation height limit is effective in handling dense anomaly clusters. iForest obtains its best performance using $h l i m = 1$ . It is because iForest uses the coarsest granularity to detect clustered anomalies. 

# 5.4 Breakdown Analysis with Local Anomalies (Swamping Effect)

When anomalies become too close to normal instances, anomaly detectors break down due to the proximity of anomalies. To examine the robustness of different detectors against local anomalies, we generate anomalies with various distances from a normal cluster in the context of two normal clusters of different densities. We use a distance factor $\begin{array} { r } { = { \frac { \mathit { l } } { r } } } \end{array}$ , where $l$ is the distance between anomaly cluster and the center of a normal cluster and $r$ is the radius of the normal cluster. When the distance factor equals to one, the anomaly cluster is located right at the edge of the dense normal cluster. In this evaluation, LOF and ORCA are given $k = 1 5$ so that $k$ is larger than the size of largest anomaly cluster. Random Forest and SVM do not do well in this analysis. For clarity, only the top three detectors are shown in this analysis. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/40cda9e4e1b191c2385f2484b719dd1d8790388141d09e743aab8aad7fb186cc.jpg)



(a) iForest (hlim=1) as compared to the four anomaly detectors.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/539c2051c1f540f55da7b4622100ef040aba59b1ee6ef95faad9e7484c151fab.jpg)



(b)iForest performance on various tree height limits.



Fig. 11. AUC performance (y-axis) of five anomaly detectors on Mulcross $( n ~ = ~ 4 0 9 6 ~ * ~ ( 1 ~ + ~ a ) , a ~ =$ {0.02, ..., 0.48, 0.5}, $c l = \{ 1 , 4 \} , D = 1 , d = 2 )$ , data under various contamination level (x-axis) with 1 and 10 anomaly clusters.


As shown in Figure 12(a), when anomalies are scattered, iForest has a similar performance as compared with LOF, followed by ORCA. When anomalies are clustered, as shown in Figures 12(c) and 12(d), iForest clearly has a better performance than LOF and ORCA. Figures 12(b) and 12(d) show both scenarios with the distance factor $= 1 . 5$ . The outstanding performance of iForest in clustered anomalies is attributed to the use of isolation, which covers the context of the entire dataset as well as the context of local neighborhood. When clustered anomalies are close to the normal cluster, it is hard to detect them, that is, they are not too far from their neighbors and their relative densities are similar to other points. However, these clustered anomalies are still distinguishable in the context of the entire dataset. That is why iForest is able to detect clustered anomalies well. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/25d7edf051d1b67a6e0102d7c7914c0b14060124a4b37aecfec884d4367b9fa9.jpg)



(a) Scattered anomalies


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/020d58917c8133a03a3853c49f3852bcf5aaa6f12c7527d73adaaff61dc8436b.jpg)



(b) Distance Factor = 1.5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/336574042b2ed25a71b178a49fd75e4bcc891c44ce5ba146d03249aef7e610a5.jpg)



(c) Clustered anomalies


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/d588b6cedbbf157f0db923fe907022ba3618b10e4813b6b75eb9899a79849ff0.jpg)



(d) Distance Factor = 1.5



Fig. 12. Performance in detecting Local Anomalies. Results are shown in (a) and (c) with AUC (y-axis) versus distance factor (x-axis). (b) and (d) illustrate the data distributions in both scattered and clustered anomales when distance factor $= 1 . 5$ .


# 5.5 Analysis on the Effect of Subsampling

The following experiment investigates iForest’s efficiency in terms of the memory requirement and training time, in relation to the subsampling size $\psi$ . In addition, we also examine how well the detectors perform with limited supply of data. In this experiment, we adjust the subsampling size in the range of $\psi = 2$ , 4, 8, 16, ..., 65536. 

Two examples of our findings are shown in Figure 13, we observe that the AUC of iForest converges very quickly at a small $\psi$ . AUC is near-optimal when $\psi = 1 2 8$ for Http and $\psi = 5 1 2$ for ForestCover, and they are only a fraction of the original data (0.00045 for Http and 0.0018 for ForestCover), which makes iForest highly efficient using a small $\psi$ . For larger $\psi \mathbf { s } _ { \mathrm { { \scriptscriptstyle . } } }$ , the variation of AUC is minimal: $\pm 0 . 0 0 1 4 $ and $\pm 0 . 0 2 3 $ , respectively. Also note that the processing time increases very modestly when $\psi$ increases from 4 up to 8192. iForest maintains its near-optimal detection performance within this range. It shows that the detection performance is mainly due to the 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/524e0429ead29eeab80510aa3df324d237995e80dbb90703cf46b5af43919e50.jpg)



(a)Http


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/f347b1cec06b9be96485b7ed14e31f2898a838200220fd350dff2ceb7f53814b.jpg)



(b）ForestCover



Fig. 13. A small subsampling size provides both high AUC (left y-axis, solid lines) and low processing time (right y-axis, dashed lines, in seconds). subsampling size $\mathbf { \widetilde { x } }$ -axis, log scale) ranges ψ = 2, 4, 8, 16, ..., 65536.



Table V. Performance of iForest, ORCA and SVM on Mulcross (n = {1024, ..., 1048576}, $d = 4$ , $c l = 2$ , $D = 2$ , $a = 0 . 1$ ) with Various Data Sizes


<table><tr><td></td><td colspan="3">AUC</td><td colspan="5">Time (seconds)</td></tr><tr><td rowspan="2">n</td><td rowspan="2">iForest</td><td rowspan="2">ORCA</td><td rowspan="2">SVM</td><td colspan="3">iForest</td><td rowspan="2">ORCA</td><td rowspan="2">SVM</td></tr><tr><td>Train</td><td>Eval</td><td>Total</td></tr><tr><td>1024</td><td>0.90</td><td>0.23</td><td>0.59</td><td>0.152</td><td>0.061</td><td>0.213</td><td>0.08</td><td>0.10</td></tr><tr><td>2048</td><td>0.89</td><td>0.28</td><td>0.60</td><td>0.151</td><td>0.077</td><td>0.228</td><td>0.21</td><td>0.68</td></tr><tr><td>4096</td><td>0.91</td><td>0.31</td><td>0.59</td><td>0.156</td><td>0.122</td><td>0.278</td><td>0.73</td><td>2.61</td></tr><tr><td>8192</td><td>0.90</td><td>0.33</td><td>0.49</td><td>0.162</td><td>0.201</td><td>0.363</td><td>2.63</td><td>9.59</td></tr><tr><td>16384</td><td>0.89</td><td>0.33</td><td>0.58</td><td>0.170</td><td>0.364</td><td>0.534</td><td>10.19</td><td>37.04</td></tr><tr><td>32768</td><td>0.91</td><td>0.33</td><td>0.59</td><td>0.182</td><td>0.775</td><td>0.957</td><td>40.20</td><td>152.82</td></tr><tr><td>65536</td><td>0.91</td><td>0.33</td><td>0.59</td><td>0.199</td><td>1.510</td><td>1.709</td><td>158.16</td><td>551.88</td></tr><tr><td>131072</td><td>0.95</td><td>0.33</td><td>0.59</td><td>0.227</td><td>2.948</td><td>3.175</td><td>637.83</td><td>2040.63</td></tr><tr><td>262144</td><td>0.94</td><td>0.33</td><td>0.59</td><td>0.272</td><td>5.970</td><td>6.242</td><td>2535.60</td><td>7899.46</td></tr><tr><td>524288</td><td>0.95</td><td>0.33</td><td>0.49</td><td>0.359</td><td>14.144</td><td>14.503</td><td>10203.64</td><td>28737.42</td></tr><tr><td>1048576</td><td>0.94</td><td>0.33</td><td>0.59</td><td>0.577</td><td>23.863</td><td>24.440</td><td>40779.85</td><td>155084.49</td></tr></table>

proposed tree-based algorithm and not subsampling. The increase of $\psi$ has an adverse effect on Mulcross generated data, after $\psi > 6 4$ . It is due to the masking effect of the dense anomaly clusters in Mulcross. As explained in Section 4.4, masking effect can be handled by reduced subsamples in iForest. In a nutshell, high detection performance is a characteristic of iForest and using a small $\psi$ results in low processing time, and a further increase of $\psi$ is not necessary. For a complete result of all datasets, please see Appendix C. 

The implication of using a small subsample size is that one can easily host an online anomaly detection system with a minimal memory footprint. Using $\psi = 2 5 6$ , the maximum number of nodes is 511. Let the memory requirement of a node be $^ { b }$ bytes, $t$ be the number of trees. Thus, a working model to detect anomalies is estimated to be less than 511tb bytes, which is trivial in modern computing equipments. It is important to notice that the memory requirement is constant using fixed number of trees and subsampling size. 

As for training time, when we use a constant $\psi = 2 5 6$ on the Mulcross generated data of different sizes, iForest’s training time grows less than half when the size of the data doubles as reported in Table V. Discounting the operations of loading the training 

data into the memory and the subsampling process, the time that took to construct $t = 1 0 0$ trees is constant at approximately 0.04 second. The total processing time of iForest grows in the same rate as the data size only when the data size becomes very large; otherwise, it is sublinear. In contrast, both ORCA and SVM have their execution times grow about four times when data size double. It is a significantly difference when the data size is large, for example, with one million data points, iForest takes less than one-fifteen-hundredth of that from ORCA and one-six-thousandth of that from SVM; and the detection accuracy is a lot better too. Note that using a smaller data size does not improve the detection result of ORCA and SVM. When using constant $\psi$ and $t _ { \cdot }$ , the runtime and memory requirement to construct iForest is basically constant regardless of the training data size. 

In addition, we examine the effect of subsample on the different anomalies detectors, with respect to AUC and processing time. The neighborhood of every instance changes dramatically from one subsample to another; this is likely to affect the performance of $k$ nearest neighbors (k-nn)-based algorithms. With a reduced data size in a subsample, we can expect the processing time to decrease. We demonstrate the effect of subsampling using two datasets in the following paragraphs. 

In Figure 14, the performances of three detectors including (a) iForest, (b) ORCA, and (c) SVM, are reported over different subsample sizes of the original dataset in terms of four sampling ratios (0.25, 0.5, 0.75 and 1.0). We observe that the detection performances of iForest and SVM are stable across various ratios. However, ORCA’s detection performance deteriorates when the sampling ratio reduces from 1 to 0.75. The detection performance as shown in ORCA is analogous to the learning curve commonly found in classification models, where the reduction of training data generally results in poorer classification performance. The same is reported by Wu and Jermaine [2006]. Because SVM constructs a boundary for normal points, it is able to construct one with a small sample; thus, SVM has reached the best detection performance with sampling ratio 0.25. However, its best performance is not competitive, as in the case of Annthyroid. 

In terms of processing time, note that ORCA and SVM have a super-linear increase in their processing times as the subsampling size increases, while iForest has a linear increase in ForestCover and a sub-linear increase in Annthyroid. This result suggests that iForest is suitable for large datasets because it has a linear or sublinear increase in processing time and stable detection performance across different data sizes. Note that the time complexity of iForest (for training and evaluating) is $O ( t \psi ( \psi + n ) )$ . For large datasets, where $n \gg \psi$ , the time complexity is dominated by $n$ . 

# 5.6 High-Dimensional Data

One of the important challenges in anomaly detection is handling high-dimensional data. For distance-based or density-based methods, every point is equally sparse in high-dimensional space, rendering distance a useless measure (note that many density-based methods use distance to estimate density). Without any assistance, iForest also suffers from the same “curse of dimensionality”. However, using a simple attribute selector, we will see whether we can improve iForest’s ability to handle high-dimensional data. 

In this experiment, we study a special case of high-dimensional data in which datasets have a large number of irrelevant attributes. We show that iForest has a significant advantage in processing time. We simulate these high-dimensional datasets using the first thirteen datasets introduced in Table III. For each dataset, uniformly distributed random attributes, valued between 0 and 1 are added. Such that, there is a total of 512 attributes in each dataset. We use a simple statistical test, Kurtosis 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/4f13553733ce76ed1eafc07b9fc99b4e7580f161d40dd51aa2a8e04f36758e16.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/c10d4e5b90c538d2990c84905a373c8599803dcb3169ccd037a522dc8589a9c0.jpg)



(a)iForest


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/e03db2c3ea3ac3fd2fe54a75976ddb8aa6a3fb610da413c027eefe7e63ca97a5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/8a99aa42cf0aea705ef1ea7bba5e2bef9ced9ed16585664f900bc8f1ed6d802b.jpg)



(b) ORCA


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/6988474413f9da2dc1de448746f6fc2db0d4454867bae6c2e5c55bdf315ab4a9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/ae828317aa8eba4037694208e14992908f9fd12cb2885b565c6251a1cc8d4dba.jpg)



(c) SVM



Fig. 14. This figure shows the detection and runtime performances of three detectors under four sampling ratios: 0.25, 0.5, 0.75, and 1 of the original dataset. Samples are stratified to make sure the proportion of anomalies is maintained in the small sample. Ten-run averages are reported. Note that ORCA’s detection performance deteriorates when using subsamples of the original data.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/957e37f234dc5deb04cc095c73d80e0fbed68ffde8c8fe296fd1e706cd38da01.jpg)



(a) Mammography (6 original attributes)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/1421e9ebb6b41e168491bb5d908ad8951a12768d362d3a51e5a89ff353e966e6.jpg)



(b)Arrhythmia (274 original attributes)



Fig. 15. iForest achieves good results on high-dimensional data using Kurtosis to select attributes. Irrelevant attributes are added so the the total number of attributes reaches 512. AUC (left y-axis, solid lines) improves when the subspace size (x-axis) comes close to the number of original attributes, and the processing time (right y-axis, dashed lines, in seconds) increases slightly as subspace size increases. Training iForest using the original data has a slightly better AUC (shown as the top dotted lines). Dotted dash lines indicate the original number of attributes.


[Joanes and Gill 1998], to select an attribute subspace from the subsample before constructing each iTree. Kurtosis measures the “peakness” of a univariate distribution. Kurtosis is sensitive to the presence of anomalies and hence it is a good attribute selector for anomaly detection. After Kurtosis has provided a ranking for each attribute, a subspace of attributes is selected according to this ranking to construct each tree. The result is promising and we show that the detection performance improves when the subspace size comes close to the original number of attributes. There are other attribute selectors that we can choose from, for example, Grubb’s test. However, in this section, we are only concern with showcasing iForest’s ability to work with an attribute selector in reducing the dimensionality of the anomaly detection tasks. 

As an illustration, Figure 15 shows that (a) the processing time of iForest in Mammography and Arrhythmia remains less than 10 seconds for the whole range of subspace sizes and (b) AUC peaks when subspace size equals the number of original attributes. The full result is available in Appendix D. 

When ORCA is used on these two high-dimensional datasets, it reports an AUC close to 0.5 and a processing time of over one hundred seconds. It shows that these highdimensional datasets are challenging, however, iForest is able to improve the detection performance by a simple addition of Kurtosis test on small subsamples rather than the entire dataset. It may well be possible for other methods to apply similar attribute reduction technique to improve detection accuracy on high-dimensional data, but they would need to perform the test on the whole dataset. An added advantage of iForest is its low processing time even in high-dimensional data. 

# 5.7 Training Using Normal Instances Only

“Does iForest work when training set contains normal instances only?” To answer this question, we remove anomalies from the training sample and evaluate the trained model with both anomalies and normal instances. We report the average AUC in 

# Table VI.

Comparing the AUC performance of iForest trained with normal instances only versus iForest trained with both the normal instances and anomalies. Better performance are boldfaced. 

<table><tr><td></td><td>Trained with Normal instances only</td><td>Trained with Normal instances and anomalies</td></tr><tr><td>Http</td><td>0.99</td><td>1.00</td></tr><tr><td>ForestCover</td><td>0.82</td><td>0.87</td></tr><tr><td>Mulcross</td><td>1.00</td><td>0.96</td></tr><tr><td>Smtp</td><td>0.88</td><td>0.89</td></tr><tr><td>Shuttle</td><td>1.00</td><td>1.00</td></tr><tr><td>Mammography</td><td>0.89</td><td>0.84</td></tr><tr><td>Anthyroid</td><td>0.90</td><td>0.84</td></tr><tr><td>Satellite</td><td>0.78</td><td>0.73</td></tr><tr><td>Pima</td><td>0.73</td><td>0.67</td></tr><tr><td>Breastw</td><td>1.00</td><td>0.98</td></tr><tr><td>Arrhythmia</td><td>0.82</td><td>0.81</td></tr><tr><td>Ionosphere</td><td>(ψ = 128) 0.91</td><td>0.83</td></tr></table>

Table VI. The result shows that the inclusion of anomalies make no or little difference to the detection performance. 

The reason why iForest is still able to detect anomalies even in their absence in the training set is that iForest describes data distribution as seen in Appendix A in which high path length values correspond to the presence of data points. Thus, the presence of anomalies is irrelevant to iForest’s detection performance—one less thing to worry about when using iForest. 

# 6. RELATED WORK

The development of anomaly detection can be divided into three major approaches; they are the density-based, distance-based, and model-based approaches. Under each approach, methods share a common principle in how anomalies are detected. Note that it is possible that some methods be categorized into more than one approach. The purpose of the rest of this section is to contrast the isolation-based approach among these three approaches. Our coverage is not meant to be exhaustive, however, we provide our view of the development that helps to position the isolation-based approach. For a good survey on recent developments in anomaly detection, please see Chandola et al. [2009] for more details. 

# 6.1 Density-Based Approach

Density-based approach operates on the principle that instances in low-density regions are considered as anomalies. There are many ways to estimate density, so there are many density-based methods. Well-known methods in density-based approach are Local Outlier Factor (LOF) [Breunig et al. 2000], Connectivity-based Outlier Factor (COF) [Tang et al. 2002], LOcal Correlation Integral (LOCI) [Papadimitriou et al. 2003] and Resolution-based Outlier Factor (ROF) [Fan et al. 2006]. 

In LOF [Breunig et al. 2000], a LOF value is computed for each instance. The LOF value indicates the sparseness of a point in relation to its local neighborhood. Instances with the highest LOF values are considered as anomalies. 

COF [Tang et al. 2002] enhances LOF by taking into account the connectivity of the neighbors of a point, in addition to the densities of its neighbors. The anomaly score is calculated using the ratio of the average distance from the point to its $k$ -distance neighbors and the average distance from its $k$ -distance neighbors to their own $k$ -distance 

neighbors. Tang et al. [2002] separate the treatment of low-density points and isolated points. COF defines isolativity as the degree of disconnectivity to other neighboring points. High isolativity implies low density, however, low density does not always imply high isolativity. Isolativity is different from the “isolation” concept we proposed in this article, because isolativity is defined by density and isolation is not. 

Papadimitriou et al. [2003] propose LOCI based on multi-granularity deviation factor (MDEF). MDEF measures the relative deviation of density of a point’s neighborhood in order to detect anomaly clusters. 

ROF [Fan et al. 2006] defines anomaly as a point that is inconsistent with the majority of the data at different resolutions. ROF is defined as the accumulated ratio of the sizes of clusters containing a point in two consecutive resolutions. Anomalies are data points with the lowest ROF values. 

K-d Tree [Chaudhary et al. 2002] is a tree-based density model, that partitions instance space into rectangular regions. Each region has nearly uniform sparseness and the degree of anomaly of a region is measured by the relative sparseness to its nearby regions. Since sparseness is the inverse of density, this method still requires density calculation for each region. Different from iForest, K-d Tree is a single tree implementation that utilizes density instead of path length to detect anomalies. 

Feature Bagging [Lazarevic and Kumar 2005] is proposed to improve LOF, in which data from single attributes are used to generate multiple models and the final anomaly scores are aggregated from multiple models. The improvement is marginal with the largest AUC gain of 0.025 among the six datasets reported. 

The development of density-based approach is marked by an increasing number of derivatives of the original notion of density. Density-based methods introduce more and more sophisticated definitions to handle datasets of diverse density, and to widen the scope from scattered anomalies to anomaly clusters. Since density estimation is usually costly, efficiency is never a strength for density-based methods. The densitybased approach seems to stagnate due to efficiency issues. Also, density definitions are based on the full dimensional distance calculation between two points, which is subjected to the curse of dimensionality. 

# 6.2 Distance-Based Approach

The working principle of the distance-based approach is to identify anomalies as points that are distant from its neighbors. Euclidean distance is commonly used as the distance measure in distance-based methods. Examples are $D B ( p , { \dot { D } } )$ [Knorr and $\mathrm { N g }$ 1998; Knorr et al. 2000], $D _ { n } ^ { k }$ [Ramaswamy et al. 2000], ORCA [Bay and Schwabacher 2003] and DOLPHIN [Angiulli and Fassetti 2009]. 

Knorr et al. [2000] and Knorr and $\mathrm { N g }$ [1998] define “a point $_ x$ in a dataset $X$ is a $D B ( g , D )$ outlier if at least a fraction $_ { g }$ of the points in $X$ lies at a greater distance than $D$ from $x ^ { \dag }$ . Their focus was to speed up the distance calculation and proposed three algorithms based on the same anomaly definition, that is, index-based, nested-loop and cell-based algorithms. The former two algorithms have the time-complexity of $\bar { O ( } n ^ { 2 } d )$ , the last one has the time-complexity of ${ \breve { O } } ( c ^ { d } + n )$ , where $c$ is a constant. $D B ( p , D )$ i s sensitive to the parameters $D$ and $p$ , and it does not provide a ranking on anomalies. 

Ramaswamy et al. [2000] modify the definition in Knorr et al. [2000] based on the distance of kth nearest neighbor. This provides a ranking for a predefined number of anomalies and simplifies the user-defined parameter to a single $k$ . Ramaswamy et al. [2000] also optimize the index-based and nested-loop algorithms and introduce a partition-based algorithm to prune off unnecessary distance calculations. 

ORCA [Bay and Schwabacher 2003] is an optimized nested-loop algorithm that has near linear time complexity. ORCA randomizes the data and partitions them into 

blocks. It keeps track of a set of user-defined number of data points as potential anomalies along with their anomaly scores. The minimum anomaly score of the set is used as a cut-off. The cut-off is updated if there is a point with a higher score in other blocks. If a point has a lower score than the cut-off, the point will be pruned. This pruning process only speeds up the distance calculation if the ordering of data is uncorrelated. ORCA’s worse case time-complexity is still $O ( n ^ { 2 } )$ and the I/O cost is quadratic [Tao et al. 2006]. ORCA can use an anomaly definition of either kth nearest neighbor or average distance of $k$ nearest neighbors. 

DOLPHIN [Angiulli and Fassetti 2009] has a time-complexity of $O ( \textstyle { \frac { k } { p } } n d )$ linear to the number of data points $n$ , where $p$ is the probability of randomly picking a point from a dataset that is a neighbor of a point in the index. With exactly two data scans, DOLPHIN only utilizes $\frac { k } { p }$ amount of memory. However, DOLPHIN degenerates to $O ( n ^ { 2 } d )$ when $\frac { k } { p }$ is as large as n. Empirically, DOLPHIN compares favorable to ORCA in terms of the execution time and I/O cost. 

The development of distance-based approach is marked by a number of improvements to speed up the calculation of distance with little or no change to its anomaly definition. As a result, distance-based methods would still have trouble handling dense anomaly clusters and datasets with diverse densities. Inherently distance-based methods rely on pair-wise distance measured in full dimensional space, which is computationally expensive in high-dimensional datasets. 

# 6.3 Model-Based Approach

To detect anomalies, most existing model-based methods construct a model of the data, then identify the anomalies as the data points that do not fit the model well [Tan et al. 2005]. Notable examples are: classification-based methods [Abe et al. 2006], Replicator Neural Network (RNN) [Williams et al. 2002], one-class SVM [Tax and Duin 2004], clustering-based methods [He et al. 2003], link-based methods [Ghoting et al. 2004] and Convex peeling [Rousseeuw and Leroy 1987]; they all use this general principle. 

In classification-based methods [Abe et al. 2006], when anomaly class is not known, the general approach is to first convert an unsupervised anomaly detection problem into a supervised classification problem by injecting artificial instances as a “background” class, which is the complement of the normal class. The background class is randomly generated samples of data instances so that the decision boundary between the normal class and the background class can be learned. Utilizing the generalization ability, the classifiers are able to detect anomalies as instances in the background class. Random Forests [Shi and Horvath 2006] as used in this article is a classification-based method; it utilizes a proximity matrix in addition to a classifier to detect anomalies. Random Forests has a $O ( n ^ { 2 } )$ space complexity because the size of proximity matrix is $2 n \times 2 n$ . 

In RNN [Williams et al. 2002], the anomaly detection ability comes from RNN’s “inability” to reconstruct some of the data points using a neural network. Those that are poorly reconstructed are deemed anomalies. 

In one-class SVM [Tax and Duin 2004], the aim is to find the smallest region that contains most of the normal data points; the points outside of this region are deemed anomalies. 

In clustering-based methods [He et al. 2003], data are first clustered by a clustering algorithm; then, any small clusters or points that are distant from large cluster centroids are deemed anomalies. 

LOADED [Ghoting et al. 2004] employs the idea from link analysis that data similar to each other have more “supports”, and anomalies are those that have less support. 

Convex peeling [Rousseeuw and Leroy 1987] is a depth-based method using ideas from the computational geometry. Using the definition of the half-space depth [Tukey 1977], each data point is assigned a depth, anomalies are points that have smaller depth values. Convex peeling is only suitable for up to 2-dimensional data. In general, depth-based methods measure how deep a point is with reference to a single data cloud [Liu et al. 1999]. In contrast, the isolation-based approach measures how isolated a point is without any assumption on the data distribution and it is able to handle data with multiple data clouds. 

Most of the model-based methods suffer from the fact that their anomaly detection abilities are by-products of other algorithms designed for other purposes. The development of model-based methods seem to be ad hoc and without continuity. Their detection performance hinged very much on how well the data fit into their assumptions. 

The isolation-based approach can be considered as a model-based approach, however, isolation-based approach is specially designed for anomaly detection. Unlike density and distance approaches, the definition of anomaly based on isolation covers both scattered anomalies as well as clustered anomalies. The first isolation method, iForest, has a very simple design and yet we have showed that the efficiency of this method is very competitive even before any attempt to speed up the processing time. iForest has a time complexity of $O ( t ( n + \psi ) \bar { \psi } )$ and a space complexity of $O ( t \psi )$ ; for large datasets, $t \psi ^ { 2 } \ll n$ is a very small constant making iForest an algorithm of low linear time-complexity with a low memory requirement. 

# 6.4 Miscellaneous

iForest is fundamentally different from popular tree-ensemble-based classifiers, for examples, Variable Random Trees [Liu et al. 2008b] and Random Forests [Breiman 2001]. Although they share very similar data structure. The main purpose of using tree structures in classification is to separate different classes and utilize the class labels at leaf nodes for classification. iForest however only uses the tree structures as a means to isolate the instances without the class information and only the path length information is utilized. 

Yu et al. [2009] have investigated a deterministic isolation tree on the premise that iForest has inferior detection performance with comparison to LOF. However, we have showed in a technical report [Liu et al. 2010a] that iForest and LOF have similar detection performance in terms of AUC in the artificial datasets they have employed. Using real-world datasets, our result presented in Table IV(a) shows that iForest outperforms LOF in ten out of eleven datasets, which contradicts this premise. 

We have showed that iForest can detect global clustered anomalies in this article. However, iForest fails to detect local clustered anomalies. SCiForest [Liu et al. 2010b], a deterministic variant of iForest, is able to detect local clustered anomalies. SCiForest is different from iForest in that models are constructed using hyper-planes and split points are selected deterministically. Using hyperplanes and the deterministic selection criterion increases training time. Thus, it is only recommended when local clustered anomalies are present in the data. 

Previous analyses [Knuth 2006; Ruskey 1980] in generating all possible trees provide a probabilistic explanation why “fringes points have markedly shorter path lengths than those from the core points.” These analyses are summarized in Appendix A. However, none of the previous analyses conceive isolation as a means to detect anomalies. In addition, we show that isolation trees have this property without generating all trees—in fact, only a small number of trees generated from small subsamples is required. 

# 7. FUTURE WORK

iForest may be extended to deal with categorical data, online anomaly detection and high-dimensional data. 

Unlike continuous-valued data, categorical data have no ordering information and have limited possible values. Choosing a split becomes a problem under this situation. Existing treatment that assigns possible values into different bins [Quinlan 1993] is unlikely to work well with isolation-based methods. Furthermore, in situations with mixed data types in an isolation model, categorical attributes will have a lesser impact as compared to continuous-valued attributes simply because the number of possible values in a categorical attribute can be significantly less. This would have an undesirable effect on detection performance when categorical attributes are relevant. To properly handle categorical data in isolation models is an area of further investigation. 

Online applications in data streams, with potentially infinite data, demand a onepass algorithm that is able to adapt to concept drift in evolving data streams. iForest is likely to be applicable to online anomaly detection. It can start detecting early in a data stream and easily adapt to concept drift because of using small subsamples in building a model. We expect that this line of research will be very fruitful. 

# 8. CONCLUSIONS

This article proposes the first isolation method, iForest, and makes three key contributions in the area of anomaly detection. First, we introduce the use of isolation as a more effective and efficient means to detect anomalies than the commonly used basic distance and density measures. We show that the concept of isolation, when implemented in a tree structure, takes full advantage of anomalies’ properties of “few and different” that isolates anomalies closer to the root node as compared to the normal points. This enables a profile of the instance space to be constructed using path length. 

Second, iForest is an algorithm with a low-linear time complexity and a small memory requirement. It builds a good performing model with a small number of trees using small subsamples of fixed size, regardless of how large a dataset is. It has constant time and space complexities during training. 

Third, our empirical comparison with four state-of-the-art anomaly detectors shows that iForest is superior in terms of: 

— runtime, detection accuracy, and memory requirement, especially in large datasets, 

— robustness with (i) the masking and swamping effects, and (ii) clustered anomalies, and 

— its ability to deal with high dimensional data with irrelevant attributes. 

We also show that iForest is capable of: 

— being trained with or without anomalies in the training data, and 

— providing detection results with different levels of granularity without retraining. 

# APPENDIXES

# A. A PROBABILISTIC EXPLANATION TO ISOLATION TREES

In this appendix, in order to understand the susceptibility of isolation in terms of the average path length, we generalize the expected path length to a summation of a series from all possible isolation trees for univariate cases. Symbols and notations used in this appendix can be found in Table VII. 


Table VII. Symbols and Notations


<table><tr><td>P(.)</td><td>The probability function</td></tr><tr><td>E(.)</td><td>The expectation function</td></tr><tr><td>c(n)</td><td>average height of random binary trees,c(n) = 2H(n-1) - 2(n-1)/n</td></tr><tr><td>H(i)</td><td>harmonic number H(i) ≈ ln(i) + 0.5772156649 (Euler&#x27;s constant)</td></tr><tr><td>Cp</td><td>The Catalan Number, Cp = (2p/p) - (2p/p-1)</td></tr><tr><td>Cpr</td><td>The Catalan Number, Cpr = (p+r/p) - (p+r/p-1)</td></tr></table>

Let us start with a simple model. Given a simple univariate distribution of $\{ x _ { 0 } , x _ { 1 } , x _ { 2 } \} \in X$ , where $x _ { 0 } < x _ { 1 } < x _ { 2 }$ , as shown here. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/16b36434fff42dce8a7471de3656f8fad0ad81b04f988a3e0b7b751c6628e193.jpg)


Given these three points, there are two possible tree structures: 

(Tree A) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/737ffda62f039e61cd0cd9f7fc9e447df8d9782f44a0f76f7c8864490d18f9c0.jpg)


(Tree B) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/af46e8b1627fc5a21ca16cdf4ce7a94415b405e799d6a98d0e9247f46cf3fb1c.jpg)


In this case, if the initial split point falls between $x _ { 0 }$ and $x _ { 1 }$ , then tree A is constructed, else tree B. By the Law of Large Numbers, the expected path length for each point can be calculated exactly according to the possible tree structures above: 

$$
E \left(h \left(x _ {0}\right)\right) = P \left(h \left(x _ {0}\right) = 1\right) \times 1 + P \left(h \left(x _ {0}\right) = 2\right) \times 2,
$$

$$
E \left(h \left(x _ {1}\right)\right) = P \left(h \left(x _ {1}\right) = 1\right) \times 1 + P \left(h \left(x _ {1}\right) = 2\right) \times 2,
$$

$$
E (h (x _ {2})) = P (h (x _ {2}) = 1) \times 1 + P (h (x _ {2}) = 2) \times 2.
$$

In this simple case, assuming uniform distribution, to calculate the probability of each path length component, we denote $D _ { 0 , 1 }$ as the distance between $x _ { 0 }$ and $x _ { 1 }$ . In this simple example, the first split point of a tree basically decides which possible structure will be formed. So, the probability of $\begin{array} { r } { P ( h ( x _ { 0 } ) = 1 ) = P ( h ( x _ { 2 } ) = 2 ) = P ( \bar { A } ) = \frac { D _ { 0 , 1 } } { D _ { 0 , 2 } } } \end{array}$ D0,2 and $\begin{array} { r } { P ( h ( x _ { 0 } ) = 2 ) = P ( h ( x _ { 2 } ) = 1 ) = P ( B ) = \frac { D _ { 1 , 2 } } { D _ { 0 , 2 } } } \end{array}$ . 

In general, where $| X | > 1$ , the number of possible trees is $C _ { j } ,$ a Catalan number of $j ,$ where $j = | X | - 1$ . The number grows as follows: {1, 2, 5, 14, 42, 132, 429, 1430, 4862} for $| X | \ \in \ \{ 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 1 0 \}$ . Note that in cases where the number of samples is more than three, each probabilistic component is mapped to multiple possible tree structures. For each data point of interest $_ x$ , the expected path length $E ( h ( x ) )$ i s a summation of a series of the possible path lengths with probabilistic components such that: 

$$
E (h (x)) = \sum_ {l} P (h (x) = l) \times l. \tag {3}
$$

The generalized possible path lengths for any fringe points are $h ( x ) \in [ 1 , | X | - 1 ]$ ; and the generalized possible path lengths for any nonfringe points are h(x) ∈ [2, $| X | - 1 ]$ . The sum of the probabilistic components of all possible path lengths $\begin{array} { r } { \sum _ { l } P ( h ( x ) = l ) = 1 } \end{array}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/e8ff487ed26953ddd91a45416ea3d5d070b4210e44883af02629427b3af95d26.jpg)



Fig. 16. The average path length $E ( h ( x ) )$ of randomly generated binary trees for uniformly distributed data points. $P ( h ( x ) )$ is represented by grey scale distribution.


distribution; the term P(h(x) = l) can be estimated by tlmjCj [Knuth 2006], where tlmj is Assuming that each possible tree structure is equally probable, thats is, uniform $P ( h ( x ) = l )$ $\frac { t _ { l m j } } { C _ { j } }$ $t _ { l m j }$ the total number of possible trees that has $h ( x _ { m } ) = l$ with $j$ internal nodes, 

$$
t _ {l m j} = \sum_ {u = 0} ^ {n} \binom {l} {u} C _ {(m - u) (m - l)} C _ {(j - m - l + u) (n - m - l)}. \tag {4}
$$

The average path length of a data point $x _ { m }$ is $\begin{array} { r } { E ( h ( x ) ) = \frac { h _ { m j } } { C _ { j } } } \end{array}$ [Knuth 2006], where $h _ { m j }$ is the sum of path lengths for $x _ { m }$ in all possible trees with $j$ internal nodes, 

$$
h _ {m j} = 2 \binom {2 m} {m} \binom {2 j - 2 m} {j - m} \frac {(2 m + 1) (2 j - 2 m + 1)}{(j + 1) (j + 2)} - C _ {j}, \tag {5}
$$

and $m \in \{ 0 , . . . , j \}$ 

The average path length of all possible trees7 was initially investigated by Ruskey [1980], and it is shown in Figure 16, which has a dome shape. The probabilistic component $P ( h ( x ) = l )$ in Eq. (3) gives the grey scale distribution in Figure 16. The height of this shape is approximately $4 \sqrt { j / \pi }$ [Knuth 2006]. For regions that have no data point, that is, $x \ < \ x _ { 0 }$ and $x > x _ { j } ,$ those regions share the same path length as their closest fringe points. In Figure 16, the dome shape reveals that the fringe points have much lower expected path lengths as compared to those of the core points. 

# B. IFOREST’S PERFORMANCE AGAINST VARIOUS NUMBER OF TREES

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/7159f14ce08d2f16b02fe5cab9a0b0f07030da66a3c126eaa28706275b511fbe.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/0b3e39aed2f91c5228aaa21211a51fab903af2e46fc1c6db9b764f4763b28d3e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/1f6b1eb18d02fe0407bcf1318eff27768f71be4b2566d0864b0fd91f277618e1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/534744b774ec7b17a74c791b5b4f4944f3e08a2bfea7d34e4b1ee2ced8d2671e.jpg)



Fig. 17. iForest’s AUC performance (y1-axis) and processing time (y2-axis) versus the different number of trees t used (x-axis).


# C. IFOREST’S PERFORMANCE AGAINST VARIOUS SAMPLING SIZE

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/4b3208dff4d80c20bff389fe17d62be708d07303761f9a63311d06e5e24dec2f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/579990062491663e8a15756ef3c9a7f123a1b02a478826885505b14c1dd0218d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/084f3cb4777fc999e6067760c2de43a2b2772f762c94eceef642a0c71fa65d19.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/174997cca50903decad17e710781c83fbdaa091067c9a03bd11cb41d0e05f113.jpg)



Fig. 18. iForest’s AUC performance (y1-axis) and processing time (y2-axis) versus the different subsampling sizes $\psi$ in log scale (x-axis).


# D. IFOREST’S PERFORMANCE USING KURTOSIS AS FEATURE SELECTOR

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/461cef6b2c4f8842a7eff53535643c7aa9db205d8fd642bfb413fb9c6063237e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/b9f9a2656d67f6b1243c68cb2d556e0060b31662222bd963acdf5b335f1ab8d6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/4ed7c5f994c0ea1f6859d1fa85f98d849312edc78134c627a498e0ef544b1901.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-10/69c195e2-c408-4a55-9e5b-62a4a72c407d/a354063cf67701304ee3422d54a34fef7431489ea765e2a4c74f49e6d58cca70.jpg)



Fig. 19. iForest’s AUC performance (y1-axis, solid lines) and processing time (y2-axis, dashed lines) versus the different number of attributes selected from Kurtosis (x-axis, log scale) in irrelevant attribute added data. Dotted lines denote the AUC performance of iForest using the original data without added attributes. Dotted dash lines indicate the original number of attributes.


# E. AUC CALCULATION FOR ANOMALY DETECTION

AUC is known as the area under receiver operating characteristic curve. In data mining, it is usually used to measure the overall performance of classifiers regardless of the threshold between the true positives and true negatives. In the context of anomaly detection, anomalies are treated as the positive class. To calculate AUC, a simple approach adopted from Hand and Till [2001] is as follows: 

# Algorithm 4 : AUC

1: let $n _ { a }$ be the number of true anomalies. 

2: let $n _ { n }$ be the number of true normal points. 

3: rank all instances according to their anomaly scores in descending order. 

4: let S be the sum of rankings of the actual anomalies, $\begin{array} { r } { S = \sum _ { i = 1 } ^ { n _ { a } } r _ { i } } \end{array}$ , where $r _ { i }$ is the rank of the ith anomaly in the ranked list. 

$$
5: A U C = \frac {S - (n _ {a} ^ {2} + n _ {a}) / 2}{n _ {a} n _ {n}}
$$

# Software Download

The implementation of iForest can be found at https://sourceforge.net/projects/iforest/. 

# ACKNOWLEDGMENTS

The authors thank Victorian Partnership for Advanced Computing (www.vpac.org) for providing the highperforming computing facility. 

# REFERENCES



ABE, N., ZADROZNY, B., AND LANGFORD, J. 2006. Outlier detection by active learning. In Proceedings of the 12th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. ACM, 504–509. 





ANGIULLI, F. AND FASSETTI, F. 2009. Dolphin: An efficient algorithm for mining distance-based outliers in very large datasets. ACM Trans. Knowl. Discov. Data 3, 1, 1–57. 





ASUNCION, A. AND NEWMAN, D. 2007. UCI machine learning repository. http://mlearn.ics.ucl.edu/MLRepository.html. 





BAY, S. D. AND SCHWABACHER, M. 2003. Mining distance-based outliers in near linear time with randomization and a simple pruning rule. In Proceedings of the 9th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. ACM, 29–38. 





BREIMAN, L. 2001. Random forests. Mach. Learn. 45, 1, 5–32. 





BREUNIG, M. M., KRIEGEL, H.-P., NG, R. T., AND SANDER, J. 2000. LOF: Identifying density-based local outliers. ACM SIGMOD Record 29, 2, 93–104. 





CAPUTO, B., SIM, K., FURESJO, F., AND SMOLA, A. 2002. Appearance-based object recognition using SVMs: Which kernel should I use? In Proceedings of the NIPS Workshop on Statitsical Methods for Computational Experiments in Visual Processing and Computer Vision. 





CHANDOLA, V., BANERJEE, A., AND KUMAR, V. 2009. Anomaly detection: A survey. ACM Comput. Surv. 41, 3, 1–58. 





CHAUDHARY, A., SZALAY, A. S., SZALAY, E. S., AND MOORE, A. W. 2002. Very fast outlier detection in large multidimensional datasets. In Proceedings of the ACM SIGMOD Workshop on Research Issues on Data Mining and Knowledge Discovery. ACM. 





FAN, H., ZA¨IANE, O. R., FOSS, A., AND WU, J. 2006. A nonparametric outlier detection for effectively discovering top-n outliers from engineering data. In Proceedings of the 10th Pacific-Asia Conference on Knowledge Discovery and Data Mining (PAKDD). Lecture Notes in Computer Science, vol. 3918, Springer, 557–566. 





GHOTING, A., OTEY, M. E., AND PARTHASARATHY, S. 2004. Loaded: Link-based outlier and anomaly detection in evolving datasets. In Proceedings of the 4th IEEE International Conference on Data Mining (ICDM’04). IEEE Computer Society Press, 387–390. 





HAND, D. J. AND TILL, R. J. 2001. A simple generalisation of the area under the roc curve for multiple class classification problems. Mach. Learn. 45, 2, 171–186. 





HE, Z., XU, X., AND DENG, S. 2003. Discovering cluster-based local outliers. Patt. Recog. Lett. 24, 9–10, 1641–1650. 





HE, Z., DENG, S., AND XU, X. 2005. A unified subspace outlier ensemble framework for outlier detection. In Proceedings of the International Conference on Web-Age Information Management (WAIM). W. Fan, Z. Wu, and J. Yang Eds., Lecture Notes in Computer Science, vol. 3739, Springer, 632–637. 





JOANES, D. N. AND GILL, C. A. 1998. Comparing measures of sample skewness and kurtosis. J. Roy. Stat. Soc. (Series D): Statistician 47, 1, 183–189. 





KNORR, E. M. AND NG, R. T. 1998. Algorithms for mining distance-based outliers in large datasets. In Proceedings of the 24th International Conference on Very Large Data Bases (VLDB’98). Morgan Kaufmann, 392–403. 





KNORR, E. M., NG, R. T., AND TUCAKOV, V. 2000. Distance-based outliers: Algorithms and applications. VLDB J. 8, 3–4, 237–253. 





KNUTH, D. E. 2006. Art of Computer Programming, Volume 4, Fascicle 4: Generating All Trees. Addison-Wesley Professional. 





LAZAREVIC, A. AND KUMAR, V. 2005. Feature bagging for outlier detection. In Proceedings of the 11th ACM SIGKDD International Conference on Knowledge Discovery in Data Mining (KDD’05). ACM, New York, 157–166. 





LIU, F. T., TING, K. M., AND ZHOU, Z.-H. 2008a. Isolation forest. In Proceedings of the 8th IEEE International Conference on Data Mining (ICDM’08). IEEE Computer Society Press, 413–422. 





LIU, F. T., TING, K. M., AND ZHOU, Z.-H. 2008b. Spectrum of variable-random trees. J. Artif. Intel. Res. 32, 355–384. 





LIU, F. T., TING, K. M., AND ZHOU, Z.-H. 2010a. Can isolation-based anomaly detectors handle arbitrary multi-modal patterns in data? Tech. rep. TR2010/2, Monash University. 





LIU, F. T., TING, K. M., AND ZHOU, Z.-H. 2010b. On detecting clustered anomalies using SCiForest. In Proceedings of the European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML PKDD’10). 274–290. 





LIU, R. Y., PARELIUS, J. M., AND SINGH, K. 1999. Multivariate analysis by data depth: Descriptive statistics, graphics and inference. Ann. Stat. 27, 3, 783–840. 





MURPHY, R. B. 1951. On tests for outlying observations. Ph.D. dissertation, Princeton University. 





PAPADIMITRIOU, S., KITAGAWA, H., GIBBONS, P., AND FALOUTSOS, C. 2003. Loci: Fast outlier detection using the local correlation integral. In Proceedings of the 19th International Conference on Data Engineering. 315–326. 





PREISS, B. R. 1999. Data Structures and Algorithms with Object-Oriented Design Patterns in Java. Wiley. 





QUINLAN, J. R. 1993. C4.5: Programs for Machine Learning 1st Ed. (Series in Machine Learning), Morgan Kaufmann. 





RAMASWAMY, S., RASTOGI, R., AND SHIM, K. 2000. Efficient algorithms for mining outliers from large datasets. In Proceedings of the ACM SIGMOD International Conference on Management of Data. ACM, 427–438. 





ROCKE, D. M. AND WOODRUFF, D. L. 1996. Identification of outliers in multivariate data. J. Amer. Statist. Soc. 91, 435, 1047–1061. 





ROUSSEEUW, P. J. AND LEROY, A. M. 1987. Robust Regression and Outlier Detection. Wiley, New York. 





RUSKEY, F. 1980. On the average shape of binary trees. SIAM J. Alg. Disc. Meth. 1, 1, 43–50. 





SCHOLKOPF ¨ , B., PLATT, J. C., SHAWE-TAYLOR, J. C., SMOLA, A. J., AND WILLIAMSON, R. C. 2001. Estimating the support of a high-dimensional distribution. Neural Comput. 13, 7, 1443–1471. 





SHI, T. AND HORVATH, S. 2006. Unsupervised learning with random forest predictors. J. Computat. Graph. Stat. 15, 1, 118–138. 





SING, T., SANDER, O., BEERENWINKEL, N., AND LENGAUER, T. 2005. ROCR: Visualizing classifier performance in r. Bioinformatics 21, 20, 3940–3941. 





SONG, X., WU, M., JERMAINE, C., AND RANKA, S. 2007. Conditional anomaly detection. IEEE Trans. Knowl. Data Eng. 19, 5, 631–645. 





TAN, P.-N., STEINBACH, M., AND KUMAR, V. 2005. Introduction to Data Mining. Addison-Wesley. 





TANG, J., CHEN, Z., FU, A. W.-C., AND CHEUNG, D. W.-L. 2002. Enhancing effectiveness of outlier detections for low density patterns. In Proceedings of the 6th Pacific-Asia Conference on Advances in Knowledge Discovery and Data Mining (PAKDD). Springer-Verlag, 535–548. 





TAO, Y., XIAO, X., AND ZHOU, S. 2006. Mining distance-based outliers from large databases in any metric space. In Proceedings of the 12th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD). ACM, New York, 394–403. 





TAX, D. M. J. AND DUIN, R. P. W. 2004. Support vector data description. Mach. Learn. 54, 1, 45–66. 





TUKEY, J. W. 1977. Exploratory Data Analysis. Addison-Wesley. 





WILLIAMS, G., BAXTER, R., HE, H., HAWKINS, S., AND GU, L. 2002. A comparative study of rnn for outlier detection in data mining. In Proceedings of the IEEE International Conference on Data Mining (ICDM’02). IEEE Computer Society Press, 709–712. 





WU, M. AND JERMAINE, C. 2006. Outlier detection by sampling with accuracy guarantees. In Proceedings of the 12th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. ACM, 767–772. 





YAMANISHI, K., TAKEUCHI, J.-I., WILLIAMS, G., AND MILNE, P. 2000. On-line unsupervised outlier detection using finite mixtures with discounting learning algorithms. In Proceedings of the 6th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. ACM, 320–324. 





YU, X., TANG, L. A., AND HAN, J. 2009. Filtering and refinement: A two-stage approach for efficient and effective anomaly detection. In Proceedings of the 9th IEEE International Conference on Data Mining (ICDM). IEEE Computer Society Press, 617–626. 



Received March 2010; revised August 2010; accepted February 2011 