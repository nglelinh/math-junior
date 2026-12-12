---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 438)"
slug: "11-giai-bai-ky-truoc-438"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 442
month: "04"
year: 2014
magazine_pages: "18-26"
pages: "18-26"
lang: vi
permalink: /thtt/442/11-giai-bai-ky-truoc-438/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/438 (Lớp 6)

**Đề bài.** Tìm các số nguyên tố $a, b, c$ (có thể bằng nhau) sao cho
$$a(a+1) + b(b+1) = c(c+1).$$

**Lời giải.** Không mất tính tổng quát, giả sử $2 \le b \le a$. Từ đẳng thức đã cho suy ra $c > a \ge b \ge 2$, do đó $c$ là số nguyên tố lẻ. Biến đổi phương trình về dạng
$$a(a+1) = c(c+1) - b(b+1) = (c-b)(c+b+1).$$
Vì $a$ nguyên tố nên $a \mid (c-b)$ hoặc $a \mid (c+b+1)$.
- Nếu $a \mid (c-b)$ thì $c - b \ge a$, đồng thời $c + b + 1 > a + 1$, suy ra $(c-b)(c+b+1) > a(a+1)$ (vô lí).
- Suy ra $a \mid (c+b+1)$. Đặt $c + b + 1 = ka$ ($k \in \mathbb{N}^*$), kéo theo $a + 1 = k(c-b)$.

Vì $c - b < c + b + 1$ nên $k > 1$. Mặt khác $c = b + \frac{a+1}{k}$, thay vào $c + b + 1 = ka$ được
$$2bk + k + a + 1 = k^2 a.$$
Vì $b \le a$ và $a \ge 2$, ta có $k^2 a \le 2ak + k + a + 1 \Rightarrow a(k^2 - 2k - 1) \le k + 1$. Với $k \ge 4$ thì $2(k^2 - 2k - 1) > k + 1$, không thỏa mãn. Vậy $k \in \{2, 3\}$.
- Nếu $k = 2$: $4b + 3 = 3a \Rightarrow 3 \mid b \Rightarrow b = 3$ (do $b$ nguyên tố). Khi đó $a = 5$, kéo theo $c = 2a - b - 1 = 6$ (không nguyên tố, loại).
- Nếu $k = 3$: $6b + 4 = 8a \iff 3b = 4a - 2$. Do $3b$ chẵn và $b$ nguyên tố nên $b = 2$. Suy ra $a = 2$ và $c = 3a - b - 1 = 3$ (thỏa mãn).

Vậy $(a, b, c) = (2, 2, 3)$. *(Việt Hải)*

---

## Bài T2/438 (Lớp 7)

**Đề bài.** Cho tam giác $ABC$ vuông cân tại $A$, $E$ là trung điểm $AC$. Đường thẳng qua $A$ vuông góc với $BE$ cắt $BC$ tại $D$. Chứng minh rằng $AD = 2ED$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-11-t2-438.svg' | relative_url }}" alt="Hình vẽ bài T2/438">
  <figcaption>Hình vẽ bài T2/438</figcaption>
</figure>

**Lời giải.** Qua $C$ kẻ đường thẳng vuông góc với $AC$, cắt tia $AD$ tại $F$.
Xét hai tam giác vuông $\triangle ABE$ và $\triangle CAF$ có $AB = CA$ và $\widehat{ABE} = \widehat{CAF}$ (cùng phụ với $\widehat{AEB}$), suy ra $\triangle ABE = \triangle CAF$ (cạnh góc vuông – góc nhọn). Do đó $CF = AE = EC$.

Vì $\triangle ABC$ vuông cân tại $A$ nên $\widehat{ACB} = 45^\circ$, suy ra $\widehat{DCF} = 90^\circ - 45^\circ = 45^\circ = \widehat{DCE}$. Xét $\triangle DCE$ và $\triangle DCF$ có $CD$ chung, $\widehat{DCE} = \widehat{DCF}$, $CE = CF$, nên $\triangle DCE = \triangle DCF$ (c.g.c). Suy ra $\widehat{EDC} = \widehat{FDC}$.

Trên tia đối của tia $ED$ lấy điểm $G$ sao cho $EG = ED$ (khi đó $DG = 2ED$). Xét $\triangle AEG$ và $\triangle CED$ có $EA = EC$, $\widehat{AEG} = \widehat{CED}$ (đối đỉnh), $EG = ED$, suy ra $\triangle AEG = \triangle CED$ (c.g.c). Do đó $\widehat{EAG} = \widehat{ECD} = 45^\circ$ và $\widehat{AGE} = \widehat{CDE} = \widehat{CDF}$.

