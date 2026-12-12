---
layout: thtt_article
title: "Một số bất đẳng thức liên quan đến đường phân giác trong của tam giác dưới góc độ lượng giác"
slug: "08-mot-so-bat-dang-thuc-duong-phan-giac-trong-luong-giac"
section: "Phương pháp giải toán"
author: "Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)"
issue: 548
month: 2
year: 2023
magazine_pages: "34–41"
pages: "34–41"
lang: vi
permalink: /thtt/548/08-mot-so-bat-dang-thuc-duong-phan-giac-trong-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong *Toán học và Tuổi trẻ* số 545 tháng 11 năm 2022 có bài viết *"Một số bất đẳng thức liên quan đến tâm đường tròn nội tiếp tam giác"* của bạn Hoàng Minh Quân. Trong bài viết này tác giả tiếp tục khai thác các bất đẳng thức về đường phân giác trong của tam giác dưới góc độ lượng giác.

## I. Kiến thức cơ sở

Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$, các đường phân giác trong $AA_1, BB_1, CC_1$ lần lượt cắt đường tròn tâm $O$ tại $A_2, B_2, C_2$. Đặt $AB = c, BC = a, CA = b$, gọi $I$ là tâm đường tròn nội tiếp và $r$ là bán kính đường tròn nội tiếp tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-08-1.svg' | relative_url }}" alt="Tam giác ABC nội tiếp (O) với các đường phân giác AA1, BB1, CC1 cắt (O) tại A2, B2, C2">
  <figcaption>Tam giác $ABC$ nội tiếp $(O)$, tâm nội tiếp $I$ và các giao điểm $A_1, B_1, C_1; A_2, B_2, C_2$.</figcaption>
</figure>

Sử dụng hệ thức $\dfrac{r}{R} = 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$, ta có:

$$IA = \frac{r}{\sin\frac{A}{2} } = 4R\sin\frac{B}{2}\sin\frac{C}{2},\qquad IB = 4R\sin\frac{C}{2}\sin\frac{A}{2},\qquad IC = 4R\sin\frac{A}{2}\sin\frac{B}{2}.$$

Lại có $\widehat{BIA_2} = \dfrac{\widehat{A} }{2} + \dfrac{\widehat{B} }{2} = \widehat{IBA_2}$, nên $\triangle BA_2I$ cân tại $A_2$, suy ra:

$$IA_2 = BA_2 = 2R\sin\frac{A}{2},\qquad IB_2 = 2R\sin\frac{B}{2},\qquad IC_2 = 2R\sin\frac{C}{2}.$$

Ta có $AA_1 = \dfrac{2bc\cos\frac{A}{2} }{b + c}$, lúc đó:

$$IA_1 = AA_1 - IA = \frac{4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} }{\cos\frac{B - C}{2} },\quad IB_1 = \frac{4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} }{\cos\frac{C - A}{2} },\quad IC_1 = \frac{4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} }{\cos\frac{A - B}{2} }.$$

Từ $BA_1 = \dfrac{ac}{b + c}$, $CA_1 = \dfrac{ab}{b + c}$ và $AA_1 \cdot A_1A_2 = BA_1 \cdot CA_1$, suy ra:

$$A_1A_2 = \frac{a^2}{2(b + c)\cos\frac{A}{2} },\qquad B_1B_2 = \frac{b^2}{2(c + a)\cos\frac{B}{2} },\qquad C_1C_2 = \frac{c^2}{2(a + b)\cos\frac{C}{2} }.$$

## II. Các bất đẳng thức liên quan đến đường phân giác trong của tam giác

### 1. Bất đẳng thức liên quan tới bán kính đường tròn ngoại tiếp

**Bài toán 1.** $IA + IB + IC \le 3R$.

*Chứng minh.* BĐT $\Leftrightarrow \sin\dfrac{A}{2}\sin\dfrac{B}{2} + \sin\dfrac{B}{2}\sin\dfrac{C}{2} + \sin\dfrac{C}{2}\sin\dfrac{A}{2} \le \dfrac{3}{4}$. Ta có $\text{VT} \le \dfrac{1}{3}\!\left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}\right)^2 \le \dfrac{1}{3}\cdot\left(\dfrac{3}{2}\right)^2 = \dfrac{3}{4}$ (đpcm).

