---
layout: thtt_article
title: "Một cách sáng tạo bất đẳng thức trong tam giác"
slug: "08-mot-cach-sang-tao-bat-dang-thuc-trong-tam-giac"
section: "Diễn đàn dạy học toán"
author: "Phạm Bình Nguyên (GV THPT Kon Tum)"
issue: 411
month: "09"
year: 2011
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/411/08-mot-cach-sang-tao-bat-dang-thuc-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Bài viết giới thiệu một phương pháp hình thành các bất đẳng thức (BĐT) hình học trong tam giác dựa trên phương trình bậc ba của ba cạnh và hệ thống BĐT đối xứng cơ bản (tiếp nối hướng tiếp cận của Thái Viết Thảo trên THTT số 348 và 349).

Xét tam giác $ABC$ có độ dài ba cạnh $BC = a$, $CA = b$, $AB = c$, nửa chu vi $p$, bán kính đường tròn ngoại tiếp $R$ và bán kính đường tròn nội tiếp $r$.

### I. Một số kết quả cơ bản

#### 1. Phương trình bậc ba của ba cạnh tam giác

*Ba cạnh $a, b, c$ của tam giác $ABC$ là ba nghiệm của phương trình:*

$$t^3 - 2pt^2 + (p^2 + r^2 + 4Rr)t - 4pRr = 0 \quad (1).$$

**Chứng minh.** Theo định lí sin và công thức nhân đôi, ta có

$$a = 2R\sin A = 4R\sin\frac{A}{2}\cos\frac{A}{2} \quad (*).$$

Từ hệ thức bán kính đường tròn nội tiếp, ta có

$$p - a = r\cot\frac{A}{2} = \frac{r\cos\dfrac{A}{2}}{\sin\dfrac{A}{2}} \quad (**).$$

Kết hợp $(*)$ và $(**)$ suy ra

$$\sin^2\frac{A}{2} = \frac{ar}{4R(p - a)}, \qquad \cos^2\frac{A}{2} = \frac{a(p - a)}{4Rr}.$$

Cộng hai đẳng thức trên theo vế (với $\sin^2\dfrac{A}{2} + \cos^2\dfrac{A}{2} = 1$):

$$\frac{ar}{4R(p - a)} + \frac{a(p - a)}{4Rr} = 1 \Leftrightarrow r^2 a + a(p - a)^2 = 4Rr(p - a)$$

$$\Leftrightarrow a^3 - 2pa^2 + (p^2 + r^2 + 4Rr)a - 4pRr = 0.$$

Do đó $a$ là nghiệm của $(1)$. Tương tự $b$ và $c$ cũng là nghiệm của $(1)$. $\blacksquare$

#### 2. Bảy bất đẳng thức đối xứng cơ bản

Với $a, b, c > 0$, đặt $P = a + b + c$, $Q = ab + bc + ca$, $K = abc$. Ta có:

1. $P^2 \ge 3Q$ (2)
2. $P^3 \ge 27K$ (3)
3. $PQ \ge 9K$ (4)
4. $P^3 + 9K \ge 4PQ$ (5)
5. $2P^3 + 9K \ge 7PQ$ (6)
6. $P^2 Q + 3PK \ge 4Q^2$ (7)
7. $Q^2 \ge 3PK$ (8)

**Chứng minh.**
1. $(2) \Leftrightarrow (a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$ (đúng).
2. $(3) \Leftrightarrow a + b + c \ge 3\sqrt[3]{abc}$ (đúng theo AM–GM).
3. $(4) \Leftrightarrow a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \ge 0$ (đúng với $a, b, c > 0$).
4. $(5) \Leftrightarrow a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0$ (BĐT Schur bậc 3). Giả sử $a \ge b \ge c > 0$, khi đó $a(a - b)(a - c) \ge b(a - b)(b - c)$ nên $a(a - b)(a - c) + b(b - c)(b - a) \ge 0$, đồng thời $c(c - a)(c - b) \ge 0$, suy ra đpcm.
5. $(6) \Leftrightarrow (a + b)(a - b)^2 + (b + c)(b - c)^2 + (c + a)(c - a)^2 \ge 0$ (đúng).
6. $(7) \Leftrightarrow ab(a - b)^2 + bc(b - c)^2 + ca(c - a)^2 \ge 0$ (đúng).
7. $(8) \Leftrightarrow b^2(c - a)^2 + c^2(a - b)^2 + a^2(b - c)^2 \ge 0$ (đúng).

Trong cả bảy BĐT trên, dấu bằng xảy ra khi và chỉ khi $a = b = c$ (tam giác $ABC$ đều). $\blacksquare$

### II. Hình thành các bất đẳng thức trong tam giác

Theo định lí Viète áp dụng cho phương trình $(1)$, ta có:

$$\begin{cases} P = a + b + c = 2p \\ Q = ab + bc + ca = p^2 + r^2 + 4Rr \\ K = abc = 4pRr. \end{cases}$$

Thay trực tiếp bộ $(P, Q, K)$ vào bảy BĐT $(2)$–$(8)$ ta thu được ngay các BĐT hình học tương ứng:

1. Từ $(2)$: $(2p)^2 \ge 3(p^2 + r^2 + 4Rr) \Rightarrow$
   $$p^2 \ge 3r^2 + 12Rr \quad (9).$$
2. Từ $(3)$: $(2p)^3 \ge 27(4pRr) \Rightarrow$
   $$2p^2 \ge 27Rr \quad (10).$$
3. Từ $(4)$: $2p(p^2 + r^2 + 4Rr) \ge 9(4pRr) \Rightarrow$
   $$p^2 + r^2 \ge 14Rr \quad (11).$$
4. Từ $(5)$: $(2p)^3 + 9(4pRr) \ge 4\cdot 2p(p^2 + r^2 + 4Rr) \Rightarrow$
   $$R \ge 2r \quad (12).$$
5. Từ $(6)$: $2(2p)^3 + 9(4pRr) \ge 7(2p)(p^2 + r^2 + 4Rr) \Rightarrow$
   $$p^2 \ge 7r^2 + 10Rr \quad (13).$$
6. Từ $(7)$: $(2p)^2(p^2 + r^2 + 4Rr) + 3(2p)(4pRr) \ge 4(p^2 + r^2 + 4Rr)^2 \Rightarrow$
   $$2p^2 Rr \ge p^2 r^2 + r^4 + 16R^2 r^2 + 8Rr^3 \quad (14).$$
7. Từ $(8)$: $(p^2 + r^2 + 4Rr)^2 \ge 3(2p)(4pRr) \Rightarrow$
   $$p^2 + r^2 + 4Rr \ge 2S\cdot\frac{\sqrt{6R}}{\sqrt{r}} \quad (15).$$

### Bài tập đề nghị

Chứng minh rằng với mọi tam giác $ABC$ ta có:

1. $ab + bc + ca \le 2(p^2 - r^2 - 4Rr)$.
2. $p \ge 3\sqrt{3}\,r$.
3. $a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S$.
4. $p^2 \ge 8Rr + 11r^2$.
5. $4R^2 \ge p^2 - 3r^2 - 4Rr$.
6. $p^2 + 5r^2 \ge 16Rr$.
7. $p^2 + r^2 + 4Rr \ge 4\sqrt{3}\,S$.
8. $p \le \dfrac{3\sqrt{3}}{2}R$.
9. $9R^2 \ge 2p^2 - 2r^2 - 8Rr$.
10. $\sqrt{3}\,S \le r + 4R$ *(bản in ghi $\sqrt{3} \le r + 4R$)*.