Mặt khác, vì $CF \parallel AB$ nên $\widehat{CFD} = \widehat{BAD} = 90^\circ - \widehat{DAC}$. Trong $\triangle DCF$ có $\widehat{DCF} = 45^\circ$, suy ra
$$\widehat{CDF} = 135^\circ - \widehat{CFD} = 135^\circ - (90^\circ - \widehat{DAC}) = 45^\circ + \widehat{DAC} = \widehat{EAG} + \widehat{DAC} = \widehat{DAG}.$$
Vậy $\widehat{AGD} = \widehat{DAG}$, nên $\triangle DAG$ cân tại $D$, dẫn đến $AD = DG = 2ED$. *(Nguyễn Xuân Bình)*

---

## Bài T3/438

**Đề bài.** Tìm các số nguyên dương $x, y, t$ ($t \le 6$) thỏa mãn
$$x^2 + y^2 - 4x - 2y - 7t - 2 = 0.$$

**Lời giải.** Viết lại phương trình dưới dạng
$$(x - 2)^2 + (y - 1)^2 = 7(t + 1).$$
Một số chính phương chia cho $7$ chỉ có thể dư $0, 1, 2$ hoặc $4$. Tổng hai số dư trong tập $\{0, 1, 2, 4\}$ chia hết cho $7$ chỉ khi cả hai số dư đều bằng $0$. Do đó $7 \mid (x - 2)$ và $7 \mid (y - 1)$, kéo theo $49 \mid 7(t + 1) \Rightarrow 7 \mid (t + 1)$.

Vì $1 \le t \le 6$ nên $2 \le t + 1 \le 7$, suy ra $t + 1 = 7 \Rightarrow t = 6$. Thay lại vào phương trình:
$$(x - 2)^2 + (y - 1)^2 = 49.$$
Đặt $x - 2 = 7u, \; y - 1 = 7v$ ($u, v \in \mathbb{Z}$), ta có $u^2 + v^2 = 1$. Vì $x, y \ge 1$ nên $u, v \ge 0$, suy ra $(u, v) \in \{(0, 1), (1, 0)\}$.

Vậy nghiệm nguyên dương của phương trình là $(x, y, t) \in \{(2; 8; 6), \; (9; 1; 6)\}$. *(Trần Hữu Nam)*

---

## Bài T4/438

**Đề bài.** Tìm phần nguyên $[A]$ của tổng
$$A = 1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{2013}}.$$

**Lời giải.** Với mọi số nguyên dương $n \ge 2$, ta có
$$2(\sqrt{n+1} - \sqrt{n}) = \frac{2}{\sqrt{n+1} + \sqrt{n}} < \frac{1}{\sqrt{n}} < \frac{2}{\sqrt{n} + \sqrt{n-1}} = 2(\sqrt{n} - \sqrt{n-1}).$$
- **Chặn trên:** Cộng từ $n = 2$ đến $2013$ ta được
  $$A < 1 + 2(\sqrt{2013} - 1) = 2\sqrt{2013} - 1 < 2\sqrt{2025} - 1 = 89.$$
- **Chặn dưới:** Cộng từ $n = 4$ đến $2013$ ta được
  $$A > 1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + 2(\sqrt{2014} - \sqrt{4}) = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + 2\sqrt{2014} - 3.$$
  Theo cách ước lượng không dùng máy tính của bạn Lê Phước Định (THCS Kim Đồng, Hội An): $\frac{1}{\sqrt{2}} > \frac{7}{10}$, $\frac{1}{\sqrt{3}} > \frac{11}{20}$, và $2014 > \frac{128881}{64} = \left(\frac{359}{8}\right)^2 \Rightarrow 2\sqrt{2014} > \frac{359}{4}$. Do đó
  $$A > \frac{7}{10} + \frac{11}{20} + \frac{359}{4} - 3 = 88.$$

Từ $88 < A < 89$ suy ra $[A] = 88$. *(Nguyễn Anh Quân)*

---

## Bài T5/438

