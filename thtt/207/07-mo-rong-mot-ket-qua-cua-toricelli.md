---
layout: thtt_article
title: "Mở rộng một kết quả của Toricelli"
slug: "07-mo-rong-mot-ket-qua-cua-toricelli"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Minh Hà"
issue: 207
month: "9"
year: 1994
magazine_pages: "15–16, Bìa 3"
pages: "15–16, Bìa 3"
lang: vi
permalink: /thtt/207/07-mo-rong-mot-ket-qua-cua-toricelli/
---

Trong tam giác có một bài toán kinh điển:

**Bài toán 1:** *Cho tam giác $ABC$. Hãy tìm trên mặt phẳng tam giác điểm $M$ sao cho tổng $(MA + MB + MC)$ nhỏ nhất.*

Bài toán 1 đã được nhà toán học Toricelli giải và kết quả cụ thể như sau:

- Nếu $\max\{\widehat{A}; \widehat{B}; \widehat{C}\} < 120^\circ$ thì tổng $(MA + MB + MC)$ nhỏ nhất khi $\widehat{BMC} = \widehat{CMA} = \widehat{AMB} = 120^\circ$.
- Nếu $\widehat{A} \ge 120^\circ$ thì tổng $(MA + MB + MC)$ nhỏ nhất khi $M$ trùng $A$.
- Nếu $\widehat{B} \ge 120^\circ$ thì tổng $(MA + MB + MC)$ nhỏ nhất khi $M$ trùng $B$.
- Nếu $\widehat{C} \ge 120^\circ$ thì tổng $(MA + MB + MC)$ nhỏ nhất khi $M$ trùng $C$.

Bài toán 1 có sự mở rộng tất yếu:

**Bài toán 2:** *Cho tam giác $ABC$ và ba số dương $x, y, z$. Hãy tìm trên mặt phẳng tam giác điểm $M$ sao cho tổng $(xMA + yMB + zMC)$ nhỏ nhất.*

Bài toán 2 đã được đề cập trong một vài tài liệu. Tuy nhiên, chưa có tài liệu nào cho một lời giải tường minh. Bài báo này xin giới thiệu một lời giải như vậy. Trước hết xin phát biểu không chứng minh bổ đề sau.

---

### Bổ đề

*Cho tam giác $ABC$, $M$ là một điểm trong không gian. Khi đó:*

1. *Nếu $M$ không thuộc đường tròn ngoại tiếp tam giác $ABC$ thì ba số $BC \cdot MA$, $CA \cdot MB$, $AB \cdot MC$ là độ dài ba cạnh của một tam giác nào đó.*
2. *Nếu $M$ thuộc đường tròn ngoại tiếp tam giác $ABC$ thì trong ba số $BC \cdot MA$, $CA \cdot MB$, $AB \cdot MC$ có một số bằng tổng hai số còn lại. Cụ thể là:*
   - a) *Nếu $M$ thuộc cung $\wideparen{BC}$ (không chứa $A$) thì $BC \cdot MA = CA \cdot MB + AB \cdot MC$.*
   - b) *Nếu $M$ thuộc cung $\wideparen{CA}$ (không chứa $B$) thì $CA \cdot MB = AB \cdot MC + BC \cdot MA$.*
   - c) *Nếu $M$ thuộc cung $\wideparen{AB}$ (không chứa $C$) thì $AB \cdot MC = BC \cdot MA + CA \cdot MB$.*

Bổ đề trên là sự phát biểu chi tiết bất đẳng thức nổi tiếng Ptôlêmê.

---

### Giải Bài toán 2

#### A – Trường hợp $y + z \le x$, hoặc $z + x \le y$, hoặc $x + y \le z$

Chẳng hạn $y + z \le x$. Ta có:

$$xMA + yMB + zMC \ge (y + z)MA + yMB + zMC = y(MA + MB) + z(MA + MC) \ge yAB + zAC.$$

Đẳng thức xảy ra $\iff M$ trùng $A$.

Vậy $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$ và giá trị nhỏ nhất đó bằng $yAB + zAC$.

#### B – Trường hợp $y + z > x$, $z + x > y$, $x + y > z$

Khi đó tồn tại $\triangle A'B'C'$ thỏa mãn điều kiện $B'C' = x$, $C'A' = y$, $A'B' = z$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-09-toricelli-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác A'B'C' có độ dài ba cạnh x, y, z">
  <figcaption>H.1</figcaption>
</figure>

##### I. Nếu $\max\{\widehat{A} + \widehat{A}';\; \widehat{B} + \widehat{B}';\; \widehat{C} + \widehat{C}'\} < 180^\circ$

Về phía ngoài $\triangle ABC$ ta dựng $\triangle A_1BC$ đồng dạng với $\triangle A'B'C'$ (h.2). Gọi $I$ là giao (khác $A_1$) của đường thẳng $AA_1$ với đường tròn ngoại tiếp $\triangle A_1BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-10-toricelli-h2.svg' | relative_url }}" alt="Hình 2 — Dựng tam giác A1BC về phía ngoài tam giác ABC và giao điểm I">
  <figcaption>H.2</figcaption>
