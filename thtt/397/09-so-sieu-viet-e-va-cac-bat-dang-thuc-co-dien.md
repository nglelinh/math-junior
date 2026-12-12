---
layout: thtt_article
title: "Số siêu việt e và các bất đẳng thức cổ điển"
slug: "09-so-sieu-viet-e-va-cac-bat-dang-thuc-co-dien"
section: "Từ kho tàng toán học"
author: "Lê Quốc Hán (GV Khoa Toán – Trường Đại học Vinh)"
issue: 397
month: "07"
year: 2010
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/397/09-so-sieu-viet-e-va-cac-bat-dang-thuc-co-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/photos/header-kho-tang.webp' | relative_url }}" alt="Từ kho tàng toán học">
</figure>

### 1. Các bất đẳng thức cổ điển

- **Bất đẳng thức Cauchy**, mang tên nhà toán học Pháp Augustin-Louis Cauchy (1789–1857):

$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n} \quad \text{với } a_i \ge 0,\; i = 1, 2, \dots, n.$$

Trường hợp $n = 2$ đã xuất hiện từ thời Ai Cập cổ đại (2900–1167 TCN), nhưng A. L. Cauchy là người đầu tiên chứng minh chặt chẽ cho trường hợp tổng quát. Trong số hàng chục cách chứng minh hiện nay, nổi bật là phương pháp quy nạp tiến–lùi (quy nạp Cauchy):
  - *Bước 1 (quy nạp tiến):* Chứng minh BĐT đúng cho $n = 2^m$ bằng quy nạp theo $m$.
  - *Bước 2 (quy nạp lùi):* Giả sử BĐT đúng với $n + 1$, chứng minh đúng với $n$ bằng cách đặt $a_{n+1} = \dfrac{a_1 + a_2 + \dots + a_n}{n}$.

- **Bất đẳng thức Cauchy – Schwarz (Bunyakovsky):**