**Đề bài.** Cho tam giác $ABC$ nhọn có hai đường cao $BE, CF$. Kẻ $FI, EJ \perp BC$ ($I, J \in BC$). Lấy $K \in AB, L \in AC$ sao cho $KI \parallel AC$ và $LJ \parallel AB$. Chứng minh rằng $EI, FJ, KL$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-11-t5-438.svg' | relative_url }}" alt="Hình vẽ bài T5/438">
  <figcaption>Hình vẽ bài T5/438</figcaption>
</figure>

**Lời giải.** Gọi $O = EI \cap FJ$.
1. Ta có $\widehat{KFI} = \widehat{FCB}$ (cùng phụ $\widehat{IFC}$) $= 90^\circ - \widehat{ABC} = 90^\circ - \widehat{LJC} = \widehat{EJL}$ (do $LJ \parallel AB$ nên $\widehat{LJC} = \widehat{ABC}$).
2. Mặt khác $\widehat{IKF} = \widehat{ELJ}$ vì cả hai góc cùng bù với $\widehat{BAC}$ (do $KI \parallel AC$ và $LJ \parallel AB$).

Suy ra $\triangle KFI \sim \triangle LJE$ (g.g), dẫn đến
$$\frac{KF}{LJ} = \frac{FI}{EJ}. \tag{1}$$
Lại có $FI \parallel EJ$ (cùng vuông góc $BC$) nên $\triangle FOI \sim \triangle JOE$ (g.g), suy ra
$$\frac{FO}{OJ} = \frac{FI}{EJ}. \tag{2}$$
Kết hợp (1), (2) và $\widehat{KFO} = \widehat{LJO}$ (so le trong do $AB \parallel LJ$), ta được $\triangle KFO \sim \triangle LJO$ (c.g.c). Do đó $\widehat{FOK} = \widehat{JOL}$; vì hai góc ở vị trí đối đỉnh nên $K, O, L$ thẳng hàng. Vậy $EI, FJ, KL$ đồng quy tại $O$. *(Nguyễn Thanh Hồng)*

---

## Bài T6/438

**Đề bài.** Giải phương trình
$$13\sqrt{2x^2 - x^4} + 9\sqrt{2x^2 + x^4} = 32.$$

**Lời giải.** Điều kiện xác định: $2x^2 - x^4 \ge 0 \iff -\sqrt{2} \le x \le \sqrt{2}$.

**Cách 1 (Bất đẳng thức Cô-si).** Áp dụng bất đẳng thức AM-GM cho các số không âm:
$$13\sqrt{2x^2 - x^4} = \frac{13}{2}\sqrt{x^2(8 - 4x^2)} \le \frac{13\big(x^2 + 8 - 4x^2\big)}{4} = 26 - \frac{39}{4}x^2,$$
$$9\sqrt{2x^2 + x^4} = \frac{3}{2}\sqrt{9x^2(8 + 4x^2)} \le \frac{3\big(9x^2 + 8 + 4x^2\big)}{4} = 6 + \frac{39}{4}x^2.$$
Cộng vế theo vế thu được
$$13\sqrt{2x^2 - x^4} + 9\sqrt{2x^2 + x^4} \le 32.$$
Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} x^2 = 8 - 4x^2 \\ 9x^2 = 8 + 4x^2 \end{cases} \iff 5x^2 = 8 \iff x = \pm \frac{2\sqrt{10}}{5}$$
(thỏa mãn điều kiện xác định).

**Cách 2 (Bất đẳng thức Bunyakovsky).** Áp dụng bất đẳng thức Cauchy–Schwarz:
$$\text{VT}^2 = \left(\sqrt{13}\cdot\sqrt{13(2x^2-x^4)} + \sqrt{27}\cdot\sqrt{3(2x^2+x^4)}\right)^2 \le (13 + 27)\big[13(2x^2-x^4) + 3(2x^2+x^4)\big]$$
$$= 40(32x^2 - 10x^4) = 40\left[\frac{128}{5} - 10\left(x^2 - \frac{8}{5}\right)^2\right] \le 1024 = 32^2.$$
Suy ra $\text{VT} \le 32$. Dấu bằng đạt được khi và chỉ khi $x^2 = \frac{8}{5} \iff x = \pm \frac{2\sqrt{10}}{5}$.

Vậy phương trình có hai nghiệm $x = \pm \frac{2\sqrt{10}}{5}$. *(Phạm Thị Bạch Ngọc)*

---

## Bài T7/438

