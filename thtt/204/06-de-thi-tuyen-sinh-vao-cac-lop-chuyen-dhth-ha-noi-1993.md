---
layout: thtt_article
title: "Đề thi tuyển sinh vào các lớp chuyên trường ĐHTH Hà Nội 1993 — Môn Toán (chung)"
slug: "06-de-thi-tuyen-sinh-vao-cac-lop-chuyen-dhth-ha-noi-1993"
section: "Đề thi tuyển sinh"
author: "Nguyễn Vũ Lương, Nguyễn Văn Mậu"
issue: 204
month: "6"
year: 1994
magazine_pages: "14–16"
pages: "14–16"
lang: vi
permalink: /thtt/204/06-de-thi-tuyen-sinh-vao-cac-lop-chuyen-dhth-ha-noi-1993/
---

*Thời gian làm bài: 180 phút.*

## Đề bài

**Câu I.**
a) Giải phương trình:

$$x + \sqrt{x + \frac{1}{2} + \sqrt{x + \frac{1}{4}}} = 2.$$

b) Giải hệ phương trình:

$$\begin{cases} x^3 + 2xy^2 + 12y = 0 \\ 8y^2 + x^2 = 12. \end{cases}$$

**Câu II.** Tìm giá trị lớn nhất và bé nhất của biểu thức

$$A = x^2 y(4 - x - y)$$

khi $x$ và $y$ thay đổi thỏa mãn điều kiện: $x \ge 0$, $y \ge 0$, $x + y \le 6$.

**Câu III.** Cho hình thoi $ABCD$. Gọi $R, r$ lần lượt là bán kính các đường tròn ngoại tiếp các tam giác $ABD$, $ABC$ và $a$ là độ dài cạnh hình thoi. Chứng minh rằng:

$$\frac{1}{R^2} + \frac{1}{r^2} = \frac{4}{a^2}.$$

**Câu IV.** Cho tam giác đều $ABC$ nội tiếp trong đường tròn tâm $O$, bán kính $R$. Quay tam giác đó quanh tâm $O$ một góc $90^\circ$ (theo chiều nào cũng được) ta nhận được tam giác $A_1B_1C_1$. Tính diện tích phần chung của hai tam giác ấy theo $R$.

**Câu V.** Tìm tất cả các số nguyên dương $a, b, c$ đôi một khác nhau sao cho biểu thức

$$A = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{ab} + \frac{1}{ac} + \frac{1}{bc}$$

nhận giá trị nguyên dương.

---

## Bài giải

### Câu I

**a)** Điều kiện: $x \ge -\dfrac{1}{4}$. Đặt $\sqrt{x + \dfrac{1}{4}} = y$ ($y \ge 0$) $\Rightarrow x = y^2 - \dfrac{1}{4}$.

Thay vào phương trình đã cho, ta được:

$$y^2 - \frac{1}{4} + \sqrt{y^2 + \frac{1}{4} + y} = 2 \iff y^2 - \frac{1}{4} + \sqrt{\left(y + \frac{1}{2}\right)^2} = 2$$

$$\iff y^2 - \frac{1}{4} + \left(y + \frac{1}{2}\right) = 2 \quad \left(\text{do } y \ge 0 \Rightarrow y + \frac{1}{2} > 0\right)$$

$$\iff 4y^2 + 4y - 7 = 0 \iff \left[\begin{array}{l} y = \dfrac{2\sqrt{2} - 1}{2} \\[6pt] y = \dfrac{-2\sqrt{2} - 1}{2} < 0 \quad (\text{loại}). \end{array}\right.$$

Vậy $\sqrt{x + \dfrac{1}{4}} = \dfrac{2\sqrt{2} - 1}{2} \iff x = 2 - \sqrt{2}$.

**b)** Với $y = 0$ thì hệ có dạng $\begin{cases} x^3 = 0 \\ x^2 = 12 \end{cases}$: hệ vô nghiệm.

Xét $y \ne 0$. Thay $12 = 8y^2 + x^2$ vào phương trình thứ nhất ta được:

$$x^3 + 2xy^2 + (8y^2 + x^2)y = 0 \iff x^3 + x^2 y + 2xy^2 + 8y^3 = 0$$

$$\iff \left(\frac{x}{y}\right)^3 + \left(\frac{x}{y}\right)^2 + 2\left(\frac{x}{y}\right) + 8 = 0 \iff \left(\frac{x}{y} + 2\right)\left[\left(\frac{x}{y}\right)^2 - \left(\frac{x}{y}\right) + 4\right] = 0$$

$$\iff \frac{x}{y} = -2 \iff x = -2y.$$

Thế vào phương trình thứ hai, ta được:

$$8y^2 + 4y^2 = 12 \iff y = \pm 1.$$

- Với $y = 1 \Rightarrow x = -2$.
- Với $y = -1 \Rightarrow x = 2$.

