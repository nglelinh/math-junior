---
layout: thtt_article
title: "Phương pháp diện tích"
slug: "06-phuong-phap-dien-tich"
section: "Dành cho các bạn chuẩn bị thi vào Trường PTTH Chuyên"
author: "Ngô Thế Phiệt (Đà Nẵng)"
issue: 211
month: 1
year: 1995
magazine_pages: "12–13"
lang: vi
permalink: /thtt/211/06-phuong-phap-dien-tich/
---

Các bạn đều rất quen thuộc công thức tính diện tích của một tam giác:

$$S = \frac{1}{2} a\cdot h_a = \frac{1}{2} b\cdot h_b = \frac{1}{2} c\cdot h_c$$

$$S = \frac{1}{2} ab\sin C = \frac{1}{2} ac\sin B = \frac{1}{2} bc\sin A.$$

Đặc biệt nếu tam giác là tam giác đều cạnh $a$ thì:

$$S = \frac{a^2\sqrt{3}}{4}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-06-h1.svg' | relative_url }}" alt="Tam giác ABC với các cạnh a, b, c và đường cao AH = ha">
  <figcaption>Tam giác $ABC$ với đường cao $AH = h_a$</figcaption>
</figure>

Từ các công thức rất đơn giản đó chúng ta có thể giải một số bài toán khó.

## I. Tính tỉ số hình học

### Bài toán 1
*Cho $\triangle ABC$. Trên các cạnh $BC, CA$ và $AB$ của tam giác ta lần lượt lấy các điểm $A_1, B_1, C_1$ sao cho các đường thẳng $AA_1, BB_1, CC_1$ đồng quy tại $P$.*
*a) Chứng minh rằng:*

$$\frac{S_{ABP}}{S_{BCP}} = \frac{AB_1}{B_1 C}.$$

*b) Chứng minh định lí Céva:*

$$\frac{AC_1}{C_1 B} \times \frac{BA_1}{A_1 C} \times \frac{CB_1}{B_1 A} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-06-h2.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 (Định lí Céva): Tam giác ABC với các đường đồng quy tại P">
  <figcaption>Hình vẽ Bài toán 1 (Định lí Céva)</figcaption>
</figure>

**Bài giải:**

1) Hạ $AA_2 \perp BB_1$ và $CC_2 \perp BB_1$. Ta có:

$$S_{ABP} = \frac{BP\cdot AA_2}{2}, \qquad S_{BCP} = \frac{BP\cdot CC_2}{2}.$$

Vậy: $\dfrac{S_{ABP}}{S_{BCP}} = \dfrac{AA_2}{CC_2}$.

Mặt khác ta có $\triangle AB_1 A_2$ đồng dạng với $\triangle CB_1 C_2$ nên:

$$\frac{AA_2}{CC_2} = \frac{AB_1}{B_1 C}.$$

Từ đây suy ra:

$$\frac{S_{ABP}}{S_{BCP}} = \frac{AB_1}{B_1 C}. \tag{1}$$

2) Chứng minh tương tự:

$$\frac{S_{ACP}}{S_{ABP}} = \frac{CA_1}{A_1 B} \tag{2}$$

và:

$$\frac{S_{BCP}}{S_{ACP}} = \frac{BC_1}{C_1 A}. \tag{3}$$

Nhân các vế của $(1)$, $(2)$ và $(3)$ ta suy ra:

$$\frac{AC_1}{C_1 B} \times \frac{BA_1}{A_1 C} \times \frac{CB_1}{B_1 A} = 1.$$

## II. Chứng minh hai đại lượng hình học bằng nhau

### Bài toán 2
*Cho $\triangle ABC$ có cạnh $BC = a$, $AC = b$ và $AB = c$, các đường cao tương ứng là $h_a, h_b$ và $h_c$. Gọi $S$ là diện tích và bán kính đường tròn nội tiếp là $r$. Chứng minh:*
*a) $S = \dfrac{1}{2}(a + b + c)r$.*
*b) $\dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} = \dfrac{1}{r}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-06-h3.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: Tam giác ABC với đường tròn nội tiếp tâm I, bán kính r">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Bài giải:**