**Đề bài.** Cho hai số thực $x, y$ thỏa mãn $x - y \ge 0$, $x + y \ge 0$ và
$$\sqrt{\left(\frac{x+y}{2}\right)^3} + \sqrt{\left(\frac{x-y}{2}\right)^3} = 27.$$
Tìm giá trị nhỏ nhất của $x$.

**Lời giải.** Đặt $a = \sqrt{\frac{x+y}{2}} \ge 0$ và $b = \sqrt{\frac{x-y}{2}} \ge 0$. Khi đó giả thiết trở thành $a^3 + b^3 = 27$, còn $x = a^2 + b^2$.

Vì $a, b \ge 0$ nên $a^3 + b^3 \le (a^2 + b^2)\sqrt{a^2 + b^2} = (a^2 + b^2)^{3/2}$ (do $a \le \sqrt{a^2+b^2}$ và $b \le \sqrt{a^2+b^2}$, nên $a^3 + b^3 \le a^2\sqrt{a^2+b^2} + b^2\sqrt{a^2+b^2} = (a^2+b^2)^{3/2}$). Suy ra
$$x^{3/2} = (a^2 + b^2)^{3/2} \ge 27 = 9^{3/2} \implies x \ge 9.$$
Dấu bằng xảy ra khi và chỉ khi $a = 0, b = 3$ hoặc $a = 3, b = 0$, tương ứng với $x = 9$ và $y = \pm 9$.

Vậy $\min x = 9$, đạt được khi $(x, y) = (9; 9)$ hoặc $(x, y) = (9; -9)$. *(Nguyễn Anh Dũng)*

---

## Bài T8/438

**Đề bài.** Cho tam giác $ABC$ có độ dài các cạnh $a, b, c$, nửa chu vi $p$, trung tuyến $m_a$ và các phân giác trong $l_b, l_c$. Chứng minh rằng
$$m_a + l_b + l_c \le p\sqrt{3}.$$

**Lời giải.** Từ công thức đường phân giác $l_b = \frac{2\sqrt{ca\,p(p-b)}}{c+a}$ và bất đẳng thức AM-GM $2\sqrt{ca} \le c+a$, ta có
$$l_b \le \sqrt{p(p-b)}, \qquad l_c \le \sqrt{p(p-c)}.$$
Mặt khác, đặt $x = p - b > 0, \; y = p - c > 0$, khi đó $b = p - x, \; c = p - y, \; a = x + y$. Theo công thức đường trung tuyến ta có:
$$4m_a^2 = 2(p-x)^2 + 2(p-y)^2 - (x+y)^2 = 4p^2 - 4p(x+y) + (x-y)^2.$$
Ta chứng minh $4m_a^2 \le 2p\big(2p - (\sqrt{x} + \sqrt{y})^2\big)$:
$$4p^2 - 4p(x+y) + (x-y)^2 \le 4p^2 - 2p(x+y) - 4p\sqrt{xy} \iff (x - y)^2 \le 2p(x + y - 2\sqrt{xy}) = 2p(\sqrt{x} - \sqrt{y})^2$$
$$\iff (\sqrt{x} - \sqrt{y})^2\big[(\sqrt{x} + \sqrt{y})^2 - 2p\big] \le 0.$$
Bất đẳng thức cuối luôn đúng vì $(\sqrt{x} + \sqrt{y})^2 \le 2(x + y) = 2a < 2p$. Do đó
$$m_a \le \sqrt{\frac{p\big(2p - (\sqrt{x}+\sqrt{y})^2\big)}{2}}.$$
Áp dụng bất đẳng thức Cauchy–Schwarz:
$$m_a + l_b + l_c \le \sqrt{p}\left(\sqrt{\frac{2p - (\sqrt{x}+\sqrt{y})^2}{2}} + \sqrt{x} + \sqrt{y}\right)$$
$$\le \sqrt{p} \cdot \sqrt{(1 + 2)\left[\frac{2p - (\sqrt{x}+\sqrt{y})^2}{2} + \frac{(\sqrt{x}+\sqrt{y})^2}{2}\right]} = \sqrt{p \cdot 3p} = p\sqrt{3}.$$
Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. *(Hồ Quang Vinh)*

---

## Bài T9/438

**Đề bài.**
a) Cho các số hữu tỉ $a_1, a_2, \dots, a_n$ sao cho tổng $\sum_{i=1}^n a_i^m$ là số nguyên với mọi số nguyên dương $m$. Chứng minh rằng $a_1, a_2, \dots, a_n$ đều là số nguyên.
b) Kết luận ở câu a) còn đúng không nếu chỉ giả thiết $a_1, a_2, \dots, a_n$ là các số thực?

