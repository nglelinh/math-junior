---
layout: thtt_article
title: "Lời giải đề thi vào lớp 10 chuyên Toán trường THPT Thực hành Sư phạm, ĐHSP TP. Hồ Chí Minh, năm học 2008 – 2009"
slug: "02-loi-giai-de-thi-vao-lop-10-chuyen-toan-thpt-thuc-hanh-su-pham-tphcm-2008-2009"
section: "Đề thi vào lớp 10"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh) giới thiệu"
issue: 381
month: "03"
year: 2009
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/381/02-loi-giai-de-thi-vao-lop-10-chuyen-toan-thpt-thuc-hanh-su-pham-tphcm-2008-2009/
---

*(Đề thi đã đăng trên THTT số 380, tháng 2 năm 2009)*

### Câu 1

Đặt $\sqrt{2x^2 + 5x + 12} = u$; $\sqrt{2x^2 + 3x + 2} = v$.

Ta có $u \ge 0, v \ge 0$ và

$$\begin{cases} u + v = x + 5 \\ u^2 - v^2 = 2(x + 5). \end{cases}$$

Từ đó suy ra

$$u^2 - v^2 = 2(u + v) \iff (u + v)(u - v - 2) = 0 \iff u + v = 0 \text{ hoặc } u - v - 2 = 0.$$

- Với $u + v = 0 \Rightarrow u = v = 0$ (do $u \ge 0, v \ge 0$). Không tồn tại $x$ thỏa mãn $u = v = 0$.
- Với $u - v - 2 = 0 \Rightarrow u = v + 2$, ta có

$$\sqrt{2x^2 + 5x + 12} = \sqrt{2x^2 + 3x + 2} + 2.$$

Bình phương hai vế rồi rút gọn ta được

$$\sqrt{2x^2 + 3x + 2} = \frac{x + 3}{2}.$$

Với điều kiện $x \ge -3$, bình phương hai vế rồi rút gọn ta được

$$7x^2 + 6x - 1 = 0 \iff x = -1 \quad \text{hoặc} \quad x = \frac{1}{7} \quad \text{(thỏa mãn)}.$$

Vậy phương trình đã cho có hai nghiệm $x \in \left\{-1;\; \frac{1}{7}\right\}$.

### Câu 2

Do $A$ và $B$ có tổng các chữ số bằng nhau nên $A$ và $B$ có cùng số dư khi chia cho $9$. Suy ra

$$|A - B| = \underbrace{111\cdots 1}_{n \text{ chữ số } 1} \;\vdots\; 9 \iff n \;\vdots\; 9.$$

Vì $n \in \mathbb{N}^*$ nên giá trị nhỏ nhất có thể của $n$ là $9$. Một cặp số tự nhiên $A, B$ thỏa mãn là

$$A = 9012345678;\qquad B = 8901234567.$$

### Câu 3

Ta có

$$\begin{aligned}
T &= \frac{a}{2 - a} + 1 + \frac{1 - a}{1 + a} + 1 - 2 = \frac{2}{2 - a} + \frac{2}{1 + a} - 2 \\
&= 2\left(\frac{3}{(2 - a)(1 + a)} - 1\right) = 2\left(\frac{3}{2 + a(1 - a)} - 1\right) \le 2\left(\frac{3}{2} - 1\right) = 1 \quad (\text{vì } 0 \le a \le 1).
\end{aligned}$$

Vậy $T_{\max} = 1$, đạt được khi và chỉ khi $a = 0$ hoặc $a = 1$.

Mặt khác, áp dụng BĐT Cauchy ta có

$$a(1 - a) \le \frac{(a + 1 - a)^2}{4} = \frac{1}{4}.$$

Suy ra

$$T \ge 2\left(\frac{3}{2 + \frac{1}{4}} - 1\right) = \frac{2}{3}.$$

Vậy $T_{\min} = \frac{2}{3}$, đạt được khi $a = 1 - a \iff a = \frac{1}{2}$.

### Câu 4

**1)** Đường tròn $(I)$ nội tiếp $\triangle ABD$ có $F \in AB$, $N \in BC$ là hai tiếp điểm; đường tròn $(K)$ nội tiếp $\triangle ACD$ tiếp xúc với $BC$ tại $P$; đường tròn $(O)$ bàng tiếp góc $A$ của $\triangle ABD$ có $G \in AB$, $H \in BC$ là hai tiếp điểm; đường tròn $(S)$ bàng tiếp góc $A$ của $\triangle ACD$ tiếp xúc với $BC$ tại $E$. Kẻ hai đường kính $MN$ và $PQ$ của đường tròn $(I)$ và đường tròn $(K)$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường tròn nội tiếp (I), (K) và bàng tiếp (O), (S) của hai tam giác ABD, ACD">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $MN \parallel QP$ và $MN = QP$, suy ra $MQ \parallel NP$.

Lại có $IF \parallel OG$ (cùng vuông góc với $AB$) nên

$$\frac{AI}{AO} = \frac{IF}{OG} = \frac{IM}{OH}.$$

Từ đây và do $IM \parallel OH$ suy ra $A, M, H$ thẳng hàng và

$$\frac{IM}{OH} = \frac{AM}{AH}. \qquad (1)$$

Chứng minh tương tự ta có $A, Q, E$ thẳng hàng và

$$\frac{KQ}{SE} = \frac{AQ}{AE}. \qquad (2)$$

Mặt khác, do $MQ \parallel BC$ nên

$$\frac{AM}{AH} = \frac{AQ}{AE}. \qquad (3)$$

Từ $(1)$, $(2)$ và $(3)$ suy ra $OH = SE$ (đpcm).

**2)** (Hình 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Quỹ tích tâm I của đường tròn ngoại tiếp tam giác CDE">
  <figcaption>Hình 2</figcaption>
</figure>

**Phần thuận.** Do $D \in \widehat{BC}$ nên $\widehat{CDA} = \frac{1}{2}\widehat{COA} = 45^\circ$. Mặt khác, $D \in (I)$ nên $\widehat{CIE} = 2\widehat{CDE} = 90^\circ$. Suy ra $\widehat{ECI} = 45^\circ = \widehat{OCB}$. Khi đó ta thấy $I$ thuộc đoạn $CB$.

- Khi $D \equiv C$ thì $E \equiv C \Rightarrow I \equiv C$.
- Khi $D \equiv B$ thì $E \equiv O \Rightarrow I \equiv M$ ($M$ là trung điểm cạnh $BC$).

Vậy $I$ thuộc đoạn thẳng cố định $CM$.

**Phần đảo.** Giả sử $I'$ là một điểm bất kì trên đoạn thẳng $CM$. Vẽ đường tròn tâm $I'$, bán kính $CI'$ cắt cung $BC$ và đoạn $OC$ thứ tự tại $D, E$. Ta có

$$\widehat{CEI'} = \widehat{ECI'} = 45^\circ \Rightarrow \widehat{CDE} = \frac{1}{2}\widehat{CI'E} = 45^\circ. \qquad (1)$$

Mặt khác,

$$\widehat{CDA} = \frac{1}{2}\widehat{COA} = 45^\circ. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $A, E, D$ thẳng hàng, do đó đường tròn $(I')$ là đường tròn ngoại tiếp $\triangle CDE$.

Vậy quỹ tích tâm $I$ của đường tròn ngoại tiếp tam giác $CDE$ là đoạn thẳng $CM$.
