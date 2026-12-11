---
layout: thtt_article
title: "Ứng dụng số phức để giải toán tổ hợp"
slug: "06-ung-dung-so-phuc-de-giai-toan-to-hop"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Việt Anh (Học viện Quản lí GD)"
issue: 360
month: "06"
year: 2007
magazine_pages: "8–9, tiếp tr. 24"
pages: "8–9, 24"
lang: vi
permalink: /thtt/360/06-ung-dung-so-phuc-de-giai-toan-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/photos/banner-thsc.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Chúng ta đã biết rằng số phức có nhiều ứng dụng quan trọng trong các lĩnh vực toán học như hình học, đại số,... Trong bài viết này, chúng tôi giới thiệu một số kết quả của việc ứng dụng số phức về toán tổ hợp. Trong bài viết, ta kí hiệu $\binom{n}{k}$, $S(X)$ và $|X|$ lần lượt là số tổ hợp chập $k$ của $n$ phần tử, tổng tất cả các phần tử của tập hợp hữu hạn $X$ và số các phần tử của tập hợp hữu hạn $X$ trừ những trường hợp khác được chỉ rõ.

### 1. Kiến thức chuẩn bị

Ta luôn giả thiết $p$ là một số nguyên tố lẻ trừ những trường hợp được chỉ rõ.

- Phương trình $x^p = 1$ có đúng $p$ nghiệm phức phân biệt là $x_k = \cos\dfrac{2k\pi}{p} + i\sin\dfrac{2k\pi}{p}$, với $k = 0, 1, \dots, p - 1$ và phương trình $x^{p-1} + x^{p-2} + \dots + x + 1 = 0$ có đúng $p - 1$ nghiệm phân biệt là $x_k = \cos\dfrac{2k\pi}{p} + i\sin\dfrac{2k\pi}{p}$ với $k = 1, 2, \dots, p - 1$.
- Gọi $\alpha$ là một nghiệm bất kì của phương trình $x^{p-1} + x^{p-2} + \dots + x + 1 = 0$ thì tập nghiệm của phương trình đó là $\{\alpha, \alpha^2, \dots, \alpha^{p-1}\}$ và $(\alpha^n, \alpha^{2n}, \dots, \alpha^{(p-1)n})$ là một hoán vị của $(\alpha, \alpha^2, \dots, \alpha^{p-1})$, trong đó $n$ là số nguyên dương nguyên tố cùng nhau với $p$.
- Cho đa thức $f(x) = \sum_{k=0}^n a_k x^k$ và số nguyên dương $m$. Ta có:

$$\sum_{j=0}^{m-1} f(z^j) = \sum_{j=0}^{m-1}\sum_{k=0}^n a_k z^{jk} = \sum_{k=0}^n a_k \sum_{j=0}^{m-1} z^{jk}, \qquad \text{với } z = \cos\frac{2\pi}{m} + i\sin\frac{2\pi}{m}.$$

Từ $\sum_{j=0}^{m-1} z^{jk} = \begin{cases} m & \text{nếu } k \text{ chia hết cho } m, \\ 0 & \text{nếu } k \text{ không chia hết cho } m, \end{cases}$ suy ra tổng của các số $a_k$ với $k$ chia hết cho $m$ bằng $\dfrac{1}{m}\sum_{j=0}^{m-1} f(z^j)$.

- Cho $m, k$ là hai số nguyên dương với $m > 1$, khi đó:

$$\sum_{j=1}^{m-1} e^{\frac{-2\pi kji}{m}} = \begin{cases} m - 1 & \text{nếu } k \text{ chia hết cho } m, \\ -1 & \text{nếu } k \text{ không chia hết cho } m. \end{cases}$$

### 2. Một số bài toán

**Bài 1.** *Cho $p$ là một số nguyên tố lẻ và số nguyên dương $n$ nguyên tố cùng nhau với $p$. Tìm số các bộ $(x_1, x_2, \dots, x_{p-1})$ gồm $p - 1$ số tự nhiên sao cho tổng $x_1 + 2x_2 + \dots + (p - 1)x_{p-1}$ chia hết cho $p$, trong đó mỗi số $x_1, x_2, \dots, x_{p-1}$ đều không lớn hơn $n - 1$.*

**Lời giải.** Xét đa thức $f(x) = x^{n-1} + x^{n-2} + \dots + x + 1$ và đặt $F(x) = f(x)f(x^2)\dots f(x^{p-1})$.

Bằng cách khai triển đa thức $F(x)$, ta có thể viết $F(x) = \sum_{k=0}^{\frac{(n-1)p(p-1)}{2}} a_k x^k$, trong đó $a_k$ là số các bộ $(x_1, x_2, \dots, x_{p-1})$ với mỗi $x_j \in \{0, 1, \dots, n - 1\}$ sao cho $x_1 + 2x_2 + \dots + (p - 1)x_{p-1} = k$. Vậy số các bộ cần tìm bằng tổng các $a_k$ với $k$ chia hết cho $p$, tức là bằng $\dfrac{1}{p}\sum_{j=0}^{p-1} F(\alpha^j)$, với $\alpha = \cos\dfrac{2\pi}{p} + i\sin\dfrac{2\pi}{p}$.

Chú ý rằng $f(x) = \dfrac{x^n - 1}{x - 1}$ nếu $x \ne 1$ và $\alpha^{kj} \ne 1$ với $k, j = 1, 2, \dots, p - 1$. Do đó $f(\alpha^{kj}) = \dfrac{\alpha^{nkj} - 1}{\alpha^{kj} - 1}$. Nhân các đẳng thức này với $k = 1, 2, \dots, p - 1$, ta được:

$$F(\alpha^j) = f(\alpha^j)f(\alpha^{2j})\dots f(\alpha^{(p-1)j}) = \frac{(\alpha^{nj} - 1)(\alpha^{2nj} - 1)\dots(\alpha^{(p-1)nj} - 1)}{(\alpha^j - 1)(\alpha^{2j} - 1)\dots(\alpha^{(p-1)j} - 1)}.$$

Vì $(n, p) = 1$ nên $(j, p) = (nj, p) = 1$ với $j = 1, 2, \dots, p - 1$, do đó $(\alpha^{nj}, \alpha^{2nj}, \dots, \alpha^{(p-1)nj})$ và $(\alpha^j, \alpha^{2j}, \dots, \alpha^{(p-1)j})$ đều là hoán vị của $(\alpha, \alpha^2, \dots, \alpha^{p-1})$. Vậy với mọi $j = 1, 2, \dots, p - 1$ thì $F(\alpha^j) = 1$. Chú ý rằng $F(\alpha^0) = F(1) = n^{p-1}$, từ đó số các bộ thỏa mãn điều kiện bài toán bằng:

$$\frac{n^{p-1} + p - 1}{p}. \quad \square$$

**Bài 2.** *Cho ba số nguyên dương $m, n, p$ trong đó $n + 2$ chia hết cho $m$ và $m$ lớn hơn $p$. Tìm số các bộ $(x_1, x_2, \dots, x_p)$ gồm $p$ số nguyên dương sao cho tổng $x_1 + x_2 + \dots + x_p$ chia hết cho $m$, trong đó mỗi số $x_1, x_2, \dots, x_p$ đều không lớn hơn $n$.*

**Lời giải.** Xét đa thức $f(x) = (x^n + x^{n-1} + \dots + x)^p = \sum_{k=0}^{pn} a_k x^k$. Số các bộ cần tìm bằng $\dfrac{1}{m}\sum_{j=0}^{m-1} f(\alpha^j)$, với $\alpha = \cos\dfrac{2\pi}{m} + i\sin\dfrac{2\pi}{m}$.

Vì $m > p \ge 1$ nên $m > 1$, do đó $\alpha^j \ne 1$ với $j = 1, 2, \dots, m - 1$. Mặt khác vì $n + 2$ chia hết cho $m$ nên $\alpha^{(n+2)j} = 1$. Để ý $f(x) = \left(\dfrac{x^{n+1} - 1}{x - 1} - 1\right)^p$ nếu $x \ne 1$. Do đó với $j = 1, 2, \dots, m - 1$ thì:

$$f(\alpha^j) = \left(\frac{\alpha^{(n+1)j} - 1}{\alpha^j - 1} - 1\right)^p = \left(\frac{\alpha^{(n+2)j} - \alpha^j}{\alpha^j(\alpha^j - 1)} - 1\right)^p = (-1)^p\left(\frac{1}{\alpha^j} + 1\right)^p = (-1)^p\sum_{k=0}^p \binom{p}{k} e^{\frac{-2\pi kji}{m}}.$$

Lấy tổng theo $j = 1, 2, \dots, m - 1$ và lưu ý $k$ không chia hết cho $m$ với $k = 1, 2, \dots, p$ (vì $m > p$), ta được:

$$\sum_{j=1}^{m-1} f(\alpha^j) = (-1)^p\left(-\sum_{k=1}^p \binom{p}{k} + m - 1\right) = (-1)^p(m - 2^p).$$

Chú ý rằng $f(\alpha^0) = f(1) = n^p$, vậy số các bộ thỏa mãn điều kiện bài toán bằng:

$$\frac{n^p + (-1)^p(m - 2^p)}{m} = \frac{n^p - (-2)^p}{m} + (-1)^p. \quad \square$$

### Bài tập tự luyện

**Bài 3.** Cho $p$ là một số nguyên tố lẻ và số nguyên dương $n$. Tìm số các bộ $(x_1, x_2, \dots, x_{p-1})$ gồm $p - 1$ số tự nhiên sao cho tổng $x_1 + 2x_2 + \dots + (p - 1)x_{p-1}$ chia hết cho $p$, trong đó mỗi số $x_1, x_2, \dots, x_{p-1}$ đều không lớn hơn $n - 1$.

**Bài 4.** Cho $p$ là một số nguyên tố lẻ và số nguyên dương $n$ lớn hơn $2p$. Tìm số tập con $X$ của tập $\{1, 2, \dots, n\}$, biết rằng $X$ chứa đúng $2p$ phần tử và tổng tất cả các phần tử của $X$ chia hết cho $p$.

**Bài 5.** Cho hai số nguyên dương $m$ và $n$ trong đó $n + 2$ chia hết cho $m$. Hãy tính số các bộ năm số nguyên dương $(x, y, z, v, t)$ thỏa mãn điều kiện tổng $x + y + z + v + t$ chia hết cho $m$, trong đó mỗi số $x, y, z, v, t$ đều không lớn hơn $n$.

**Bài 6.** Cho $p$ là một số nguyên tố lẻ. Tìm số các tập con $X$ của tập $\{1, 2, \dots, 2p + 1\}$, biết rằng $X$ chứa đúng $p$ phần tử và tổng tất cả các phần tử của $X$ khi chia cho $p$ có số dư bằng $1$.