**Lời giải.**
a) Viết mỗi số hữu tỉ dưới dạng phân số tối giản $a_i = \frac{p_i}{q_i}$ ($p_i \in \mathbb{Z}, q_i \in \mathbb{N}^*, (p_i, q_i) = 1$) và đặt $Q = \operatorname{BCNN}(q_1, \dots, q_n)$. Khi đó $a_i = \frac{k_i}{Q}$ với $k_i \in \mathbb{Z}$.

Giả sử phản chứng rằng không phải mọi $a_i$ đều nguyên, tức là $Q > 1$. Gọi $p$ là một ước nguyên tố của $Q$. Khi đó phải tồn tại $i_0 \in \{1, \dots, n\}$ sao cho $p \nmid k_{i_0}$ (nếu $p \mid k_i$ với mọi $i$ thì $Q' = Q/p < Q$ vẫn là bội chung của $q_1, \dots, q_n$, trái với tính nhỏ nhất của $Q$).

Gọi $r_i$ là số dư khi chia $k_i$ cho $p$. Ta có $0 \le r_i < p$ với mọi $i$ và $0 < r_{i_0} < p$, nên $\sum_{i=1}^n r_i^m > 0$. Mặt khác $k_i \equiv r_i \pmod p \Rightarrow k_i^m \equiv r_i^m \pmod p$, và do $\sum_{i=1}^n a_i^m \in \mathbb{Z}$ nên
$$\sum_{i=1}^n r_i^m \equiv \sum_{i=1}^n k_i^m = \left(\sum_{i=1}^n a_i^m\right) Q^m \equiv 0 \pmod{p^m}$$
(chính xác hơn theo lập luận số dư trong lời giải gốc: $p^m \mid \sum_{i=1}^n k_i^m$, suy ra với $r_i \in [0, p)$ thỏa $r_i \equiv k_i \pmod p$ ta xét trường hợp $m$ đủ lớn, hoặc dùng $0 < \sum r_i^m$ chia hết cho $p^m$ cho $1 \le \sum_{i=1}^n \left(\frac{r_i}{p}\right)^m$ với mọi $m \in \mathbb{Z}^+$). Vì $0 \le \frac{r_i}{p} < 1$ nên $\lim_{m \to \infty} \sum_{i=1}^n \left(\frac{r_i}{p}\right)^m = 0$, mâu thuẫn. Vậy $Q = 1$, tức là mọi $a_i$ đều là số nguyên.

b) Kết luận không còn đúng với các số thực. Xét $n = 2$ với $a_1 = 1 - \sqrt{2}, \; a_2 = 1 + \sqrt{2}$ (đều là số vô tỉ). Đặt $S_m = a_1^m + a_2^m$; vì $a_1, a_2$ là nghiệm của phương trình $t^2 - 2t - 1 = 0$ nên ta có hệ thức truy hồi
$$S_{m+2} = 2S_{m+1} + S_m \quad (\forall m \ge 1).$$
*(Lưu ý: bản in trên tạp chí in nhầm là $S_{m+2} = 2S_m + S_m$.)* Vì $S_1 = 2 \in \mathbb{Z}$ và $S_2 = 6 \in \mathbb{Z}$, quy nạp suy ra $S_m \in \mathbb{Z}$ với mọi $m \in \mathbb{Z}^+$. *(Đặng Hùng Thắng)*

---

## Bài T10/438

**Đề bài.** Tìm tất cả các hàm số liên tục $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn với mọi $x, y \in \mathbb{R}$:
$$f(x) + f(y) + 2 = 2f\left(\frac{x+y}{2}\right) + 2f\left(\frac{x-y}{2}\right).$$