**Bài toán 2.** $\dfrac{1}{IA} + \dfrac{1}{IB} + \dfrac{1}{IC} \ge \dfrac{3}{R}$.

*Chứng minh.* BĐT $\Leftrightarrow \sum \dfrac{1}{\sin\frac{A}{2}\sin\frac{B}{2} } \ge 12$. Theo BĐT Cauchy và $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$:

$$\text{VT} \ge \frac{3}{\sqrt[3]{\left(\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\right)^2} } \ge 12\text{ (đpcm)}.$$

**Bài toán 3.** $IA_2 + IB_2 + IC_2 \le 3R$.

*Chứng minh.* BĐT $\Leftrightarrow 2\left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}\right) \le 3 \Leftrightarrow \sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \dfrac{3}{2}$ (đúng).

**Bài toán 4.** $\dfrac{1}{IA_2} + \dfrac{1}{IB_2} + \dfrac{1}{IC_2} \ge \dfrac{3}{R}$.

*Chứng minh.* BĐT $\Leftrightarrow \sum \dfrac{1}{\sin\frac{A}{2} } \ge 6$. Theo Cauchy, $\text{VT} \ge \dfrac{3}{\sqrt[3]{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} } } \ge 6$ (đpcm).

**Bài toán 5.** $IA_1 + IB_1 + IC_1 \le \dfrac{3R}{2}$.

*Chứng minh.* BĐT tương đương với:

$$\frac{8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} }{\cos\frac{A-B}{2}\cos\frac{B-C}{2}\cos\frac{C-A}{2} }\left(\sum_{\text{cyc} } \cos\frac{A-B}{2}\cos\frac{B-C}{2}\right) \le 3.$$

Do mỗi $\cos \le 1$, $\text{VT} \le \dfrac{24\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} }{\cos\frac{A-B}{2}\cos\frac{B-C}{2}\cos\frac{C-A}{2} }$. Ta chứng minh $\dfrac{8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} }{\cos\frac{A-B}{2}\cos\frac{B-C}{2}\cos\frac{C-A}{2} } \le 1$. Nhân cả tử và mẫu với $\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}$, điều này tương đương với:

$$(\sin A + \sin B)(\sin B + \sin C)(\sin C + \sin A) \ge 8\sin A\sin B\sin C,$$

đúng theo BĐT Cauchy cho từng nhân tử.

**Bài toán 6.** $\dfrac{1}{IA_1} + \dfrac{1}{IB_1} + \dfrac{1}{IC_1} \ge \dfrac{6}{R}$.

*Chứng minh.* BĐT $\Leftrightarrow \sum \dfrac{\cos\frac{B-C}{2} }{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} } \ge 24$. Biến đổi $\dfrac{\cos\frac{B-C}{2} }{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} } = \dfrac{\sin B + \sin C}{\sin A\sin\frac{B}{2}\sin\frac{C}{2} }$. Áp dụng BĐT Cauchy cho ba số hạng:

$$\text{VT} \ge 3\sqrt[3]{\frac{(\sin A + \sin B)(\sin B + \sin C)(\sin C + \sin A)}{\sin A\sin B\sin C \cdot \sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} } } \ge 3\sqrt[3]{8 \cdot 64} = 24\text{ (đpcm)}.$$

**Bài toán 7.** $A_1A_2 + B_1B_2 + C_1C_2 \ge \dfrac{3R}{2}$.

*Chứng minh.* Ta có $A_1A_2 = \dfrac{a^2}{2(b + c)\cos\frac{A}{2} } = \dfrac{2R\sin^2\frac{A}{2} }{\cos\frac{B-C}{2} } \ge 2R\sin^2\frac{A}{2}$. Tương tự cho $B_1B_2, C_1C_2$. Suy ra:

$$\text{VT} \ge 2R\left(\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2}\right) = 2R\cdot\frac{3 - (\cos A + \cos B + \cos C)}{2} \ge \frac{3R}{2}\text{ (đpcm)}.$$

