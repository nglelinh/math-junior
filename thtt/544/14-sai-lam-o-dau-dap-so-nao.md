---
layout: thtt_article
title: "Sai lầm ở đâu? – Đáp số nào?"
slug: "14-sai-lam-o-dau-dap-so-nao"
section: "Sai lầm ở đâu? – Đáp số nào?"
author: "KIHIVI – Nguyễn Văn Xá"
issue: 544
month: 10
year: 2022
magazine_pages: "46–47"
pages: "46–47"
lang: vi
permalink: /thtt/544/14-sai-lam-o-dau-dap-so-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Lời giải có đúng không? *(Đề đăng trên TH&TT số 540, tháng 6 năm 2022)*

**Phân tích sai lầm.** Lời giải trên là không đúng bởi vì khi đặt $t = t(x) = \dfrac{x - 1}{x^2 + 3},\ x \in [1; 3]$ thì ta có đạo hàm $t' = \dfrac{-x^2 + 2x + 3}{(x^2 + 3)^2} = \dfrac{(x + 1)(3 - x)}{(x^2 + 3)^2} \ge 0$ trên tập xác định của nó. Hay $t(x)$ là hàm đơn điệu tăng trên đó. Trong khi đó thì hàm số $f(t) = 4t^2 - 14t,\ t \in \left[0; \dfrac{1}{6}\right]$ là hàm đơn điệu giảm như đã chứng minh trên. Hàm số $f(t)$ nghịch biến trên đoạn $\left[0; \dfrac{1}{6}\right]$. Do đó bằng cách đặt $h(x) = f(t(x))$ thì $h(x)$ là hàm đơn điệu giảm trên $[1; 3]$, vì vậy $-h(x)$ là hàm đơn điệu tăng.

Với hàm số $g(x) = \dfrac{x + 1}{\sqrt{x^2 + 3} } + 1,\ \forall x \in [1; 3]$ là hàm số đồng biến trên $[1; 3]$. Vì vậy $\dfrac{1}{g(x)}$ là hàm số giảm. Cuối cùng ta có hai hàm không âm $-h(x)$ và $\dfrac{1}{g(x)}$ đơn điệu ngược chiều nên kết quả $-\dfrac{10}{9} \le \dfrac{h(x)}{g(x)} \le 0$ không giúp ta suy ra được $\min_{[1; 3]} \dfrac{h(x)}{g(x)} = -\dfrac{10}{9}$ vì dấu bằng không xảy ra khi $\dfrac{h(x)}{g(x)} = -\dfrac{10}{9}$.

**Lời giải đúng như sau.** ĐK: $x \in \mathbb{R}$. Bình phương hai vế của BPT thứ nhất được BPT tương đương:
$$(x - 6)^2 \ge (x^2 - 5x + 9)^2 \Leftrightarrow (x^2 - 5x + 9 + x - 6)(x^2 - 5x + 9 - x + 6) \le 0$$
$$\Leftrightarrow (x^2 - 4x + 3)(x^2 - 6x + 15) \le 0 \quad (*).$$
Vì $x^2 - 6x + 15 = (x - 3)^2 + 6 \ge 6 > 0,\ \forall x \in \mathbb{R}$ nên BPT $(*)$ tương đương với $x^2 - 4x + 3 \le 0 \Leftrightarrow 1 \le x \le 3$.