**Lời giải.** Đặt $g(x) = f(x) - 1$, hàm $g$ liên tục trên $\mathbb{R}$ và phương trình đã cho tương đương với
$$g(x) + g(y) = 2g\left(\frac{x+y}{2}\right) + 2g\left(\frac{x-y}{2}\right), \quad \forall x, y \in \mathbb{R}.$$
Cho $x = y = 0$ được $2g(0) = 4g(0) \Rightarrow g(0) = 0$.
Thay $x$ bởi $(n+1)x$ và $y$ bởi $(n-1)x$ ($n \in \mathbb{Z}$) ta được:
$$g\big((n+1)x\big) + g\big((n-1)x\big) = 2g(nx) + 2g(x).$$
Chú ý hằng đẳng thức $(n+1)^2 + (n-1)^2 = 2n^2 + 2$ cùng với $g(0) = 0$ và $g(-x) = g(x)$ (thay $y = -x$ vào phương trình hàm), bằng quy nạp theo $n \in \mathbb{Z}$ suy ra
$$g(nx) = n^2 g(x), \quad \forall n \in \mathbb{Z}, \; \forall x \in \mathbb{R}.$$
Với mọi số hữu tỉ $r = \frac{p}{q}$ ($p \in \mathbb{Z}, q \in \mathbb{N}^*, (p,q) = 1$), ta có
$$p^2 g(1) = g(p) = g\left(q \cdot \frac{p}{q}\right) = q^2 g\left(\frac{p}{q}\right) \implies g(r) = a r^2,$$
trong đó $a = g(1)$. Với $x \in \mathbb{R}$ bất kì, chọn dãy số hữu tỉ $(r_n)$ hội tụ về $x$. Do $g$ liên tục trên $\mathbb{R}$ nên
$$g(x) = \lim_{n \to \infty} g(r_n) = \lim_{n \to \infty} a r_n^2 = a x^2.$$
Vậy $f(x) = ax^2 + 1$ với mọi $x \in \mathbb{R}$ ($a \in \mathbb{R}$ tùy ý). Thử lại thấy mọi hàm dạng này đều thỏa mãn. *(Nguyễn Minh Đức)*

---

## Bài T11/438

**Đề bài.** Cho tam giác $ABC$ có ba cạnh $a, b, c$, các trung tuyến $m_a, m_b, m_c$ và điểm $M$ bất kì trong mặt phẳng. Chứng minh rằng:
a) $\left(\dfrac{m_b}{b} + \dfrac{m_c}{c}\right)\dfrac{MA}{a} + \left(\dfrac{m_c}{c} + \dfrac{m_a}{a}\right)\dfrac{MB}{b} + \left(\dfrac{m_a}{a} + \dfrac{m_b}{b}\right)\dfrac{MC}{c} \ge 3;$
b) $\left(\dfrac{b}{m_b} + \dfrac{c}{m_c}\right)\dfrac{MA}{a} + \left(\dfrac{c}{m_c} + \dfrac{a}{m_a}\right)\dfrac{MB}{b} + \left(\dfrac{a}{m_a} + \dfrac{b}{m_b}\right)\dfrac{MC}{c} \ge 4.$

**Lời giải.** Ta sử dụng ba bổ đề sau:
- **Bổ đề 1.** Với mọi số thực dương $u, v, w$ và $x, y, z \ge 0$, ta có
  $$(v+w)x + (w+u)y + (u+v)z \ge 2\sqrt{(uv+vw+wu)(xy+yz+zx)}.$$
- **Bổ đề 2.** Với mọi điểm $M$ trong mặt phẳng tam giác $ABC$, ta có bất đẳng thức quen thuộc
  $$\frac{MA \cdot MB}{ab} + \frac{MB \cdot MC}{bc} + \frac{MC \cdot MA}{ca} \ge 1.$$
- **Bổ đề 3.** Trong mọi tam giác $ABC$ ta có:
  $$(i)\; \frac{m_a m_b}{ab} + \frac{m_b m_c}{bc} + \frac{m_c m_a}{ca} \ge \frac{9}{4}; \qquad (ii)\; \frac{ab}{m_a m_b} + \frac{bc}{m_b m_c} + \frac{ca}{m_c m_a} \ge 4.$$

Áp dụng trực tiếp:
a) Trong Bổ đề 1, thay $(u, v, w) = \left(\frac{m_a}{a}, \frac{m_b}{b}, \frac{m_c}{c}\right)$ và $(x, y, z) = \left(\frac{MA}{a}, \frac{MB}{b}, \frac{MC}{c}\right)$, kết hợp Bổ đề 2 và Bổ đề 3(i) thu được vế trái $\ge 2\sqrt{\frac{9}{4} \cdot 1} = 3$.
b) Trong Bổ đề 1, thay $(u, v, w) = \left(\frac{a}{m_a}, \frac{b}{m_b}, \frac{c}{m_c}\right)$ và $(x, y, z) = \left(\frac{MA}{a}, \frac{MB}{b}, \frac{MC}{c}\right)$, kết hợp Bổ đề 2 và Bổ đề 3(ii) thu được vế trái $\ge 2\sqrt{4 \cdot 1} = 4$. *(TH&TT)*

