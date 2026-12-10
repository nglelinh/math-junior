---
layout: thtt_article
title: "Cực tiểu của phân thức chính qui"
slug: "02-cuc-tieu-cua-phan-thuc-chinh-qui"
section: "Tìm hiểu sâu thêm"
author: "Phan Huy Khải"
issue: 144
month: "7–8"
year: 1985
magazine_pages: "3–6"
lang: vi
permalink: /thtt/144/02-cuc-tieu-cua-phan-thuc-chinh-qui/
---

Trong bài này xin giới thiệu một lớp hàm số đặc biệt, mà việc tìm cực tiểu của nó rất đơn giản do cấu trúc đặc biệt của chúng. Lớp hàm số ấy có tên gọi là phân thức chính qui.

## 1. Phân thức chính quy

Giả sử

$$g(x) = \sum_{i=1}^{m} c_i x^{\alpha_i}$$

là phân thức của một biến $x$. Ta sẽ nói rằng phân thức $g(x)$ là chính qui, nếu tổng các tích của các hệ số $c_i$ của nó với bậc của các lũy thừa tương ứng $\alpha_i$ là bằng không, tức là

$$\sum_{i=1}^{m} \alpha_i c_i = 0. \tag{1}$$

Thí dụ đơn giản nhất về phân thức chính qui là

$$f(x) = x + \frac{1}{x} = x + x^{-1} \quad (\text{ở đây } c_1 = c_2 = 1,\; \alpha_1 = 1,\; \alpha_2 = -1).$$

Dựa vào đồng nhất thức lượng giác $\sin^2\alpha + \cos^2\alpha = 1$, ta có thể chứng minh rằng phân thức

$$h(x) = x + \frac{\sin\alpha}{x^{\sin\alpha}} + \frac{\cos\alpha}{x^{\cos\alpha}}, \quad 0 < \alpha < \frac{\pi}{2}$$

là chính qui. Thật vậy $h(x)$ có thể viết dưới dạng

$$h(x) = x + (\sin\alpha)x^{-\sin\alpha} + (\cos\alpha)x^{-\cos\alpha}.$$

Do đó

$$\sum_{i=1}^{m} \alpha_i c_i = 1 - \sin^2\alpha - \cos^2\alpha = 0.$$

Bây giờ giả sử

$$g(x_1, \dots, x_n) = \sum_{i=1}^{m} c_i x_1^{\alpha_{1i}} x_2^{\alpha_{2i}} \cdots x_n^{\alpha_{ni}} \tag{2}$$

là phân thức của $n$ biến $x_1, x_2, \dots, x_n$. Ta sẽ nói rằng phân thức $g(x_1, \dots, x_n)$ là chính qui nếu

$$\begin{aligned}
\alpha_{11}c_1 + \alpha_{12}c_2 + \dots + \alpha_{1m}c_m &= 0 \\
\alpha_{21}c_1 + \alpha_{22}c_2 + \dots + \alpha_{2m}c_m &= 0 \\
&\;\;\vdots \\
\alpha_{n1}c_1 + \alpha_{n2}c_2 + \dots + \alpha_{nm}c_m &= 0.
\end{aligned}$$

Các phân thức một biến

$$g_1(x_1) = \sum_{i=1}^{m} c_i x_1^{\alpha_{1i}}, \quad \dots, \quad g_n(x_n) = \sum_{i=1}^{m} c_i x_n^{\alpha_{ni}}$$

sẽ được gọi là các thành phần của phân thức $g(x_1, \dots, x_n)$.

*Thí dụ.* Các thành phần của phân thức hai biến

$$g(x, y) = 2x^{\frac{-4}{r}} y^{\frac{-1}{s}} + 2x^{\frac{5}{r}} y^{\frac{2}{s}} + x^{\frac{-2}{r}} y^{\frac{-2}{s}}, \quad r, s \ne 0$$

sẽ là các phân thức

$$\begin{aligned}
g_1(x) &= 2x^{\frac{-4}{r}} + 2x^{\frac{5}{r}} + x^{\frac{-2}{r}}, \\
g_2(y) &= 2y^{\frac{-1}{s}} + 2y^{\frac{2}{s}} + y^{\frac{-2}{s}}.
\end{aligned}$$

