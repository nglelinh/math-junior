---
layout: thtt_article
title: "Một số bài toán liên quan đến phương trình nghiệm nguyên"
slug: "06-mot-so-bai-toan-lien-quan-den-phuong-trinh-nghiem-nguyen"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 401
month: "11"
year: 2010
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/401/06-mot-so-bai-toan-lien-quan-den-phuong-trinh-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Trong các Kì thi Olympic Toán học Quốc gia và Quốc tế chúng ta thường gặp các bài toán về phương trình (PT) nghiệm nguyên. Các định nghĩa và định lí sau thường được sử dụng trong việc tìm lời giải cho các bài toán tìm nghiệm nguyên của một PT.

**1) Định lí nhỏ Fermat.** Nếu $p$ là số nguyên tố và $a$ là số nguyên không chia hết cho $p$ thì $a^{p-1} \equiv 1 \pmod{p}$.

**2) Số chính phương $(\bmod n)$**

**a) Định nghĩa.** Cho số nguyên dương $n \ge 2$. Số nguyên $a$ được gọi là số chính phương $(\bmod n)$ nếu tồn tại $x \in \mathbb{N}$ sao cho $x^2 \equiv a \pmod{n}$.

Dựa vào định nghĩa và định lí nhỏ Fermat bạn đọc tự chứng minh các kết quả b), d), e) sau:

**b) Định lí 1.** Cho số nguyên tố $p$.
i) Nếu $p = 2$ thì mọi số lẻ $a$ đều là số chính phương $(\bmod 2)$.
ii) Nếu $p > 2$ thì $a$ là số chính phương $(\bmod p)$ khi và chỉ khi $a^{\frac{p-1}{2}} \equiv 1 \pmod{p}$. Còn $a$ là số không chính phương $(\bmod p)$ khi và chỉ khi $a^{\frac{p-1}{2}} \equiv -1 \pmod{p}$.

**c) Kí hiệu Legendre.** Cho số nguyên tố lẻ $p$; $a$ là số nguyên không chia hết cho $p$. Kí hiệu $\left(\dfrac{a}{p}\right)$ được định nghĩa như sau:

$$\left(\frac{a}{p}\right) = \begin{cases} 1 & \text{nếu } a \text{ là số chính phương } (\bmod p) \\ -1 & \text{nếu } a \text{ là số không chính phương } (\bmod p). \end{cases}$$

**d) Định lí 2.** Cho số nguyên tố $p$ và số nguyên $a$ không chia hết cho $p$. Khi đó:
- $a^{\frac{p-1}{2}} \equiv \left(\dfrac{a}{p}\right) \pmod{p}$;
- Nếu $a \equiv b \pmod{p}$ ($a, b \in \mathbb{Z}; (a, p) = (b, p) = 1$) thì $\left(\dfrac{a}{p}\right) = \left(\dfrac{b}{p}\right)$;
- $\left(\dfrac{a}{p}\right)\cdot\left(\dfrac{b}{p}\right) = \left(\dfrac{ab}{p}\right)$ ($a, b \in \mathbb{Z}; (a, p) = (b, p) = 1$);
- $\left(\dfrac{a^2}{p}\right) = 1$; $\quad \left(\dfrac{-1}{p}\right) = (-1)^{\frac{p-1}{2}}$; $\quad \left(\dfrac{2}{p}\right) = (-1)^{\frac{p^2-1}{8}}$.

**e) Luật tương hỗ Gauss.** Nếu $p, q$ là các số nguyên tố lẻ và $p \ne q$ thì

$$\left(\frac{p}{q}\right)\cdot\left(\frac{q}{p}\right) = (-1)^{\frac{(p-1)(q-1)}{4}}.$$

Tiếp theo, chúng tôi xin giới thiệu một số bài toán về PT nghiệm nguyên với lời giải của chúng.

---

**Bài toán 1.** *Tìm tất cả các cặp số nguyên dương $(x, n)$ thỏa mãn $x^3 + 2x + 1 = 2^n$.* *(Olympic Serbia năm 2007)*

**Lời giải.** Giả sử $x, n$ là các số nguyên dương sao cho $x^3 + 2x + 1 = 2^n$ (1).

Nếu $n \le 2$ thì tìm được $n = 2$ và $x = 1$.

Giả sử $n \ge 3$, từ (1) ta thấy $x$ lẻ. Từ (1) có $x(x^2 + 2) = 2^n - 1$. Vì $x(x^2 + 2) \;\vdots\; 3$ nên $n$ chẵn.

Cũng từ (1) suy ra $x^3 + 2x + 3 = 2^n + 2 \Leftrightarrow (x + 1)(x^2 - x + 3) = 2^n + 2$.

Giả sử $p$ là một ước nguyên tố của $x^2 - x + 3$, suy ra $p$ lẻ và $-2$ là số chính phương $(\bmod p)$. Từ đó

$$1 = \left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{2}{p}\right) = (-1)^{\frac{p-1}{2}}\cdot (-1)^{\frac{p^2-1}{8}}.$$