</figure>

Vì $\widehat{A} + \widehat{A}' < 180^\circ \Rightarrow \widehat{A} < 180^\circ - \widehat{A}' \Rightarrow \widehat{BAC} < 180^\circ - \widehat{BA_1C} \Rightarrow A$ không thuộc hình tròn ngoại tiếp $\triangle A_1BC \Rightarrow I$ thuộc đoạn thẳng $AA_1$ $(1)$.

Vì $\begin{cases} \widehat{B} + \widehat{B}' < 180^\circ \\ \widehat{C} + \widehat{C}' < 180^\circ \end{cases} \Rightarrow \begin{cases} \widehat{ABA_1} < 180^\circ \\ \widehat{ACA_1} < 180^\circ \end{cases} \Rightarrow I$ thuộc cung $\wideparen{BC}$ (không chứa $A_1$) của đường tròn ngoại tiếp $\triangle A_1BC$ $(2)$.

Từ $(1)$ và $(2)$ ta thấy $I$ đồng thời thuộc đoạn $AA_1$ và cung $\wideparen{BC}$ (không chứa $A_1$) của đường tròn ngoại tiếp $\triangle A_1BC$. Hơn thế, bạn đọc có thể thấy $I$ thuộc $\triangle ABC$ và:

$$\begin{cases}
\widehat{BIC} = 180^\circ - \widehat{A}' \\
\widehat{CIA} = 180^\circ - \widehat{B}' \\
\widehat{AIB} = 180^\circ - \widehat{C}'.
\end{cases}$$

Lấy điểm $M$ bất kì ta có:

$$\begin{aligned}
xMA + yMB + zMC &= B'C' \cdot MA + C'A' \cdot MB + A'B' \cdot MC \\
&= B'C' \cdot MA + \frac{B'C'}{BC} \cdot CA_1 \cdot MB + \frac{B'C'}{BC} \cdot A_1B \cdot MC \\
&= B'C'\left(MA + \frac{CA_1 \cdot MB + A_1B \cdot MC}{BC}\right).
\end{aligned}$$

Áp dụng bổ đề cho $\triangle A_1BC$ và điểm $M$ ta có:

$$xMA + yMB + zMC \ge B'C'\left(MA + \frac{MA_1 \cdot BC}{BC}\right) = B'C'(MA + MA_1) \ge B'C' \cdot AA_1 = x \cdot AA_1.$$

Đẳng thức xảy ra $\iff M$ đồng thời thuộc đoạn $AA_1$ và cung $\wideparen{BC}$ (không chứa $A_1$) của đường tròn ngoại tiếp $\triangle A_1BC \iff M$ trùng $I$, tức là:

$$\begin{cases}
\widehat{BMC} = 180^\circ - \widehat{A}' \\
\widehat{CMA} = 180^\circ - \widehat{B}' \\
\widehat{AMB} = 180^\circ - \widehat{C}'.
\end{cases} \qquad (*)$$

Vậy $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ thỏa mãn $(*)$ và giá trị nhỏ nhất đó bằng $x \cdot AA_1$.

##### II. Nếu $\max\{\widehat{A} + \widehat{A}';\; \widehat{B} + \widehat{B}';\; \widehat{C} + \widehat{C}'\} = 180^\circ$

Chẳng hạn $\widehat{A} + \widehat{A}' = 180^\circ$. Tương tự như trường hợp I với chú ý rằng $A$ chính là giao của đoạn $AA_1$ với cung $\wideparen{BC}$ (không chứa $A_1$) của đường tròn ngoại tiếp $\triangle A_1BC$, ta thấy $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$ và giá trị nhỏ nhất đó bằng $xAA_1 = yAB + zAC$.

##### III. Nếu $\max\{\widehat{A} + \widehat{A}';\; \widehat{B} + \widehat{B}';\; \widehat{C} + \widehat{C}'\} > 180^\circ$

Chẳng hạn $\widehat{A} + \widehat{A}' > 180^\circ$. Qua $A$ kẻ các đường thẳng $yy'$, $zz'$ sao cho $B$ thuộc tia $Ay$, $C$ thuộc tia $Az$. Lấy điểm $M$ bất kì.

**1) Nếu $M$ nằm trong góc $\widehat{yAz}$ (h.3):**

Vì $\widehat{A} + \widehat{A}' > 180^\circ$ nên ta dựng được các tia $Ay_1, Az_1$ thỏa mãn điều kiện:

$$\begin{cases}
\widehat{y_1Az_1} + \widehat{A}' = 180^\circ \\
\text{Các tia } Ay_1, Az_1 \text{ nằm trong góc } \widehat{yAz} \\
M \text{ nằm trong góc } \widehat{y_1Az_1}.
\end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-11-toricelli-h3.svg' | relative_url }}" alt="Hình 3 — Trường hợp M nằm trong góc yAz">
  <figcaption>H.3</figcaption>
</figure>