1) Ta có:

$$S = S_{AIB} + S_{BIC} + S_{CIA} = \frac{cr}{2} + \frac{ar}{2} + \frac{br}{2} = \frac{(a + b + c)r}{2}. \tag{4}$$

2) Từ $(4)$ suy ra:

$$\frac{2S}{r} = a + b + c. \tag{5}$$

Mặt khác ta có:

$$S = \frac{1}{2} a h_a = \frac{1}{2} b h_b = \frac{1}{2} c h_c.$$

Suy ra: $a = \dfrac{2S}{h_a}$, $b = \dfrac{2S}{h_b}$, $c = \dfrac{2S}{h_c}$. Vậy:

$$a + b + c = \frac{2S}{h_a} + \frac{2S}{h_b} + \frac{2S}{h_c} \Rightarrow a + b + c = 2S\left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right). \tag{6}$$

So sánh $(5)$ và $(6)$ ta có:

$$2S\left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right) = \frac{2S}{r}. \tag{7}$$

Rút gọn $2S$ ở hai vế của $(7)$ ta có hệ thức phải chứng minh.

## III. Chứng minh bất đẳng thức hình học

### Bài toán 3
*Cho $\triangle ABC$ và một điểm $O$ bên trong tam giác. Gọi các khoảng cách từ $O$ đến ba cạnh tam giác là $d_a, d_b, d_c$ và khoảng cách từ $O$ đến các đỉnh $A, B, C$ là $R_a, R_b, R_c$. Chứng minh:*
*a) $a\cdot R_a \ge c\cdot d_c + b\cdot d_b$.*
*b) $R_a + R_b + R_c \ge 2(d_a + d_b + d_c)$.* *(Bất đẳng thức Erdős — Đề 48 câu II – Bộ đề thi Tuyển sinh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-06-h4.svg' | relative_url }}" alt="Hình vẽ Bài toán 3a: Điểm O trong tam giác ABC với các khoảng cách Ra, Rb, Rc và da, db, dc">
  <figcaption>Hình vẽ Bài toán 3a</figcaption>
</figure>

**Bài giải:**

1) Hạ $BK$ và $CL$ vuông góc xuống $AO$. Đặt $a_1 = BK$ và $a_2 = CL$ ta có $a_1 + a_2 \le a$ (vì cạnh góc vuông phải nhỏ hơn cạnh huyền).

$$\Rightarrow \frac{a_1 R_a}{2} + \frac{a_2 R_a}{2} \le \frac{a R_a}{2} \Rightarrow S_{AOB} + S_{AOC} \le \frac{a R_a}{2}$$

$$\Rightarrow \frac{c d_c}{2} + \frac{b d_b}{2} \le \frac{a R_a}{2} \Rightarrow a R_a \ge b d_b + c d_c. \tag{8}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-06-h5.svg' | relative_url }}" alt="Hình vẽ Bài toán 3b: Điểm O' đối xứng với O qua phân giác góc BAC">
  <figcaption>Hình vẽ Bài toán 3b</figcaption>
</figure>

2) Bây giờ ta lấy điểm $O'$ đối xứng với $O$ qua phân giác góc $BAC$. Ta có $O'A = OA = R_a$. Khoảng cách từ $O'$ đến cạnh $AC$ bằng khoảng cách từ $O$ đến $AB$, và khoảng cách từ $O'$ đến $AB$ bằng khoảng cách từ $O$ đến $AC$. Vậy áp dụng công thức $(8)$ cho $O'$ ta có:

$$a\cdot R_a \ge b\cdot d_c + c\cdot d_b.$$

Nghĩa là:

$$R_a \ge \frac{b}{a} d_c + \frac{c}{a} d_b. \tag{9}$$