Vậy hệ có hai nghiệm $(x, y) = (-2, 1)$ và $(x, y) = (2, -1)$.

---

### Câu II

**a) Giá trị lớn nhất:**

Khi $x + y \ge 4$ thì $A \le 0$. Xét $x + y < 4$ thì:

$$A = 4 \cdot \frac{x}{2} \cdot \frac{x}{2} \cdot y \cdot (4 - x - y) \le 4 \cdot \left(\frac{\dfrac{x}{2} + \dfrac{x}{2} + y + 4 - x - y}{4}\right)^4 = 4.$$

Dấu đẳng thức xảy ra khi

$$\frac{x}{2} = y = 4 - x - y \iff \begin{cases} x = 2 \\ y = 1. \end{cases}$$

Vậy $\max A = 4$ khi $x = 2, y = 1$ (thỏa mãn điều kiện bài ra).

**b) Giá trị nhỏ nhất:**

$$-\frac{A}{4} = \frac{x}{2} \cdot \frac{x}{2} \cdot y(x + y - 4).$$

Nếu $x + y \le 4$ thì $A \ge 0$. Nếu $x + y > 4$ thì:

$$-\frac{A}{4} \le \left(\frac{\dfrac{x}{2} + \dfrac{x}{2} + y + x + y - 4}{4}\right)^4 = \left(\frac{2(x + y) - 4}{4}\right)^4.$$

Mà $x + y \le 6$ nên $-\dfrac{A}{4} \le 16 \Rightarrow A \ge -64$.

Dấu đẳng thức xảy ra khi

$$\begin{cases} \dfrac{x}{2} = y = x + y - 4 \\ x + y = 6 \end{cases} \iff \begin{cases} x = 4 \\ y = 2. \end{cases}$$

Vậy $\min A = -64$ khi $x = 4, y = 2$ (thỏa mãn điều kiện bài ra).

---

### Câu III

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-dhth-cau3.svg' | relative_url }}" alt="Hình vẽ Câu III: Hình thoi ABCD với tâm đường tròn ngoại tiếp O1, O2">
  <figcaption>Hình vẽ Câu III</figcaption>
</figure>

Gọi $H$ là giao điểm của các đường chéo, $K$ là trung điểm của $AB$. Đường vuông góc với $AB$ tại $K$ cắt $AC$ tại $O_1$, $BD$ tại $O_2$. Khi đó $O_1A = R$, $O_2B = r$.

- $\triangle O_1AK \sim \triangle HAB \Rightarrow \dfrac{O_1A}{AB} = \dfrac{AK}{AH} \Rightarrow \dfrac{R}{a} = \dfrac{a}{2AH}$ $(1)$.
- $\triangle O_2BK \sim \triangle HAB \Rightarrow \dfrac{O_2B}{AB} = \dfrac{BK}{BH} \Rightarrow \dfrac{r}{a} = \dfrac{a}{2BH}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:

$$4AH^2 = \frac{a^4}{R^2}, \qquad 4BH^2 = \frac{a^4}{r^2},$$

và

$$4(AH^2 + BH^2) = a^4\left(\frac{1}{R^2} + \frac{1}{r^2}\right) \quad \text{hay} \quad \frac{1}{R^2} + \frac{1}{r^2} = \frac{4}{a^2}.$$

---

### Câu IV

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-dhth-cau4.svg' | relative_url }}" alt="Hình vẽ Câu IV: Hai tam giác đều ABC và A1B1C1 quay 90 độ">
  <figcaption>Hình vẽ Câu IV</figcaption>
</figure>

Khi quay một góc $90^\circ$ thì $OA \perp OA_1$. Mặt khác $OA \perp BC$ nên $OA_1 \parallel BC$. Tương tự cũng có $OB_1 \parallel AB$; $OC_1 \parallel AC$.

Vì $A_1, B_1$ nằm trên hai cung khác nhau nên $A_1B_1$ phải cắt $AC, BC$ tại các điểm trong $P, Q$ của các cạnh $AC$ và $BC$. Tương tự, ta cũng nhận được các giao điểm $M, N$ và $K, S$.

Vậy phần chung của hai tam giác là lục giác $MNPQSK$. Gọi diện tích của lục giác này là $S$ thì:

$$S = S_{ABC} - (S_{AMN} + S_{BKS} + S_{CPQ}), \qquad S_{ABC} = \frac{3R^2\sqrt{3}}{4}.$$

Tam giác $A_1EN$ cân tại $E$ (góc ở đáy bằng $30^\circ$) nên $\triangle AMN$ vuông tại $M$ và $AN = 2AM$. Tính $AN = AE - EN$:

$$AE = \frac{2}{3}AC = \frac{2}{\sqrt{3}}R, \qquad EN = EA_1 = R - OE = R - \frac{1}{3}BC = R - \frac{R}{\sqrt{3}}$$