Rõ ràng phân thức $g(x_1, \dots, x_n)$ là chính qui, khi và chỉ khi tất cả các thành phần $g_i(x_i)$, $i = 1, \dots, n$ của nó là chính qui. Trong thí dụ trên, phân thức hai biến $g(x, y)$ là chính qui vì cả hai thành phần của nó $g_1(x)$ và $g_2(y)$ đều là chính qui.

Dưới đây, chúng ta sẽ đưa ra một định lý mà nó sẽ giúp nhiều trong việc kiểm tra tính chính qui của một phân thức.

**Định lý 1.** *Nếu các phân thức $g, h$ là chính qui thì các phân thức $\lambda g$ ($\lambda$ là số dương), $g + h$, $g \cdot h$ ($g \cdot h$ là ký hiệu tích hàm quen thuộc) cũng là chính qui.*

Chứng minh của định lý 1 suy trực tiếp từ định nghĩa.

**Hệ quả.** *Nếu $g(x_1, \dots, x_n)$ là phân thức chính qui thì với mọi $m$ nguyên dương, ta cũng có $g^m$ là chính qui.*

*Thí dụ 1.* Xét phân thức chính qui $g(x) = x + \dfrac{1}{x}$.

Từ hệ quả suy ra phân thức

$$\left(x + \frac{1}{x}\right)^n = \sum_{k=0}^{n} C_n^k x^k \frac{1}{x^{n-k}} = \sum_{k=0}^{n} C_n^k x^{2k-n}, \qquad C_n^k = \frac{n!}{k!(n-k)!}$$

cũng là chính qui. Do đó ta có

$$\sum_{k=0}^{n} C_n^k (2k - n) = 0, \quad \text{tức là } 2\sum_{k=0}^{n} k C_n^k = n\sum_{k=0}^{n} C_n^k = n \cdot 2^n$$

và như vậy ta đã chứng minh được một đồng nhất thức quen biết:

$$\sum_{k=1}^{n} k C_n^k = n \cdot 2^{n-1}.$$

## 2. Cực tiểu phân thức chính qui

Giả sử

$$g(x_1, \dots, x_n) = \sum_{k=1}^{m} c_k x_1^{a_{1k}} \cdots x_n^{a_{nk}} \tag{3}$$

là phân thức chính qui (với các hệ số $c_k > 0$), tức là

$$q_i = \sum_{k=1}^{m} a_{ik} c_k = 0 \quad \text{với mọi } i = 1, \dots, n.$$

Tính chất cực trị của phân thức chính qui biểu diễn qua định lý sau đây.

**Định lý 2.** *Giá trị nhỏ nhất của phân thức chính qui (3) trên miền $x_1 > 0, x_2 > 0, \dots, x_n > 0$ bằng tổng các hệ số của nó, và đạt được khi $x_1 = x_2 = \dots = x_n = 1$, tức là*

$$\min_{x_j > 0,\; (j = \overline{1, n})} g(x_1, \dots, x_n) = g(1, \dots, 1) = \sum_{k=1}^{m} c_k.$$

Định lý 2 được chứng minh dựa trên hai bổ đề sau.

**Bổ đề 1** *(Bất đẳng thức Cauchy suy rộng).* Giả sử $x_1, \dots, x_n$ là $n$ số không âm tùy ý, còn $\alpha_1, \dots, \alpha_n$ là $n$ số không âm mà $\alpha_1 + \dots + \alpha_n = 1$. Khi đó ta có

$$\sum_{k=1}^{n} \alpha_k x_k \ge \prod_{k=1}^{n} x_k^{\alpha_k}, \tag{4}$$

ngoài ra ta có dấu đẳng thức khi và chỉ khi $x_1 = \dots = x_n$.

**Bổ đề 2.** *Giá trị nhỏ nhất của hàm số*

$$\varphi(Z_1, \dots, Z_n) = \sum_{i=1}^{n} \beta_i Z_i$$

*với các ràng buộc*