BPT thứ hai của hệ tương đương với
$$m \ge \frac{(x + 1 - \sqrt{x^2 + 3})(-7x^2 + 2x - 23)}{\sqrt{(x^2 + 3)^3} }.$$
Xét hàm số $f(x) = \dfrac{(x + 1 - \sqrt{x^2 + 3})(-7x^2 + 2x - 23)}{\sqrt{(x^2 + 3)^3} }$ trên đoạn $[1; 3]$. Ta biến đổi như sau:
$$f(x) = \frac{(x + 1 - \sqrt{x^2 + 3})\left[(x + 1)^2 - 8(x^2 + 3)\right]}{\sqrt{x^2 + 3}\sqrt{(x^2 + 3)^2} } = \left(\frac{x + 1}{\sqrt{x^2 + 3} } - 1\right)\left[\left(\frac{x + 1}{\sqrt{x^2 + 3} }\right)^2 - 8\right], \quad \forall x \in [1; 3].$$
Đặt $t(x) = \dfrac{x + 1}{\sqrt{x^2 + 3} } \Rightarrow t'(x) = \dfrac{-x + 3}{\sqrt{(x^2 + 3)^3} } \ge 0,\ \forall x \in [1; 3]$. Do đó $1 \le x \le 3 \Rightarrow 1 \le t \le \dfrac{2\sqrt{3} }{3}$.

Ta xét hàm số $g(t) = (t - 1)(t^2 - 8) = t^3 - t^2 - 8t + 8$ trên đoạn $\left[1; \dfrac{2\sqrt{3} }{3}\right]$. Ta có:
$$g'(t) = 3t^2 - 2t - 8; \qquad g'(t) = 0 \Leftrightarrow \begin{cases} t = -\dfrac{4}{3} \\ t = 2 \end{cases} \text{ (hoặc } t = -\frac{4}{3},\ t = 2\text{)}.$$

Trên đoạn $\left[1; \dfrac{2\sqrt{3} }{3}\right]$ (vì $\dfrac{2\sqrt{3} }{3} < 2$), ta có $g'(t) < 0$ nên $g(t)$ nghịch biến từ $g(1) = 0$ xuống $g\left(\dfrac{2\sqrt{3} }{3}\right) = \dfrac{60 - 40\sqrt{3} }{9}$.

Suy ra $\min_{[1; 3]} f(x) = \min_{\left[1;\ \frac{2\sqrt{3} }{3}\right]} g(t) = \dfrac{60 - 40\sqrt{3} }{9}$. Vậy các giá trị $m$ cần tìm là $m \ge \dfrac{60 - 40\sqrt{3} }{9}$.

*Nhận xét.* Các bạn sau phát hiện đúng sai lầm và đưa ra lời giải đúng: Đặng Quỳnh Bảo Uyên, Nguyễn Thị Nhật Thảo (11 Toán 2, THPT chuyên Quốc học Huế, Thừa Thiên Huế).

*KIHIVI*

---

### Đáp số nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-dap-so-nao.webp' | relative_url }}" alt="Chuyên mục Đáp số nào?">
</figure>

**Bài toán.** *Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số*
$$y = (3m^3 + 2m^2)\cos x - (2m^3 - m^2)x + |m - 2022|$$
*đồng biến trên $\mathbb{R}$?*

- **A.** $2$ &emsp; **B.** $3$ &emsp; **C.** $4$ &emsp; **D.** Vô số.

**Lời giải của bạn Thanh.** Ta có $y' = -(3m^3 + 2m^2)\sin x - (2m^3 - m^2),\ \forall x \in \mathbb{R}$.
Hàm số đã cho đồng biến trên $\mathbb{R} \Leftrightarrow y' > 0,\ \forall x \in \mathbb{R} \Leftrightarrow -(3m^3 + 2m^2)\sin x - (2m^3 - m^2) > 0,\ \forall x \in \mathbb{R}$.

Đặt $t = \sin x,\ t \in [-1; 1]$. Bài toán trở thành tìm $m$ để $-(3m^3 + 2m^2)t - (2m^3 - m^2) > 0,\ \forall t \in [-1; 1]$.