$$\Rightarrow AN = \left(\frac{2}{\sqrt{3}} - 1 + \frac{1}{\sqrt{3}}\right)R = (\sqrt{3} - 1)R.$$

$$\Rightarrow S_{AMN} = \frac{1}{2}AM \cdot AN \cdot \frac{\sqrt{3}}{2} = \frac{1}{4}(\sqrt{3} - 1)^2 \cdot \frac{\sqrt{3}}{2}R^2 = \frac{2\sqrt{3} - 3}{4}R^2.$$

Do tính đối xứng $S_{AMN} = S_{BKS} = S_{CPQ}$, nên:

$$S = \frac{3R^2\sqrt{3}}{4} - 3\cdot\frac{2\sqrt{3} - 3}{4}R^2 = \frac{R^2}{4}(9 - 3\sqrt{3}).$$

---

### Câu V

Quy đồng mẫu số, ta có:

$$A\cdot abc = ab + bc + ca + a + b + c. \qquad (1)$$

Ta chứng minh $3$ số $a, b, c$ cùng có tính chẵn, lẻ.
- Nếu $abc$ lẻ thì $a, b, c$ là các số lẻ.
- Nếu $abc$ chẵn thì có ít nhất $1$ số chẵn, giả sử $a$ chẵn. Từ $(1)$ suy ra $bc + b + c$ chẵn. Mà $bc + b + c = (b + 1)(c + 1) - 1$ nên $(b + 1)(c + 1)$ lẻ. Do vậy $b + 1$ và $c + 1$ lẻ, hay $b, c$ chẵn.

Không mất tính tổng quát, trước hết có thể giả thiết $a < b < c$.

- Nếu $a \ge 3$ thì do $a, b, c$ cùng tính chẵn lẻ nên $b \ge 5$, $c \ge 7$ và

$$A \le \frac{1}{3} + \frac{1}{5} + \frac{1}{7} + \frac{1}{15} + \frac{1}{21} + \frac{1}{35} < 1.$$

Vậy $a = 2$ hoặc $a = 1$.

- **Với $a = 2$** thì $b \ge 4$, $c \ge 6$:

$$A = \frac{1}{2} + \frac{1}{b} + \frac{1}{c} + \frac{1}{2b} + \frac{1}{2c} + \frac{1}{bc} \le \frac{1}{2} + \frac{1}{4} + \frac{1}{6} + \frac{1}{8} + \frac{1}{12} + \frac{1}{24} = \frac{28}{24} < 2.$$

Suy ra $A = 1$ và

$$\frac{1}{b} + \frac{1}{c} + \frac{1}{2b} + \frac{1}{2c} + \frac{1}{bc} = \frac{1}{2} \iff \frac{2c + 2b + c + b + 2}{2bc} = \frac{1}{2} \iff 3c + 3b + 2 = bc$$

$$\iff (b - 3)(c - 3) = 11 \Rightarrow \begin{cases} b - 3 = 1 \\ c - 3 = 11 \end{cases} \iff \begin{cases} b = 4 \\ c = 14. \end{cases}$$

Vậy $(a, b, c) = (2, 4, 14)$ và các hoán vị của nó là nghiệm.

- **Với $a = 1$** thì $b \ge 3$, $c \ge 5$:

$$A = 1 + \frac{1}{b} + \frac{1}{c} + \frac{1}{b} + \frac{1}{c} + \frac{1}{bc} \le 1 + \frac{2}{3} + \frac{2}{5} + \frac{1}{15} = \frac{32}{15} < 3.$$

Vậy $A = 1$ hoặc $A = 2$.
  - $A = 1$ không xảy ra vì $A > 1$.
  - $A = 2$ thì:

$$2 = 1 + \frac{2}{b} + \frac{2}{c} + \frac{1}{bc} \iff 2\left(\frac{1}{b} + \frac{1}{c}\right) + \frac{1}{bc} = 1 \iff 2(b + c) + 1 = bc. \qquad (2)$$

Vì $a = 1$ nên $b = 2n + 1$, $c = 2m + 1$ ($0 < n < m$). Khi đó $(2)$ trở thành:

$$2(2n + 1 + 2m + 1) + 1 = (2n + 1)(2m + 1) \iff 4(n + m + 1) + 1 = 4nm + 2n + 2m + 1$$

$$\iff (n + m) + 2 = 2nm \qquad (3)$$

Do $n < m$ nên $2nm < 2m + 2 \iff nm < m + 1 \Rightarrow n = 1$. Thế vào $(3)$ ta được $1 + m + 2 = 2m \iff m = 3$. Vậy $b = 3$, $c = 7$.

Suy ra $(a, b, c) = (1, 3, 7)$ và các hoán vị của nó là nghiệm.