**Bài toán 8.** $\dfrac{1}{A_1A_2} + \dfrac{1}{B_1B_2} + \dfrac{1}{C_1C_2} \ge \dfrac{6}{R}$.

*Chứng minh.* BĐT $\Leftrightarrow \sum \dfrac{\cos\frac{B-C}{2} }{\sin^2\frac{A}{2} } \ge 12 \Leftrightarrow \sum \dfrac{\sin B + \sin C}{\sin A\sin\frac{A}{2} } \ge 12$. Áp dụng BĐT Cauchy với $\prod(\sin A + \sin B) \ge 8\sin A\sin B\sin C$ và $\dfrac{1}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} } \ge 8$, ta được $\text{VT} \ge 3\sqrt[3]{8 \cdot 8} = 12$ (đpcm).

### 2. Các bất đẳng thức liên quan đến tỷ lệ các đoạn nằm trên đường phân giác trong

**Bài toán 1.** $\dfrac{IA_1}{IA} + \dfrac{IB_1}{IB} + \dfrac{IC_1}{IC} \ge \dfrac{3}{2}$.

*Chứng minh.* $\dfrac{IA_1}{IA} = \dfrac{\sin\frac{A}{2} }{\cos\frac{B-C}{2} } = \dfrac{\sin A}{\sin B + \sin C}$. BĐT trở thành $\sum \dfrac{\sin A}{\sin B + \sin C} \ge \dfrac{3}{2}$, đúng theo BĐT Nesbitt.

**Bài toán 2.** $\dfrac{IA}{IA_1} + \dfrac{IB}{IB_1} + \dfrac{IC}{IC_1} \ge 6$.

*Chứng minh.* $\dfrac{IA}{IA_1} = \dfrac{\sin B + \sin C}{\sin A}$. BĐT $\Leftrightarrow \sum \dfrac{\sin B + \sin C}{\sin A} \ge 6$, đúng theo BĐT Cauchy cho từng cặp $\left(\dfrac{\sin A}{\sin B}, \dfrac{\sin B}{\sin A}\right)$, v.v.

**Bài toán 3.** $\dfrac{A_1A_2}{IA} + \dfrac{B_1B_2}{IB} + \dfrac{C_1C_2}{IC} \ge \dfrac{3}{2}$.

*Chứng minh.* $\dfrac{A_1A_2}{IA} = \dfrac{\sin^2\frac{A}{2} }{2\cos\frac{B-C}{2}\sin\frac{B}{2}\sin\frac{C}{2} } \ge \dfrac{\sin^2\frac{A}{2} }{2\sin\frac{B}{2}\sin\frac{C}{2} }$. Tương tự và cộng theo vế rồi áp dụng Cauchy:

$$\sum \frac{A_1A_2}{IA} \ge \frac{1}{2}\sum \frac{\sin^2\frac{A}{2} }{\sin\frac{B}{2}\sin\frac{C}{2} } \ge \frac{3}{2}\text{ (đpcm)}.$$

**Bài toán 4.** $\dfrac{IA}{A_1A_2} + \dfrac{IB}{B_1B_2} + \dfrac{IC}{C_1C_2} \ge 6$.

*Chứng minh.* Khai triển $\dfrac{IA}{A_1A_2} = \dfrac{2\sin\frac{B}{2}\sin\frac{C}{2}\cos\frac{B-C}{2} }{\sin^2\frac{A}{2} } = \dfrac{\sin B\sin C}{2\sin^2\frac{A}{2} } + \dfrac{2\sin^2\frac{B}{2}\sin^2\frac{C}{2} }{\sin^2\frac{A}{2} }$. Biến đổi:

$$\frac{\sin B\sin C}{2\sin^2\frac{A}{2} } = \frac{\cos^2\frac{B-C}{2} }{2\sin^2\frac{A}{2} } - \frac{1}{2} = \frac{1}{2}\!\left(\frac{\sin B + \sin C}{\sin A}\right)^2 - \frac{1}{2}.$$

Do đó:

$$\text{VT} = \frac{1}{2}\sum\left(\frac{\sin A + \sin B}{\sin C}\right)^2 + 2\sum \frac{\sin^2\frac{A}{2}\sin^2\frac{B}{2} }{\sin^2\frac{C}{2} } - \frac{3}{2} \ge 6 + 2 \cdot \frac{3}{4} - \frac{3}{2} = 6\text{ (đpcm)}.$$

**Bài toán 5.** $\dfrac{A_1A_2}{AA_1} + \dfrac{B_1B_2}{BB_1} + \dfrac{C_1C_2}{CC_1} \ge 1$.

*Chứng minh.* $\dfrac{A_1A_2}{AA_1} = \dfrac{\sin^2 A}{4\sin B\sin C\cos^2\frac{A}{2} }$. Áp dụng Cauchy và $\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} \le \dfrac{3\sqrt{3} }{8}$:

$$\text{VT} \ge \frac{3}{4}\sqrt[3]{\frac{1}{\cos^2\frac{A}{2}\cos^2\frac{B}{2}\cos^2\frac{C}{2} } } \ge 1\text{ (đpcm)}.$$

**Bài toán 6.** $\dfrac{AA_1}{A_1A_2} + \dfrac{BB_1}{B_1B_2} + \dfrac{CC_1}{C_1C_2} \ge 9$.

*Chứng minh.* $\dfrac{AA_1}{A_1A_2} = \dfrac{\sin B\sin C}{\sin^2\frac{A}{2} } = \left(\dfrac{\sin B + \sin C}{\sin A}\right)^2 - 1$. Cộng theo vế và áp dụng BĐT Cauchy:

$$\text{VT} = \sum\left(\frac{\sin A + \sin B}{\sin C}\right)^2 - 3 \ge 3\sqrt[3]{\left[\frac{(\sin A + \sin B)(\sin B + \sin C)(\sin C + \sin A)}{\sin A\sin B\sin C}\right]^2} - 3 \ge 3 \cdot 4 - 3 = 9\text{ (đpcm)}.$$

### 3. Các bài toán bất đẳng thức liên quan đến tỷ lệ giữa các đoạn với cạnh đối diện của tam giác

**Bài toán 1.** $\dfrac{IA_2}{a} + \dfrac{IB_2}{b} + \dfrac{IC_2}{c} \ge \sqrt{3}$.

*Chứng minh.* $\dfrac{IA_2}{a} = \dfrac{2R\sin\frac{A}{2} }{2R\sin A} = \dfrac{1}{2\cos\frac{A}{2} }$. Theo Cauchy, $\text{VT} = \dfrac{1}{2}\sum\dfrac{1}{\cos\frac{A}{2} } \ge \dfrac{3}{2\sqrt[3]{\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} } } \ge \sqrt{3}$ (đpcm).

**Bài toán 2.** $\dfrac{a}{IA_2} + \dfrac{b}{IB_2} + \dfrac{c}{IC_2} \le 3\sqrt{3}$.

*Chứng minh.* $\text{VT} = 2\left(\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2}\right) \le 3\sqrt{3}$ (đpcm).

**Bài toán 3.** $\dfrac{A_1A_2}{a} + \dfrac{B_1B_2}{b} + \dfrac{C_1C_2}{c} \ge \dfrac{\sqrt{3} }{2}$.

*Chứng minh.* $\dfrac{A_1A_2}{a} = \dfrac{4R\sin\frac{A}{2}\cos\frac{A}{2} }{8R\cos^2\frac{A}{2}\cos\frac{B-C}{2} } \ge \dfrac{1}{2}\tan\dfrac{A}{2}$. Cộng theo vế: $\text{VT} \ge \dfrac{1}{2}\left(\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2}\right) \ge \dfrac{\sqrt{3} }{2}$ (đpcm).

**Bài toán 4.** $\dfrac{a}{A_1A_2} + \dfrac{b}{B_1B_2} + \dfrac{c}{C_1C_2} \ge 6\sqrt{3}$.

*Chứng minh.* $\dfrac{a}{A_1A_2} = \dfrac{\sin B + \sin C}{\sin\frac{A}{2} }$. Biểu diễn qua $a, b, c$ ta có:

$$\frac{\sin A + \sin B}{\sin\frac{C}{2} } = \frac{(a + b)\sqrt{(a + b + c)(a + b - c)} }{c\sqrt{ab} } \ge \frac{2\sqrt{(a + b + c)(a + b - c)} }{c}.$$

Mặt khác $\dfrac{\sqrt{(a + b + c)(b + c - a)} }{a} \ge \dfrac{3\sqrt{3}(b + c - a)}{a + b + c} \Leftrightarrow 27a^2(b + c - a) \le (a + b + c)^3$ (đúng theo Cauchy cho $2a, 2a, 2(b+c-a)$). Cộng ba bất đẳng thức tương tự rồi nhân $2$ ta thu được $\text{VT} \ge 6\sqrt{3}$ (đpcm).

**Bài toán 5.** $\dfrac{a}{IA} + \dfrac{b}{IB} + \dfrac{c}{IC} \ge 3\sqrt{3}$.

*Chứng minh.* $\dfrac{a}{IA} = \dfrac{\sin A}{2\sin\frac{B}{2}\sin\frac{C}{2} }$. Theo BĐT Cauchy:

$$\frac{a}{IA} + \frac{b}{IB} + \frac{c}{IC} \ge 3\sqrt[3]{\frac{\sin A\sin B\sin C}{8\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} } } = 3\sqrt[3]{\cot\frac{A}{2}\cot\frac{B}{2}\cot\frac{C}{2} } \ge 3\sqrt{3}\text{ (đpcm)}.$$

## III. Bài tập

*Chứng minh các bất đẳng thức sau:*

1. $IA^2 + IB^2 + IC^2 \le 3R^2$ *(với $A, B, C \ge \pi - 4\arcsin\sqrt{\dfrac{3}{8} }$)*.
2. $IA_2^2 + IB_2^2 + IC_2^2 \ge 3R^2$.
3. $\dfrac{1}{IA^2} + \dfrac{1}{IB^2} + \dfrac{1}{IC^2} \ge \dfrac{3}{R^2}$.
4. $\dfrac{1}{IA_2^2} + \dfrac{1}{IB_2^2} + \dfrac{1}{IC_2^2} \ge \dfrac{3}{R^2}$.
5. $IA_1^2 + IB_1^2 + IC_1^2 \le \dfrac{3R^2}{4}$.
6. $\dfrac{1}{IA_1^2} + \dfrac{1}{IB_1^2} + \dfrac{1}{IC_1^2} \ge \dfrac{12}{R^2}$.
7. $A_1A_2^2 + B_1B_2^2 + C_1C_2^2 \ge \dfrac{3R^2}{4}$.
8. $\dfrac{1}{A_1A_2^2} + \dfrac{1}{B_1B_2^2} + \dfrac{1}{C_1C_2^2} \ge \dfrac{12}{R^2}$.
9. $\dfrac{IA_1}{IA_2} + \dfrac{IB_1}{IB_2} + \dfrac{IC_1}{IC_2} \le \dfrac{3}{2}$.
10. $\dfrac{IA_2}{IA_1} + \dfrac{IB_2}{IB_1} + \dfrac{IC_2}{IC_1} \ge 6$.
11. $\dfrac{IA_1}{A_1A_2} + \dfrac{IB_1}{B_1B_2} + \dfrac{IC_1}{C_1C_2} \ge 3$.
12. $\dfrac{A_1A_2}{IA_1} + \dfrac{B_1B_2}{IB_1} + \dfrac{C_1C_2}{IC_1} \ge 3$.
13. $\dfrac{IA}{a} + \dfrac{IB}{b} + \dfrac{IC}{c} \ge \sqrt{3}$.
14. $\dfrac{a}{IA} + \dfrac{b}{IB} + \dfrac{c}{IC} \ge 3\sqrt{3}$.
15. $\dfrac{IA_1}{a} + \dfrac{IB_1}{b} + \dfrac{IC_1}{c} \le \dfrac{\sqrt{3} }{2}$.
16. $\dfrac{a}{IA_1} + \dfrac{b}{IB_1} + \dfrac{c}{IC_1} \ge 6\sqrt{3}$.