Suy ra $p$ có dạng $8m + 1$ hoặc $8m + 3$ ($m \in \mathbb{N}$).

Ta có $x^3 + 2x + 1 \equiv 0 \pmod{8} \Rightarrow x \equiv 5 \pmod{8} \Rightarrow x^2 - x + 3 \equiv 7 \pmod{8}$. Đó là điều vô lí.

Vậy chỉ có một cặp số nguyên dương $(x; n)$ duy nhất thỏa mãn đề bài là $(x; n) = (1; 2)$. $\square$

---

**Bài toán 2.** *Chứng minh tồn tại vô số cặp số nguyên dương $(m; n)$ sao cho $\dfrac{m + 1}{n} + \dfrac{n + 1}{m}$ là một số nguyên dương.* *(Olympic Anh năm 2007)*

**Lời giải.** Ta chứng minh rằng PT

$$\frac{x + 1}{y} + \frac{y + 1}{x} = 4 \quad (1)$$

có vô số nghiệm nguyên dương. Thật vậy,

$$\text{PT (1)} \Leftrightarrow x^2 + (1 - 4y)x + y^2 + y = 0. \quad (2)$$

Ta thấy $(x_1 = 1, y_1 = 1)$ là một nghiệm nguyên dương của PT (2).

Xét dãy $(t_k)$ ($k \ge 1$) sao cho $t_1 = t_2 = 1$, $t_{k+2} = 4t_{k+1} - t_k - 1$ ($k \ge 1$).

Dễ dàng chứng minh được $t_{k+1} > t_k > 0, \forall k \ge 2$. Ta có $(t_1; t_2)$ là một nghiệm nguyên dương của PT (2). Giả sử $(t_k; t_{k+1})$ là một nghiệm nguyên dương của PT (2) tức là

$$t_k^2 + (1 - 4t_{k+1})t_k + t_{k+1}^2 + t_{k+1} = 0.$$

Xét

$$\begin{aligned}
t_{k+2}^2 + (1 - 4t_{k+1})t_{k+2} + t_{k+1}^2 + t_{k+1} &- \big(t_k^2 + (1 - 4t_{k+1})t_k + t_{k+1}^2 + t_{k+1}\big) \\
&= t_{k+2}^2 - t_k^2 + (1 - 4t_{k+1})(t_{k+2} - t_k) \\
&= (t_{k+2} - t_k)(t_{k+2} + t_k + 1 - 4t_{k+1}) = 0 \\
\Rightarrow t_{k+2}^2 + (1 - 4t_{k+1})t_{k+2} + t_{k+1}^2 + t_{k+1} &= 0.
\end{aligned}$$

Suy ra $(x; y) = (t_{k+1}; t_{k+2})$ cũng là nghiệm nguyên dương của PT (2).

Vì $t_{k+1} > t_k, \forall k \ge 2$ nên PT (1) có vô số nghiệm nguyên dương. Vậy tồn tại vô số cặp số nguyên dương $(m; n)$ sao cho $\dfrac{m + 1}{n} + \dfrac{n + 1}{m}$ là một số nguyên dương. $\square$

---

**Bài toán 3.** *Chứng minh rằng không tồn tại số nguyên dương $n$ sao cho $n^7 + 7$ là bình phương của một số nguyên dương.* *(Đề chọn Đội tuyển Hoa Kì thi IMO năm 2008)*

**Lời giải.** Giả sử $n^7 + 7 = a^2$ ($a \in \mathbb{N}^*$).

Khi đó $n^7 + 128 = a^2 + 121 \Rightarrow a^2 + 121 = (n + 2)(n^6 - 2n^5 + 4n^4 - 8n^3 + 16n^2 - 32n + 64)$.

Nếu $n$ chẵn thì $a^2 \equiv 7 \pmod{8}$. Đó là điều vô lí. Vậy $n$ lẻ, suy ra $n^2 \equiv 1 \pmod{4}$.

Đặt $b = n^6 - 2n^5 + 4n^4 - 8n^3 + 16n^2 - 32n + 64$ thì $b$ lẻ và

$$b \equiv n^6 - 2n^5 + n^4 - n^4 \equiv n^4(n - 1)^2 - n^4 \pmod{4}.$$

Vì $n^4 \equiv 1 \pmod{4}$ và $n - 1$ chẵn $\Rightarrow (n - 1)^2 \equiv 0 \pmod{4} \Rightarrow b \equiv -1 \pmod{4} \quad (*)$

$\Rightarrow b$ có ước nguyên tố dạng $4k + 3$ ($k \in \mathbb{N}$). Giả sử $p$ là ước nguyên tố dạng $4k + 3$ ($k \in \mathbb{N}$) của $b \Rightarrow a^2 + 121 \;\vdots\; p \Rightarrow p = 11$ và $a \;\vdots\; p \Rightarrow a = 11q$ ($q \in \mathbb{N}^*$) và $b \;\vdots\; 11$. Nếu $n + 2 \;\vdots\; 11$ thì $b \equiv 7\cdot 8^2 \pmod{11}$. Đó là điều vô lí.

