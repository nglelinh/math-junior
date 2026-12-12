---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi lớp 9 tỉnh Bình Định, năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-binh-dinh-2022-2023"
section: "Hướng dẫn giải đề thi"
author: "Bùi Văn Chi (giới thiệu)"
issue: 552
month: 6
year: 2023
magazine_pages: "7–11"
pages: "7–11"
lang: vi
permalink: /thtt/552/02-huong-dan-giai-de-thi-hsg-lop-9-binh-dinh-2022-2023/
---

**Bài 1.**
1) *Giải hệ phương trình:* $\begin{cases} x^3 - 5x = y^3 - 5y \quad (1) \\ x^4 + y^2 = 2 \quad (2). \end{cases}$
2) *Giải phương trình:* $\sqrt{3}(x^2 - 3x + 1) = -\sqrt{x^4 + x^2 + 1}$.

**Lời giải.**

1) Biến đổi $(1) \Leftrightarrow (x - y)(x^2 + xy + y^2 - 5) = 0$.
- Nếu $x = y$: thay vào $(2)$ được $x^4 + x^2 - 2 = 0 \Leftrightarrow (x - 1)(x + 1)(x^2 + 2) = 0 \Leftrightarrow x = \pm 1$. Thu được $(1; 1)$ và $(-1; -1)$.
- Nếu $x^2 + xy + y^2 = 5$ (3) và $x^4 + y^2 = 2$ (4): từ (3) có $5 = x^2 + xy + y^2 \ge 3xy \Rightarrow xy \le \dfrac{5}{3}$ (5). Từ (4) có $y^2 = 2 - x^4$, thay vào (3) được $xy = x^4 - x^2 + 3$ (6). Từ (5) và (6) suy ra $x^4 - x^2 + \dfrac{4}{3} \le 0 \Leftrightarrow \left(x^2 - \dfrac{1}{2}\right)^2 + \dfrac{13}{12} \le 0$ (vô lý).

Vậy hệ có $2$ nghiệm $(1; 1)$ và $(-1; -1)$.

2) Theo BĐT Cauchy: $x^4 + x^2 + 1 \ge 3\sqrt[3]{x^4\cdot x^2\cdot 1} = 3x^2 \Rightarrow \text{VP} = -\sqrt{x^4 + x^2 + 1} \le -\sqrt{3}\lvert x \rvert$ (dấu "=" khi $x^2 = 1$).
Mặt khác $x^2 - 2x + 1 \ge 0 \Leftrightarrow x^2 - 3x + 1 \ge -x \Rightarrow \text{VT} \ge -\sqrt{3}x$.
Do đó $\text{VT} = \text{VP} \Leftrightarrow -\sqrt{3}\lvert x \rvert = -\sqrt{3}x$ và $x^2 = 1 \Leftrightarrow x = 1$. Vậy phương trình có nghiệm duy nhất $x = 1$.

**Bài 2.**
1) *Cho các số thực $x, y$ thỏa mãn $x - 2y + 4 < 0$. Tìm giá trị nhỏ nhất của biểu thức:*
$$P = y^2 - 4x + \frac{4(y^2 - 4x)}{(x - 2y + 4)^2}.$$
2) *Cho đa thức $P(x) = x^4 + ax^3 + bx^2 + cx + d$. Biết $P(1) = 10, P(2) = 20, P(3) = 30$. Tính giá trị biểu thức $H = \dfrac{P(12) + P(-8)}{2023}$.*

**Lời giải.**

1) Từ $x - 2y + 4 < 0 \Rightarrow -4x > -8y + 16 \Rightarrow y^2 - 4x > (y - 4)^2 \ge 0$. Áp dụng BĐT Cauchy:
$$P = (y^2 - 4x)\left(1 + \frac{4}{(x - 2y + 4)^2}\right) \ge (y^2 - 4x)\cdot\frac{4}{\lvert x - 2y + 4 \rvert}.$$
Dấu "=" xảy ra khi $\lvert x - 2y + 4 \rvert = 2 \Leftrightarrow x - 2y + 4 = -2 \Leftrightarrow x = 2y - 6$. Khi đó $P = 2(y^2 - 8y + 24) = 2[(y - 4)^2 + 8] \ge 16$, dấu "=" khi $y = 4, x = 2$. Vậy $\min P = 16$ khi $x = 2, y = 4$.

2) Từ $P(1) = 10, P(2) = 20, P(3) = 30$ giải hệ theo tham số $a$ ta được $b = -6a - 25,\ c = 11a + 70,\ d = -6a - 36$.
Thay vào tính được $P(12) + P(-8) = (1216 - 1248 + 44 - 12)a + (24832 - 5200 + 280 - 72) = 19840$.
Vậy $H = \dfrac{19840}{2023}$.