$$\begin{cases} Z_1 > 0, \dots, Z_n > 0 \\ Z_1^{\gamma_1} Z_2^{\gamma_2} \cdots Z_n^{\gamma_n} = A \end{cases} \tag{4'}$$

*trong đó $\beta_i > 0$, $\gamma_i > 0$, $A > 0$, $i = 1, \dots, n$, bằng*

$$\mu = (\gamma_1 + \dots + \gamma_n)\left(A \prod_{i=1}^{n} \left(\frac{\beta_i}{\gamma_i}\right)^{\gamma_i}\right)^{\frac{1}{\gamma_1 + \dots + \gamma_n}}.$$

*Giá trị nhỏ nhất đạt được tại điểm duy nhất $(Z_1^*, \dots, Z_n^*)$, trong đó*

$$Z_i^* = \frac{\gamma_i}{\beta_i}\left(A \prod_{j=1}^{n} \left(\frac{\beta_j}{\gamma_j}\right)^{\gamma_j}\right)^{\frac{1}{\gamma_1 + \dots + \gamma_n}} = \frac{\gamma_i}{\beta_i}\,\frac{\mu}{\gamma},$$

*ở đây $\gamma = \gamma_1 + \dots + \gamma_n$.*

Chứng minh của bổ đề 1 bạn đọc đã biết.

*Chứng minh của bổ đề 2.* Đưa vào các biến dương mới $x_1, \dots, x_n$ như sau:

$$Z_i = \frac{1}{\gamma}\frac{\gamma_i}{\beta_i} x_i, \quad i = 1, \dots, n.$$

Khi đó hàm số $\varphi(Z_1, \dots, Z_n)$ trở thành hàm số

$$\Phi(x_1, \dots, x_n) = \sum_{i=1}^{n} \frac{\gamma_i}{\gamma} x_i \tag{5}$$

và ràng buộc (4') trở thành ràng buộc sau:

$$\begin{cases} x_1 > 0, \dots, x_n > 0 \\ x_1^{\frac{\gamma_1}{\gamma}} x_2^{\frac{\gamma_2}{\gamma}} \cdots x_n^{\frac{\gamma_n}{\gamma}} = A_1 \end{cases} \tag{6}$$

trong đó

$$A_1 = \gamma\left(A \prod_{i=1}^{n} \left(\frac{\beta_i}{\gamma_i}\right)^{\gamma_i}\right)^{\frac{1}{\gamma}}.$$

Như vậy ta chuyển về bài toán tìm cực tiểu hàm số (5) với ràng buộc (6).

Giả sử $x_1, \dots, x_n$ là các số tùy ý thỏa mãn ràng buộc (6). Theo bổ đề 1 ta có

$$\Phi(x_1, \dots, x_n) = \sum_{i=1}^{n} \frac{\gamma_i}{\gamma} x_i \ge x_1^{\frac{\gamma_1}{\gamma}} \cdots x_n^{\frac{\gamma_n}{\gamma}} = A_1. \tag{7}$$

Mặt khác nếu lấy $x_i^* = A_1$ với mọi $i = 1, \dots, n$, khi đó rõ ràng $(x_1^*, \dots, x_n^*)$ thỏa mãn ràng buộc (6) và ta có

$$\Phi(x_1^*, \dots, x_n^*) = A_1.$$

Điều đó chứng tỏ rằng $\min \Phi(x_1, \dots, x_n) = A_1$. Vì dấu đẳng thức trong (7) chỉ có tại một điểm duy nhất, nên $(A_1, \dots, A_1)$ là điểm cực tiểu duy nhất của hàm số (5) với ràng buộc (6). Rõ ràng giá trị bé nhất của hàm số $\varphi(Z_1, \dots, Z_n)$ với ràng buộc (4') cũng bằng $A_1$. Cực tiểu đó sẽ đạt tại điểm $(Z_1^*, \dots, Z_n^*)$ duy nhất, trong đó

$$Z_i^* = \frac{1}{\gamma}\left(\frac{\gamma_i}{\beta_i}\right) A_1.$$

Bổ đề 2 được chứng minh hoàn toàn.

*Chứng minh định lý 2.* Trước hết để ý rằng

$$\min_{\substack{x_j > 0 \\ j = 1, \dots, n}} g(x_1, \dots, x_n) \le g(1, \dots, 1) = \sum_{k=1}^{m} c_k. \tag{8}$$

Giả sử $(x_1, \dots, x_n)$ là một điểm tùy ý với các tọa độ dương. Đặt

$$u_k = c_k x_1^{a_{1k}} \cdots x_n^{a_{nk}}, \quad k = 1, 2, \dots, m.$$

Ta sẽ chứng minh rằng

$$\prod_{k=1}^{m} u_k^{c_k} = \prod_{k=1}^{m} c_k^{c_k}. \tag{9}$$

Thật vậy từ $q_i = \sum_{k=1}^{m} a_{ik} c_k = 0$, $i = 1, \dots, n$ ta có

$$\begin{aligned}
\prod_{k=1}^{m} u_k^{c_k} &= \prod_{k=1}^{m} \left(c_k x_1^{a_{1k}} \cdots x_n^{a_{nk}}\right)^{c_k} \\
&= \prod_{k=1}^{m} c_k^{c_k} \cdot \prod_{k=1}^{m} x_1^{c_k a_{1k}} \cdots \prod_{k=1}^{m} x_n^{c_k a_{nk}} \\
&= \prod_{k=1}^{m} c_k^{c_k} \cdot x_1^{q_1} \cdots x_n^{q_n} = \prod_{k=1}^{m} c_k^{c_k}.
\end{aligned}$$

Đặt $A = \prod_{k=1}^{m} c_k^{c_k}$ và xét bài toán sau: Tìm

$$\mu = \min (Z_1 + Z_2 + \dots + Z_m)$$

với ràng buộc

$$\begin{cases} Z_1 > 0, \dots, Z_m > 0 \\ Z_1^{c_1} Z_2^{c_2} \cdots Z_m^{c_m} = A. \end{cases} \tag{10}$$

Ứng dụng vào bài toán này bổ đề 2 khi $n = m$; $\beta_i = 1$; $\gamma_i = c_i$ và giá trị $A$, khi đó ta có $\mu = \gamma = \gamma_1 + \dots + \gamma_m = c_1 + \dots + c_m$.

Chú ý rằng dựa vào đẳng thức (9), ta thấy các số $u_1, \dots, u_m$ xác định như trên thỏa mãn ràng buộc (10). Do đó với $x_1 > 0, \dots, x_n > 0$ tùy ý ta có

$$g(x_1, \dots, x_n) = \sum_{k=1}^{m} u_k \ge \mu = \sum_{k=1}^{m} c_k.$$

Bất đẳng thức này cùng với bất đẳng thức (8) suy ra điều phải chứng minh.

## 3. Ứng dụng

Kết quả thu được trong mục trên có thể ứng dụng để giải nhiều bài toán cực trị.

**1.** Xét các phân thức

$$\begin{aligned}
g_1(x) &= x + \frac{\sin\beta}{x^{\sin\beta}} + \frac{\cos\beta}{x^{\cos\beta}}, \quad 0 < \beta < \frac{\pi}{2}, \\
g_2(x) &= \left(x + \frac{1}{x}\right)^n, \\
g_3(x, y) &= 2x^{-\frac{4}{r}} y^{-\frac{1}{s}} + 2x^{\frac{5}{r}} y^{\frac{2}{s}} + x^{-\frac{2}{r}} y^{-\frac{2}{s}}, \quad r, s \ne 0.
\end{aligned}$$

Như trong mục 1 đã chỉ ra tất cả các phân thức đó đều là chính qui. Theo định lý 2 ta có

$$\begin{aligned}
\min_{x > 0} g_1(x) &= g_1(1) = 1 + \sin\beta + \cos\beta, \\
\min_{x > 0} g_2(x) &= g_2(1) = 2^n, \\
\min_{x > 0,\, y > 0} g_3(x, y) &= g_3(1, 1) = 2 + 2 + 1 = 5.
\end{aligned}$$

**2.** Tìm cực tiểu của phân thức

$$g(x, y) = x^{\frac{n}{n+1}} y^n + \sum_{k=1}^{n} \frac{1}{k y^k \sqrt[k+1]{x}}$$

trên miền $x > 0, y > 0$.

Có thể thấy rằng

$$1 \cdot \frac{n}{n+1} + \sum_{k=1}^{n} \frac{1}{k}\left(-\frac{1}{k+1}\right) = 0 \quad \text{và} \quad 1 \cdot n + \sum_{k=1}^{n} \frac{1}{k}(-k) = 0,$$

do đó phân thức $g(x, y)$ là chính qui. Vì vậy, theo định lý 2

$$\min_{x > 0,\, y > 0} g(x, y) = g(1, 1) = 1 + \sum_{k=1}^{n} \frac{1}{k}.$$

**4.** Cho 3 vòng tròn tâm $A, B, C$ với bán kính $a, b, c$ tương ứng, từng đôi một tiếp xúc ngoài với nhau. Xét $\triangle ABC$ và hãy chứng minh rằng

$$\cot^2\left(\frac{A}{2}\right)\cot^2\left(\frac{B}{2}\right) + \cot^2\left(\frac{B}{2}\right)\cot^2\left(\frac{C}{2}\right) + \cot^2\left(\frac{C}{2}\right)\cot^2\left(\frac{A}{2}\right) \ge 27. \tag{11}$$

Đặt $p = a + b + c$; $u = AB = a + b$; $v = BC = b + c$; $w = AC = a + c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-02-h1.svg' | relative_url }}" alt="Ba đường tròn tâm A, B, C bán kính a, b, c đôi một tiếp xúc ngoài nhau">
  <figcaption>Ba vòng tròn tâm $A, B, C$ tiếp xúc ngoài nhau</figcaption>
</figure>

Theo định lý hàm số cosin trong $\triangle ABC$ ta có

$$\cos A = \frac{u^2 + w^2 - v^2}{2uw}.$$

Từ đó dễ dàng suy ra

$$\cos^2\frac{A}{2} = \frac{pa}{uw}, \qquad \sin^2\left(\frac{A}{2}\right) = \frac{bc}{uw}$$

và vì thế

$$\tan^2\left(\frac{A}{2}\right) = \frac{bc}{pa}.$$

Lý luận tương tự ta có

$$\tan^2\left(\frac{B}{2}\right) = \frac{ac}{pb}, \qquad \tan^2\left(\frac{C}{2}\right) = \frac{ab}{pc}.$$

Do đó

$$\begin{aligned}
&\cot^2\left(\frac{A}{2}\right)\cot^2\left(\frac{B}{2}\right) + \cot^2\left(\frac{B}{2}\right)\cot^2\left(\frac{C}{2}\right) + \cot^2\left(\frac{C}{2}\right)\cot^2\left(\frac{A}{2}\right) \\
&\quad = (a + b + c)^2\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right).
\end{aligned}$$

Dễ dàng kiểm tra rằng phân thức

$$g(a, b, c) = (a + b + c)^2\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right)$$

là chính qui. Từ đó suy ra rằng

$$\min_{a > 0,\, b > 0,\, c > 0} g(a, b, c) = g(1, 1, 1) = 27.$$

Vậy bất đẳng thức (11) là đúng.

## 4. Bài tập

Để hiểu kỹ hơn những điều trình bày ở trên mời các bạn giải mấy bài tập sau đây.

**1.** Chứng minh rằng các phân thức sau đây là chính qui:

a) $g(x) = \dfrac{nx}{n+1} + \displaystyle\sum_{k=1}^{n} \dfrac{1}{k \sqrt[k+1]{x}}$

b) $g(x, y) = (x + y)^n (x^{-n} + y^{-n})$

c) $g(x) = x + \displaystyle\sum_{j=1}^{n} x^{-\alpha_j}$, trong đó $\alpha_j > 0$; $\displaystyle\sum_{j=1}^{n} \alpha_j = 1$.

**2.** Chứng minh rằng các phân thức sau đây là chính qui và tìm giá trị nhỏ nhất của chúng (trong miền các biến dương):

a) $g(x, y) = \dfrac{1}{p} x^{p-1} y^{-1} + \dfrac{1}{q} x^{-1} y^{q-1}$, trong đó $p, q > 0$, $\dfrac{1}{p} + \dfrac{1}{q} = 1$.

b) $g(x, y) = y^n x^{-n/(n+1)} + \displaystyle\sum_{k=1}^{n} x^{1/(k+1)} k^{-1} y^{-k}$.

c) $g(x_1, \dots, x_n) = \left(\displaystyle\prod_{i=1}^{n} x_i\right)^{-1} \cdot \displaystyle\sum_{i=1}^{n} x_i^n$.
