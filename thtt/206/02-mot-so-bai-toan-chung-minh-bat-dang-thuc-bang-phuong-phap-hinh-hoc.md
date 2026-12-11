---
layout: thtt_article
title: "Một số bài toán chứng minh bất đẳng thức bằng phương pháp hình học"
slug: "02-mot-so-bai-toan-chung-minh-bat-dang-thuc-bang-phuong-phap-hinh-hoc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn"
issue: 206
month: "8"
year: 1994
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/206/02-mot-so-bai-toan-chung-minh-bat-dang-thuc-bang-phuong-phap-hinh-hoc/
---

Trong các tài liệu sách báo viết về các phương pháp giải bài toán chứng minh bất đẳng thức ở P.T.TH.C.S hầu như ít đề cập đến phương pháp sử dụng kiến thức hình học để giải. Với vốn liếng hình học P.T.TH.C.S trong một số trường hợp ta có thể giải các bài toán chứng minh bất đẳng thức một cách ngắn gọn và có thể nói là "đẹp".

Xin được cùng bạn đọc tìm tòi về vấn đề này thông qua các bài toán sau:

### Bài toán 1

Chứng minh rằng

$$\left|\sqrt{x^2 - 6x + 34} - \sqrt{x^2 - 6x + 10}\right| \le 4.$$

**Giải:**

Đặt $S = \left|\sqrt{|x - 3|^2 + 5^2} - \sqrt{|x - 3|^2 + 1^2}\right|$.

- Với $x = 3$ ta có $S = 4$.
- Với $x \ne 3$: Dựng $\triangle ABC$, $\widehat{A} = 90^\circ$, $AC = 5$ (đơn vị độ dài), $AB = |x - 3|$ (đơn vị độ dài).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-01-bdt-bai1.svg' | relative_url }}" alt="Hình minh họa Bài toán 1 — Tam giác vuông ABC với điểm D trên AC">
  <figcaption>Hình 1 — Minh họa Bài toán 1</figcaption>
</figure>

Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = 1$ (đơn vị độ dài).

Dễ thấy:

$$BC = \sqrt{|x - 3|^2 + 5^2}, \qquad BD = \sqrt{|x - 3|^2 + 1^2}.$$

Mà $|BC - BD| < DC = AC - AD = 4$, nên $S < 4$ với mọi $x \ne 3$.

Tóm lại $S \le 4$.

### Bài toán 2

Chứng minh rằng với $x, y, z, t$ dương thì

$$\sqrt{(x^2 + z^2)(y^2 + z^2)} + \sqrt{(x^2 + t^2)(y^2 + t^2)} \ge (x + y)(z + t).$$

**Giải:**

Vì $x, y, z, t$ dương nên luôn luôn tồn tại tứ giác $ABCD$ có $AC \perp BD$ tại $O$ với $OA = x$, $OC = y$, $OB = z$, $OD = t$.

Dễ thấy:

$$AB = \sqrt{x^2 + z^2}, \quad BC = \sqrt{y^2 + z^2}, \quad CD = \sqrt{y^2 + t^2}, \quad AD = \sqrt{x^2 + t^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-02-bdt-bai2.svg' | relative_url }}" alt="Hình minh họa Bài toán 2 — Tứ giác ABCD có hai đường chéo vuông góc">
  <figcaption>Hình 2 — Minh họa Bài toán 2</figcaption>
</figure>

Ta có:

$$S_{ABC} = \frac{1}{2} h_1 \cdot AB \le \frac{1}{2} BC \cdot AB,$$

$$S_{ADC} = \frac{1}{2} h_2 \cdot AD \le \frac{1}{2} DC \cdot AD,$$

$$S_{ABCD} = S_{ABC} + S_{ADC}, \qquad S_{ABCD} = \frac{1}{2}(x + y)(z + t).$$

Vậy

$$\sqrt{(x^2 + z^2)(y^2 + z^2)} + \sqrt{(x^2 + t^2)(y^2 + t^2)} \ge (x + y)(z + t).$$

### Bài toán 3

Gọi $a, b, c$ là ba cạnh của một tam giác có ba đường cao tương ứng là $h_a, h_b, h_c$. Chứng minh rằng

$$\frac{(a + b + c)^2}{h_a^2 + h_b^2 + h_c^2} \ge 4.$$

**Giải:**

Qua $C$ kẻ $Cx \parallel AB$. Gọi $D$ là điểm đối xứng của $A$ qua $Cx$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-03-bdt-bai3.svg' | relative_url }}" alt="Hình minh họa Bài toán 3 — Điểm D đối xứng với A qua đường thẳng Cx song song AB">
  <figcaption>Hình 3 — Minh họa Bài toán 3</figcaption>
</figure>

Ta có:

$$AB^2 + AD^2 = BD^2 \le (BC + CD)^2.$$

Vậy $4h_c^2 + c^2 \le (a + b)^2$, hay

$$4h_c^2 \le (a + b)^2 - c^2.$$

Tương tự:

$$4h_b^2 \le (a + c)^2 - b^2, \qquad 4h_a^2 \le (b + c)^2 - a^2.$$

Suy ra

$$4(h_a^2 + h_b^2 + h_c^2) \le (a + b + c)^2 \iff \frac{(a + b + c)^2}{h_a^2 + h_b^2 + h_c^2} \ge 4.$$

### Bài toán 4

Cho $a, b, c, d, e, f$ là các số dương. Chứng minh rằng:

$$\sqrt{(a + b + c)^2 + (d + e + f)^2} \le \sqrt{a^2 + d^2} + \sqrt{b^2 + e^2} + \sqrt{c^2 + f^2}.$$

**Giải:**

Dựng $\widehat{xOy} = 90^\circ$. Trên $Ox$ lần lượt lấy các điểm $A, B, C$ sao cho $OA = a$, $AB = b$, $BC = c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-04-bdt-bai4.svg' | relative_url }}" alt="Hình minh họa Bài toán 4 — Đường gấp khúc OMNP và đoạn thẳng OP">
  <figcaption>Hình 4 — Minh họa Bài toán 4</figcaption>
</figure>

Trên $Oy$ lần lượt lấy các điểm $D, E, F$ sao cho $OD = d$, $DE = e$, $EF = f$. Qua $A, B, C$ kẻ các đường thẳng $d_1, d_2, d_3$ song song với $Oy$; qua $D, E, F$ kẻ các đường thẳng $a_1, a_2, a_3$ song song với $Ox$; $a_1$ cắt $d_1$ tại $M$, $a_2$ cắt $d_2$ tại $N$; $a_3$ cắt $d_3$ tại $P$. Dễ thấy:

$$OM = \sqrt{a^2 + d^2}, \qquad MN = \sqrt{b^2 + e^2}, \qquad NP = \sqrt{c^2 + f^2},$$

$$OP = \sqrt{(a + b + c)^2 + (d + e + f)^2}.$$

Mà $OP \le OM + MN + NP$.

Vậy

$$\sqrt{(a + b + c)^2 + (d + e + f)^2} \le \sqrt{a^2 + d^2} + \sqrt{b^2 + e^2} + \sqrt{c^2 + f^2}.$$

### Bài toán 5

Cho $x, y$ là hai số thỏa mãn các điều kiện sau:

$$\begin{cases} 2x + y - 2 \ge 0 \\ 2x - y - 2 \le 0 \\ 2y - x - 4 \le 0 \end{cases}$$

Chứng minh rằng $x^2 + y^2 \ge \dfrac{4}{5}$.

**Giải:**

Gọi $I(x, y)$ là điểm trên mặt phẳng $Oxy$ trong đó $x, y$ thỏa mãn đầu bài. Tập hợp các điểm $I(x; y)$ thuộc miền mặt phẳng giới hạn bởi $\triangle ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-05-bdt-bai5.svg' | relative_url }}" alt="Hình minh họa Bài toán 5 — Miền tam giác ABC trên hệ trục tọa độ Oxy">
  <figcaption>Hình 5 — Minh họa Bài toán 5</figcaption>
</figure>

Cần chứng minh $OI^2 \ge \dfrac{4}{5}$.

Mà $OH \perp AB$; $OI \ge OH$.

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} = \frac{1}{2^2} + \frac{1}{1^2} = \frac{5}{4}.$$

Vậy $OH^2 = \dfrac{4}{5}$, suy ra $x^2 + y^2 \ge \dfrac{4}{5}$.

### Các bài toán tự luyện

1. Cho $x, y$ là các số thỏa mãn điều kiện $2x + y \ge 2$, $2x - y \le 2$ và $x + 4 \ge 2y$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của $x^2 + y^2$.
2. Cho $a, b, c > 0$, $a \ge c$, $b \ge c$. Chứng minh rằng:
   $$\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}.$$
3. Cho $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ là các số dương. Chứng minh rằng:
   $$\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} + \dots + \sqrt{a_n^2 + b_n^2} \ge \sqrt{(a_1 + a_2 + \dots + a_n)^2 + (b_1 + b_2 + \dots + b_n)^2}.$$
4. Cho $a, b, c > 0$. Chứng minh rằng:
   $$\sqrt{a^2 + c^2} + \sqrt{b^2 + c^2} \ge (a + b)c.$$
5. Tìm giá trị nhỏ nhất của $\sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}$.