**Bài 3.** *Cho tam giác nhọn $ABC$ nội tiếp $(O)$ và điểm $P$ nằm trong tam giác ($P \neq O$). $AP$ cắt $(O)$ tại $D$, dựng đường kính $DE, AF$. $EP, FP$ cắt $(O)$ tại $G, I$; $K = AI \cap DG$; $H$ là hình chiếu của $K$ trên $OP$; $OP$ cắt $EF$ tại $M$.*
1) *Chứng minh $HO$ là phân giác của góc $\widehat{IHD}$.*
2) *Chứng minh $KD \perp DM$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 3 Đề thi HSG Bình Định">
</figure>

1) Ta có $\widehat{KIF} = 90^\circ$, $\widehat{KGP} = 90^\circ$ và $\widehat{KHP} = 90^\circ$, suy ra $5$ điểm $I, K, H, G, P$ cùng thuộc đường tròn đường kính $KP$.
Do đó $\widehat{IHP} = \widehat{IGP} = \widehat{IDE}$, suy ra tứ giác $IHDO$ nội tiếp. Vì $OI = OD$ nên $\widehat{IHO} = \widehat{OHD}$, tức $HO$ là phân giác góc $\widehat{IHD}$.

2) Tứ giác $ADFE$ là hình chữ nhật tâm $O$, $M, O, P$ thẳng hàng nên $O$ là trung điểm của $MP$ và $DE$, do đó $EPDM$ là hình bình hành $\Rightarrow MD \parallel EP$. Vì $EP \perp GD$ nên $MD \perp GD$, hay $KD \perp MD$.

**Bài 4.** *Cho $\triangle ABC$ có các đường phân giác trong $AD, BE, CF$ cắt nhau tại $I$. Chứng minh rằng:*
$$\sqrt{\frac{ID}{IA} } + \sqrt{\frac{IE}{IB} } + \sqrt{\frac{IF}{IC} } > 2.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-02-2.svg' | relative_url }}" alt="Tam giác ABC với các đường phân giác AD, BE, CF">
</figure>

Đặt $BC = a, CA = b, AB = c$. Theo tính chất đường phân giác: $DB = \dfrac{ac}{b + c}$ và $\dfrac{ID}{IA} = \dfrac{BD}{AB} = \dfrac{a}{b + c}$. Tương tự $\dfrac{IE}{IB} = \dfrac{b}{c + a},\ \dfrac{IF}{IC} = \dfrac{c}{a + b}$.
Vì $0 < a < b + c$ nên theo BĐT Cauchy: $\sqrt{a(b + c)} < \dfrac{a + b + c}{2}$. Suy ra:
$$\sqrt{\frac{a}{b + c} } + \sqrt{\frac{b}{c + a} } + \sqrt{\frac{c}{a + b} } = \frac{a}{\sqrt{a(b + c)} } + \frac{b}{\sqrt{b(c + a)} } + \frac{c}{\sqrt{c(a + b)} } > \frac{2(a + b + c)}{a + b + c} = 2.$$

**Bài 5.** *Cho đa giác đều có $2n$ đỉnh ($n \in \mathbb{N},\ n \ge 3$). Có bao nhiêu tam giác có đỉnh là đỉnh của đa giác và có một góc lớn hơn $100^\circ$?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-02-3.svg' | relative_url }}" alt="Đa giác đều 2n đỉnh nội tiếp đường tròn (O)">
</figure>

Gọi $(O)$ là đường tròn ngoại tiếp đa giác đều $A_1A_2\dots A_{2n}$. Mỗi cạnh căng một cung nhỏ có số đo $\alpha = \dfrac{180^\circ}{n}$.
Gọi $k$ là số tự nhiên nhỏ nhất khác $0$ sao cho $k\alpha > 20^\circ \Leftrightarrow \dfrac{k}{n} > \dfrac{1}{9}$.
Xét nửa đường tròn đường kính $A_1A_{n+1}$: trên cung nhỏ $\wideparen{A_{n+1}A_{k+1} }$ (không kể $2$ đầu mút) có $n - k - 1$ đỉnh; mỗi đỉnh nhìn cạnh $A_{n+1}A_{k+1}$ dưới góc $\dfrac{1}{2}(180^\circ + k\alpha) > 100^\circ$, tạo thành $n - k - 1$ tam giác, và chọn $3$ đỉnh trong $n - k - 1$ đỉnh này tạo thành $C_{n-k-1}^3$ tam giác. Cộng thêm đối xứng qua hai phía của đường kính $A_1A_{n+1}$, theo bài giải ta có $2\left[2(n - k - 1) + C_{n-k-1}^3\right]$ tam giác (với quy ước $C_{n-k-1}^3 = 0$ nếu $n - k - 1 < 3$).

*(Bùi Văn Chi — 21/2 Lê Hồng Phong, TP. Quy Nhơn, Bình Định giới thiệu)*