Xét hàm $y = -(3m^3 + 2m^2)t - (2m^3 - m^2)$ với $t \in [-1; 1]$, có đồ thị trên mặt phẳng tọa độ $Oty$ là đoạn thẳng $AB$, ở đó $A(1;\ -5m^3 - m^2),\ B(-1;\ m^3 + 3m^2)$. Bất phương trình nghiệm đúng với mọi $t \in [-1; 1] \Leftrightarrow$ toàn bộ đoạn thẳng $AB$ nằm phía bên trên trục hoành, tức là
$$\begin{cases} -5m^3 - m^2 > 0 \\ m^3 + 3m^2 > 0 \end{cases} \Leftrightarrow -3 < m < -\frac{1}{5}.$$
Có hai giá trị nguyên của $m$ thỏa mãn bài toán là $m = -1,\ m = -2$. Chọn đáp án **A**.

**Lời giải của bạn Minh.** Ta có $y' = -(3m^3 + 2m^2)\sin x - (2m^3 - m^2),\ \forall x \in \mathbb{R}$.
Hàm số đã cho đồng biến trên $\mathbb{R} \Leftrightarrow y' \ge 0,\ \forall x \in \mathbb{R} \Leftrightarrow -(3m^3 + 2m^2)\sin x - (2m^3 - m^2) \ge 0$ $(1),\ \forall x \in \mathbb{R}$.

Ta có $3m^3 + 2m^2 = 0 \Leftrightarrow m = 0$ hoặc $m = -\dfrac{2}{3}$.
- Nếu $m = 0$ thì $(1)$ trở thành $0 \cdot \sin x \ge 0$ và nghiệm đúng với mọi $x \in \mathbb{R}$. Do đó $m = 0$ là một giá trị thỏa mãn yêu cầu của bài toán.
- Giá trị $m = -\dfrac{2}{3} \notin \mathbb{Z}$ nên loại.
- Nếu $3m^3 + 2m^2 > 0$ thì $(1) \Leftrightarrow \dfrac{m^2 - 2m^3}{3m^3 + 2m^2} \ge \sin x$ $(2)$. Vì hàm $y = \sin x$ có miền giá trị là đoạn $[-1; 1]$ nên $(2)$ nghiệm đúng với mọi $x \in \mathbb{R}$ khi và chỉ khi $\dfrac{m^2 - 2m^3}{3m^3 + 2m^2} \ge 1$. Kết hợp với điều kiện $3m^3 + 2m^2 > 0$ ta được
  $$\begin{cases} m^2 - 2m^3 \ge 3m^3 + 2m^2 \\ 3m^3 + 2m^2 > 0 \end{cases} \Leftrightarrow -\frac{2}{3} < m \le -\frac{1}{5}.$$
  Do đó trong trường hợp này không có giá trị nguyên nào của $m$ thỏa mãn yêu cầu của bài toán.
- Nếu $3m^3 + 2m^2 < 0$ thì $(1) \Leftrightarrow \dfrac{m^2 - 2m^3}{3m^3 + 2m^2} \le \sin x$ $(3)$. Vì hàm $y = \sin x$ có miền giá trị là đoạn $[-1; 1]$ nên $(3)$ nghiệm đúng với mọi $x \in \mathbb{R}$ khi và chỉ khi $\dfrac{m^2 - 2m^3}{3m^3 + 2m^2} \le -1$. Kết hợp với điều kiện $3m^3 + 2m^2 < 0$ ta được
  $$\begin{cases} m^2 - 2m^3 \ge -3m^3 - 2m^2 \\ 3m^3 + 2m^2 < 0 \end{cases} \Leftrightarrow \begin{cases} m \ge -3 \\ m < -\dfrac{2}{3} \end{cases} \Leftrightarrow -3 \le m < -\frac{2}{3}.$$
  Trường hợp này có ba giá trị nguyên của $m$ thỏa mãn yêu cầu của bài toán là $m = -1,\ m = -2,\ m = -3$.

Vậy có tất cả bốn giá trị nguyên của $m$ thỏa mãn yêu cầu của bài toán. Chọn đáp án **C**.

*Cùng một bài toán, nhưng hai bạn Thanh và Minh tìm ra hai đáp số khác nhau. Theo các bạn, đáp số của ai đúng?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