Trên $Ay_1, Az_1$ lần lượt lấy các điểm $B_1, C_1$ sao cho $AB_1 = AB$, $AC_1 = AC$. Áp dụng trường hợp II cho $\triangle AB_1C_1$ ta có:

$$xMA + yMB_1 + zMC_1 \ge yAB_1 + zAC_1 \implies xMA + yMB_1 + zMC_1 \ge yAB + zAC.$$

Vì $\triangle ABB_1$ cân tại $A$ nên $MB \ge MB_1$. Tương tự $MC \ge MC_1$. Suy ra:

$$xMA + yMB + zMC \ge yAB + zAC. \qquad (3)$$

**2) Nếu $M$ nằm trong góc $\widehat{zAy'}$ (h.4):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-12-toricelli-h4.svg' | relative_url }}" alt="Hình 4 — Trường hợp M nằm trong góc zAy'">
  <figcaption>H.4</figcaption>
</figure>

Vì $\widehat{A} + \widehat{A}' > 180^\circ$ nên ta dựng được tia $Ay_1$ nằm trong góc $\widehat{yAz}$ thỏa mãn điều kiện $\widehat{y_1Az} + \widehat{A}' = 180^\circ$ (h.4). Trên $Ay_1$ lấy điểm $B_1$ sao cho $AB_1 = AB$. Áp dụng trường hợp II cho $\triangle AB_1C$ ta có:

$$xMA + yMB_1 + zMC \ge yAB_1 + zAC \implies xMA + yMB_1 + zMC \ge yAB + zAC.$$

Vì $\triangle ABB_1$ cân tại $A$ nên $MB \ge MB_1$. Suy ra:

$$xMA + yMB + zMC \ge yAB + zAC. \qquad (4)$$

**3) Nếu $M$ nằm trong góc $\widehat{y'Az'}$ (h.5):**

Trên $Ay', Az'$ lấy các điểm $B', C'$ sao cho $AB' = AB$, $AC' = AC$. Áp dụng trường hợp 1 cho $\triangle AB'C'$ ta có:

$$xMA + yMB' + zMC' \ge yAB' + zAC' \implies xMA + yMB' + zMC' \ge yAB + zAC.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-13-toricelli-h5.svg' | relative_url }}" alt="Hình 5 — Trường hợp M nằm trong góc y'Az'">
  <figcaption>H.5</figcaption>
</figure>

Vì $\triangle ABB'$ cân tại $A$ nên $MB \ge MB'$; tương tự $MC \ge MC'$. Suy ra:

$$xMA + yMB + zMC \ge yAB + zAC. \qquad (5)$$

**4) Nếu $M$ nằm trong góc $\widehat{z'Ay}$:** Tương tự như trường hợp 2 ta có:

$$xMA + yMB + zMC \ge yAB + zAC. \qquad (6)$$

Từ $(3), (4), (5), (6)$ ta có $xMA + yMB + zMC \ge yAB + zAC$ với mọi $M$. Đẳng thức xảy ra $\iff M$ trùng $A$. Vậy $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$ và giá trị nhỏ nhất đó bằng $yAB + zAC$.

---

### Kết luận

**A – Nếu $x, y, z$ không phải là độ dài ba cạnh của một tam giác nào đó:**

1. $y + z \le x$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$.
2. $z + x \le y$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $B$.
3. $x + y \le z$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $C$.

**B – Nếu $x, y, z$ là độ dài ba cạnh của một tam giác nào đó.** Ta kí hiệu tam giác đó là $A'B'C'$ ($B'C' = x$, $C'A' = y$, $A'B' = z$).

1. $\max\{\widehat{A} + \widehat{A}';\; \widehat{B} + \widehat{B}';\; \widehat{C} + \widehat{C}'\} < 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi:

$$\begin{cases}
\widehat{BMC} = 180^\circ - \widehat{A}' \\
\widehat{CMA} = 180^\circ - \widehat{B}' \\
\widehat{AMB} = 180^\circ - \widehat{C}'.
\end{cases}$$

2. $\widehat{A} + \widehat{A}' \ge 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$.
3. $\widehat{B} + \widehat{B}' \ge 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $B$.
4. $\widehat{C} + \widehat{C}' \ge 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $C$.

---

### Bài tập áp dụng

- **Bài tập 1:** Cho $\triangle ABC$. Hãy tìm trên mặt phẳng tam giác điểm $M$ sao cho $\left(MA + \dfrac{\sqrt{3}}{2}MB + \dfrac{1}{2}MC\right)$ nhỏ nhất.
- **Bài tập 2:** Cho $\triangle ABC$. Hãy tìm trên mặt phẳng tam giác điểm $M$ sao cho $(BC \cdot MA + CA \cdot MB + AB \cdot MC)$ nhỏ nhất.
- **Bài tập 3:** Cho $\triangle ABC$. $m_a, m_b, m_c$ theo thứ tự là độ dài các trung tuyến xuất phát từ $A, B, C$. Hãy tìm trên mặt phẳng tam giác điểm $M$ sao cho $(m_a MA + m_b MB + m_c MC)$ nhỏ nhất.