---

## Bài T12/438

**Đề bài.** Cho tam giác $ABC$ cân tại $A$. Đường tròn $\omega$ tiếp xúc với các cạnh $AB, AC$ và cắt cạnh $BC$ lần lượt tại $K, L$. Đoạn thẳng $AK$ cắt $\omega$ tại $M$. Gọi $P, Q$ lần lượt là các điểm đối xứng của $K$ qua $B, C$. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $MPQ$. Chứng minh rằng $M, O$ và tâm $I$ của đường tròn $\omega$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-11-t12-438.svg' | relative_url }}" alt="Hình vẽ bài T12/438">
  <figcaption>Hình vẽ bài T12/438</figcaption>
</figure>

**Lời giải.** Gọi $D, E$ là tiếp điểm của $\omega$ với $AB, AC$. Vì $A$ là giao điểm hai tiếp tuyến $AD, AE$ và $AK$ cắt $\omega$ tại $M, K$ nên tứ giác $MDKE$ là tứ giác điều hòa. Do đó chùm đường thẳng
$$D(MKBE) = D(MKDE) = -1.$$
Vì $\triangle ABC$ cân tại $A$ và $AD = AE$ nên $DE \parallel BC$, tức là $DE \parallel PK$. Kết hợp với $BP = BK$, theo tính chất chùm điều hòa ta cũng có
$$D(PKBE) = -1.$$
Suy ra $D(MKBE) = D(PKBE)$, kéo theo hai tia $DM, DP$ trùng nhau, hay $M, D, P$ thẳng hàng. Hoàn toàn tương tự, $M, E, Q$ thẳng hàng.

Vì $DE \parallel PQ$ nên theo định lí Thales ta có
$$\frac{\overline{MP}}{\overline{MD}} = \frac{\overline{MQ}}{\overline{ME}} = k.$$
Xét phép vị tự tâm $M$ tỉ số $k$, kí hiệu $V_M^k$: phép vị tự này biến các điểm $M, D, E$ lần lượt thành $M, P, Q$, do đó biến đường tròn $\omega = (MDE)$ thành đường tròn $(O) = (MPQ)$. Suy ra tâm $I$ của $\omega$ biến thành tâm $O$ của $(O)$, vậy $M, I, O$ thẳng hàng. *(Nguyễn Minh Hà)*

---

## Bài L1/438

**Đề bài.** Ba xi lanh giống hệt nhau có khối lượng $m$ được xếp chồng lên nhau trên mặt sàn nằm ngang (hai xi lanh dưới tiếp xúc nhau, xi lanh thứ ba đặt lên trên). Bỏ qua mọi ma sát. Tác dụng một lực $\vec{F}$ nằm ngang hướng vào trục của xi lanh bên trái ở hàng dưới. Tìm giá trị nhỏ nhất và lớn nhất của $F$ để cả ba xi lanh luôn tiếp xúc với nhau trong quá trình chuyển động.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-11-l1-438-a.svg' | relative_url }}" alt="Sơ đồ ba xi lanh bài L1/438">
  <figcaption>Sơ đồ bố trí ba xi lanh (Bài L1/438)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-11-l1-438-b.svg' | relative_url }}" alt="Phân tích lực bài L1/438">
  <figcaption>Phân tích các phản lực tương tác giữa ba xi lanh</figcaption>
</figure>

**Lời giải.** Khi ba xi lanh luôn tiếp xúc nhau, cả hệ chuyển động như một vật rắn khối lượng $3m$ với cùng gia tốc ngang
$$a = \frac{F}{3m}. \tag{1}$$
*(Lưu ý: bản in trên tạp chí ghi nhầm $a = \frac{F}{m}$ ở công thức (1), nhưng các phép tính kế tiếp đều sử dụng đúng $F = 3ma$.)*