Tương tự:

$$R_b \ge \frac{a}{b} d_c + \frac{c}{b} d_a, \tag{10}$$

$$R_c \ge \frac{a}{c} d_b + \frac{b}{c} d_a. \tag{11}$$

Cộng các vế của $(9)$, $(10)$ và $(11)$ ta được:

$$R_a + R_b + R_c \ge \left(\frac{a}{b} + \frac{b}{a}\right) d_c + \left(\frac{a}{c} + \frac{c}{a}\right) d_b + \left(\frac{b}{c} + \frac{c}{b}\right) d_a.$$

Cuối cùng do $(\sqrt{a/b} - \sqrt{b/a})^2 \ge 0$, sau khi khai triển ta được $\dfrac{a}{b} + \dfrac{b}{a} - 2 \ge 0 \Rightarrow \dfrac{a}{b} + \dfrac{b}{a} \ge 2$. Tương tự $\dfrac{a}{c} + \dfrac{c}{a} \ge 2$, $\dfrac{b}{c} + \dfrac{c}{b} \ge 2$.

Từ đó:

$$R_a + R_b + R_c \ge 2(d_a + d_b + d_c).$$

Dấu đẳng thức xảy ra khi $\sqrt{a/b} = \sqrt{b/a} \Leftrightarrow a = b$ và $\sqrt{b/c} = \sqrt{c/b} \Leftrightarrow b = c$ (và $O$ là tâm tam giác). Suy ra dấu đẳng thức xảy ra khi $\triangle ABC$ đều (và $O$ là tâm).

Đến đây các bạn đã làm quen với phương pháp diện tích. Các bạn hãy bắt tay vào việc giải các bài toán sau đây. Chúc các bạn thành công trong kì thi sắp tới.

## Bài tập tự giải

**Bài 1:** Cho $\triangle ABC$ và điểm $O$ nằm trong tam giác. Từ $O$ dựng các đường thẳng $DE, FK, MN$ tương ứng song song với $AB, AC, BC$ sao cho $F, M$ nằm trên $AB$; $E, K$ nằm trên $BC$; $N, D$ nằm trên $AC$. Chứng minh rằng:

$$\frac{AF}{AB} + \frac{BM}{BC} + \frac{CN}{CA} = 1.$$

**Bài 2:** Cho $\triangle ABC$ đều. Lấy điểm $P$ tùy ý trong $\triangle ABC$. Từ $P$ hạ các đường vuông góc $PD, PE, PF$ lần lượt tới các cạnh $BC, CA, AB$. Tính tỉ số:

$$\frac{PD + PE + PF}{BD + CE + AF}.$$

**Bài 3:** Gọi $r_a, r_b, r_c$ là bán kính các đường tròn bàng tiếp của $\triangle ABC$ tương ứng trong các góc $A, B, C$ và $r$ là bán kính đường tròn nội tiếp của tam giác đó.
a) Chứng minh: $S = pr = (p - a)r_a$.
b) Chứng minh: $\dfrac{1}{r_a} + \dfrac{1}{r_b} + \dfrac{1}{r_c} = \dfrac{1}{r}$.

**Bài 4:** Cho $\triangle ABC$ có ba góc nhọn. Gọi $H$ là trực tâm của $\triangle ABC$. Chân các đường cao kẻ từ $A, B, C$ lần lượt là $A_1, B_1, C_1$. Chứng minh rằng:

$$\frac{AH}{A_1 H} + \frac{BH}{B_1 H} + \frac{CH}{C_1 H} \ge 6.$$

Với tam giác nào thì xảy ra dấu đẳng thức? *(Đề 144 câu V – Bộ đề thi tuyển sinh)*

> *Bạn đọc có thể tìm mua TC Toán học và Tuổi trẻ tại các Công ti phát hành sách hoặc đặt mua dài hạn tại Bưu điện các địa phương trong cả nước.*