Vậy $n + 2$ không chia hết cho $11$.

Mặt khác $a^2 + 121 \;\vdots\; 121 \Rightarrow b \;\vdots\; 121 \Rightarrow b = 121r$ ($r \in \mathbb{N}^*$, $r$ lẻ). Ta có

$$a^2 + 121 = 121(q^2 + 1) = (n + 2)b = 121r(n + 2) \Rightarrow r(n + 2) = q^2 + 1,$$

suy ra $r$ không có ước nguyên tố dạng $4t + 3$ ($t \in \mathbb{N}$) $\Rightarrow b \equiv 1 \pmod{4}$. Đó là điều vô lí với $(*)$.

Vậy không tồn tại số nguyên dương $n$ sao cho $n^7 + 7$ là bình phương của một số nguyên dương. $\square$

---

**Bài toán 4.** *Tìm tất cả các nghiệm nguyên không âm của phương trình $12^x + y^4 = 2008^z$.* *(Olympic Serbia năm 2008)*

**Lời giải.**

- **Cách 1.** Giả sử $x, y$ là các số nguyên không âm sao cho $12^x + y^4 = 2008^z$.

Nếu $z = 0$ thì $x = 0$, $y = 0$.

Nếu $z > 0$ thì $2008^z \;\vdots\; 2008$. Ta có $2008 = 251\cdot 2^3$.

Giả sử $x$ chẵn, khi đó $x = 2x_1$ ($x_1 \in \mathbb{N}^*$) $\Rightarrow (12^{x_1})^2 \equiv -y^4 \pmod{251}$. Áp dụng Định lí nhỏ Fermat ta có

$$1 \equiv (12^{x_1})^{250} \equiv (-y^2)^{250} \equiv -1 \pmod{251}.$$

Đó là điều vô lí.

Giả sử $x$ lẻ. Hiển nhiên $y$ chẵn, lúc đó $y = 2^u y_1$ ($y_1 \in \mathbb{N}^*$, $y_1$ lẻ, $u \in \mathbb{N}^*$) $\Rightarrow 2^{2x} 3^x + 2^{4u} y_1^4 = 2^{3z} 251^z$.

Ta có $2x \ne 4u$ (vì $x$ lẻ) nên $3z = 2x$ hoặc $3z = 4u$.

*Trường hợp 1.* $3z = 2x < 4u \Rightarrow z \;\vdots\; 2$ và $3^x + 2^{4u - 2x} y_1^4 = 251^z$. Vế trái có dạng $4k + 3$ ($k \in \mathbb{N}$) (vì $x$ lẻ), vế phải có dạng $4m + 1$ ($m \in \mathbb{N}$). Đó là điều vô lí.

*Trường hợp 2.* $3z = 4u < 2x \Rightarrow z \;\vdots\; 2$. Ta có $2^{2x - 4u}\cdot 3^x + y_1^4 = 251^z$. Vế phải có dạng $5k + 1$ ($k \in \mathbb{N}$).
  - Nếu $y_1$ không chia hết cho $5$ thì $y_1^4 \equiv 1 \pmod{5}$. Suy ra $2^{2x - 4u} 3^x \equiv 0 \pmod{5}$. Đó là điều vô lí.
  - Nếu $y_1 \;\vdots\; 5$ thì $1 \equiv 2^{2x - 4u} 3^x \equiv -3^x \equiv \pm 3 \pmod{5}$ (vì $x$ lẻ). Đó là điều vô lí.

Vậy PT đã cho có một nghiệm nguyên không âm duy nhất là $x = y = z = 0$.

- **Cách 2.** Giả sử $z > 0$ thì $y > 0$. Với $x$ chẵn thì vế trái có dạng $a^2 + b^2$, với $x$ lẻ thì vế trái có dạng $a^2 + 3b^2$, trong đó $a, b$ là các số nguyên dương không chia hết cho $251$. Tuy nhiên $-1$ và $-3$ không là số chính phương $(\bmod 251)$. Vậy PT đã cho không có nghiệm nguyên không âm thỏa mãn $z > 0$. $\square$

### Một số bài toán dành cho bạn đọc

1. Chứng minh rằng PT $x^2 + 5 = y^3$ không có nghiệm nguyên. *(Olympic Ba Lan năm 2007)*
2. Chứng minh rằng PT $\dfrac{x + 1}{y} + \dfrac{y + 1}{x} = 3$ có vô số nghiệm nguyên dương.
3. Cho số nguyên tố $p$. Chứng minh rằng số $3^p + 7p - 4$ không là bình phương của một số nguyên.
4. Tìm tất cả các số nguyên dương $n$ sao cho $n^3 - 1$ là bình phương của một số nguyên.
5. Tìm tất cả các số nguyên $a$ để tồn tại các số dương phân biệt $x, y$ sao cho $(ax^2 + 1)^2$ chia hết cho $axy + 1$.
6. Tìm tất cả các cặp số nguyên tố $(p; q)$ sao cho $2p^q - q^p = 7$.