Chọn hệ trục $Oxy$ với $Ox$ nằm ngang hướng theo $\vec{F}$ và $Oy$ thẳng đứng hướng lên. Gọi $N_1, N_2$ lần lượt là phản lực giữa xi lanh trên (số 3) với xi lanh trái (số 1) và xi lanh phải (số 2); $N_3$ là phản lực ngang giữa hai xi lanh dưới.
- Xét xi lanh số 3: $\vec{P} + \vec{N}_1 + \vec{N}_2 = m\vec{a}$. Chiếu lên $Ox$ và $Oy$ (các đường nối tâm tạo thành tam giác đều):
  $$(N_1 - N_2)\cos 60^\circ = ma \implies N_1 - N_2 = 2ma, \tag{2}$$
  $$(N_1 + N_2)\cos 30^\circ = mg \implies N_1 + N_2 = \frac{2mg}{\sqrt{3}}. \tag{3}$$
  Từ (2) và (3) suy ra
  $$N_1 = m\left(\frac{g}{\sqrt{3}} + a\right), \qquad N_2 = m\left(\frac{g}{\sqrt{3}} - a\right).$$
- Xét xi lanh số 2 theo phương $Ox$:
  $$N_3 + N_2 \cos 60^\circ = ma \implies N_3 = ma - \frac{N_2}{2} = \frac{m}{2}\left(3a - \frac{g}{\sqrt{3}}\right).$$

Điều kiện để ba xi lanh luôn tiếp xúc là $N_1 \ge 0, \; N_2 \ge 0, \; N_3 \ge 0$:
- $N_2 \ge 0 \iff a \le \dfrac{g}{\sqrt{3}} \iff F = 3ma \le mg\sqrt{3}$.
- $N_3 \ge 0 \iff a \ge \dfrac{g}{3\sqrt{3}} \iff F = 3ma \ge \dfrac{mg}{\sqrt{3}}$.

Vậy $F_{\min} = \dfrac{mg}{\sqrt{3}}$ và $F_{\max} = mg\sqrt{3}$. *(Đặng Thanh Hải)*

---

## Bài L2/438

**Đề bài.** Trong không gian có trọng trường đều gia tốc $\vec{g}$ và điện trường thẳng đứng hướng lên từ mặt đất với độ lớn phụ thuộc vào độ cao $x$ theo công thức $E_x = E\left(1 - \dfrac{x}{h}\right)$. Một quả cầu nhỏ khối lượng $m$, điện tích $q > 0$ được thả không vận tốc đầu từ độ cao $h$. Tìm vận tốc cực đại của quả cầu trong quá trình chuyển động (bỏ qua sức cản không khí).

**Lời giải.** Chọn trục $Oy$ thẳng đứng hướng xuống, gốc $O$ tại vị trí thả vật. Khi vật ở độ cao $x$ thì $y = h - x$, nên $E_x = E\frac{y}{h}$. Hợp lực theo chiều $Oy$ tác dụng lên quả cầu là
$$F = mg - qE_x = mg - \frac{qEy}{h}.$$
Xét hai trường hợp:
- **Trường hợp 1 ($mg < qE$).** Tồn tại vị trí cân bằng $y_{cb} \in (0, h)$ tại đó $F = 0$:
  $$mg - \frac{qE y_{cb}}{h} = 0 \implies y_{cb} = \frac{mgh}{qE}.$$
  Vật đạt vận tốc cực đại tại $y = y_{cb}$. Áp dụng định lí động năng:
  $$\frac{mv_{\max}^2}{2} = \int_0^{y_{cb}} \left(mg - \frac{qEy}{h}\right)\mathrm{d}y = \frac{(mg)^2 h}{2qE} \implies v_{\max} = g\sqrt{\frac{mh}{qE}}.$$
- **Trường hợp 2 ($mg \ge qE$).** Hợp lực luôn hướng xuống trên suốt quãng đường rơi $[0, h]$, nên vận tốc đạt cực đại ngay khi chạm đất ($y = h$). Theo định lí động năng:
  $$\frac{mv_{\max}^2}{2} = \int_0^h \left(mg - \frac{qEy}{h}\right)\mathrm{d}y = mgh - \frac{qEh}{2} \implies v_{\max} = \sqrt{2gh - \frac{qEh}{m}}.$$
*(Lưu ý: ở dòng kết luận trên bản in tạp chí in $\sqrt{2gh - \frac{qEh}{2m}}$, thực tế từ $\frac{mv_{\max}^2}{2} = mgh - \frac{qEh}{2}$ nhân hai vế với $\frac{2}{m}$ cho $v_{\max} = \sqrt{2gh - \frac{qEh}{m}}$.)* *(Nguyễn Xuân Quang)*