$$(a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2 \le (a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2).$$

Có thể chứng minh bằng đồng nhất thức Cauchy–Lagrange:

$$\sum_{i=1}^n a_i^2 \cdot \sum_{i=1}^n b_i^2 = \left(\sum_{i=1}^n a_i b_i\right)^2 + \sum_{i > j} (a_i b_j - a_j b_i)^2,$$

hoặc xét tam thức bậc hai $f(t) = At^2 + 2Bt + C \ge 0 \; (\forall t) \Rightarrow \Delta' \le 0$ hay $B^2 \le AC$, với $A = \sum_{i=1}^n a_i^2,\; B = \sum_{i=1}^n a_i b_i,\; C = \sum_{i=1}^n b_i^2$.

- **Bất đẳng thức Bernoulli**, mang tên nhà toán học Thụy Sĩ Jacob Bernoulli I (1654–1705):

Với mọi số thực $a > -1$ và mọi số nguyên dương $n$, ta luôn có

$$(1 + a)^n \ge 1 + na.$$

Có thể chứng minh bằng quy nạp theo $n$ hoặc khai triển nhị thức Newton $(a+b)^n$.

- **Bất đẳng thức Hölder**, mang tên nhà toán học Đức O. Hölder (1859–1937):

$$\left|\sum_{i=1}^n a_i b_i\right| \le \left(\sum_{i=1}^n |a_i|^p\right)^{\frac{1}{p}} \cdot \left(\sum_{i=1}^n |b_i|^q\right)^{\frac{1}{q}},$$

trong đó $p, q > 0$ thoả mãn $\dfrac{1}{p} + \dfrac{1}{q} = 1$. *(Lưu ý: bản in tạp chí in nhầm dấu cộng $+$ thay cho dấu nhân $\cdot$ giữa hai tổng ở vế phải.)* BĐT Bunyakovsky là trường hợp riêng khi $p = q = 2$.

- **Bất đẳng thức Minkowski**, mang tên nhà toán học Đức H. Minkowski (1864–1909):

$$\left(\sum_{i=1}^n (a_i + b_i)^p\right)^{\frac{1}{p}} \le \left(\sum_{i=1}^n a_i^p\right)^{\frac{1}{p}} + \left(\sum_{i=1}^n b_i^p\right)^{\frac{1}{p}},$$

trong đó $a_i, b_i > 0$ và $p \ge 1$.

- **Bất đẳng thức Tchebychev**, mang tên nhà toán học Nga P. L. Tchebychev (1821–1894):

Nếu $a_1 \ge a_2 \ge \dots \ge a_n,\; b_1 \ge b_2 \ge \dots \ge b_n$ (hoặc $a_1 \le a_2 \le \dots \le a_n,\; b_1 \le b_2 \le \dots \le b_n$) thì

$$\frac{a_1 b_n + a_2 b_{n-1} + \dots + a_n b_1}{n} \le \frac{a_1 + a_2 + \dots + a_n}{n}\cdot\frac{b_1 + b_2 + \dots + b_n}{n} \le \frac{a_1 b_1 + a_2 b_2 + \dots + a_n b_n}{n}.$$

### 2. Số $e$ và phép tính lôgarit

Giữa thế kỉ XVII, các nhà toán học nghiên cứu dãy số $u_n = \left(1 + \dfrac{1}{n}\right)^n$ với $n \in \mathbb{N}^*$. Dùng BĐT Bernoulli ta có $u_n > 2$; dùng BĐT Cauchy chứng minh được $u_n < 3$, nên $2 < u_n < 3$. Hơn nữa $u_{n+1} > u_n$, nên khi $n \to +\infty$, dãy $(u_n)$ hội tụ về một giới hạn hữu hạn — số vô tỉ siêu việt $e$:

$$e = 1 + \frac{1}{1!} + \frac{1}{2!} + \dots + \frac{1}{n!} + \dots \quad (n! = 1\cdot 2\cdots n).$$

Với $a > 0, a \ne 1, b > 0$ và $a^n = b$, phép toán tìm $n$ khi biết $a$ và $b$ gọi là phép lấy lôgarit cơ số $a$ của $b$, kí hiệu $n = \log_a b$:
- Khi $a = 10$: $n$ là *lôgarit thập phân* của $b$, viết $n = \lg b$ hoặc $n = \log b$.
- Khi $a = e$: $n$ là *lôgarit tự nhiên* hay *lôgarit Neper* (mang tên J. Neper, 1550–1617), viết $n = \ln b$. Một kết quả đáng ngạc nhiên là

$$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots + (-1)^{n+1}\frac{1}{n} + \dots = \ln 2.$$

Hai số siêu việt $\pi$ và $e$ liên hệ qua **công thức Euler** $e^{i\pi} = -1$ ($i^2 = -1$), suy ra từ **công thức Moivre** (Abraham De Moivre, 1667–1754):

$$(\cos\varphi + i\sin\varphi)^n = \cos(n\varphi) + i\sin(n\varphi) \quad \text{hay} \quad (e^{i\varphi})^n = e^{ni\varphi}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/09-so-do-luy-thua-can-logarit.svg' | relative_url }}" alt="Sơ đồ liên hệ giữa phép nâng lên luỹ thừa, phép khai căn và phép lấy lôgarit">
  <figcaption>Sơ đồ liên hệ giữa ba phép toán: phép nâng lên luỹ thừa, phép khai căn và phép lấy lôgarit</figcaption>
</figure>

### Bài tập

**Bài 1.** Chứng minh các bất đẳng thức Cauchy, Bunyakovsky, Bernoulli.

**Bài 2.** Giả sử $a_1, a_2, \dots, a_n$ là các số thực dương. Chứng minh rằng

$$\sqrt[n]{a_1 a_2 \dots a_n} \le \frac{n}{\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n}} \le \frac{a_1 + a_2 + \dots + a_n}{n} \le \sqrt{\frac{a_1^2 + a_2^2 + \dots + a_n^2}{n}}.$$

*(Lưu ý: bất đẳng thức đầu tiên theo chiều đúng là trung bình điều hòa $\le$ trung bình nhân, tức $\dfrac{n}{\frac{1}{a_1}+\dots+\frac{1}{a_n}} \le \sqrt[n]{a_1 a_2 \dots a_n} \le \dfrac{a_1+\dots+a_n}{n} \le \sqrt{\dfrac{a_1^2+\dots+a_n^2}{n}}$.)*

**Bài 3.** Giả sử $u_n = \left(1 + \dfrac{1}{n}\right)^n$ trong đó $n$ là số nguyên dương. Chứng minh rằng: a) $2 < u_n < 3$; b) $u_{n+1} > u_n$.
