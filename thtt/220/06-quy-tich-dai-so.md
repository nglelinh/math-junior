---
layout: thtt_article
title: "Quỹ tích đại số"
slug: "06-quy-tich-dai-so"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Nguyễn Phú Chiến (Hà Nội)"
issue: 220
month: "10"
year: 1995
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/220/06-quy-tich-dai-so/
---

Trong các kỳ thi vào đại học, chúng ta thường gặp những bài toán có dạng: *Tìm quỹ tích điểm $M(x, y)$ thỏa mãn tính chất $T$.* Người ta gọi đó là bài toán quỹ tích đại số. Để hiểu rõ hơn về lớp bài toán này, chúng tôi đưa ra một số phương pháp giải bài toán quỹ tích đại số.

## A. Lý thuyết

1. Quỹ tích các điểm trên mặt phẳng tọa độ gọi là quỹ tích đại số.
2. Bài toán quỹ tích bao gồm $3$ yếu tố:
   - Điểm chạy $M(x, y)$.
   - Điều kiện quỹ tích $T$ mà điểm chạy $M$ phải thỏa mãn.
   - Quỹ tích $Q$.

Trong đó $Q$ có thể là $1$ đường, $1$ miền nào đó trên mặt phẳng tọa độ hoặc chỉ gồm một số điểm rời rạc.

Nếu $Q$ là $1$ đường thì giữa các tọa độ $(x, y)$ của các điểm thuộc $Q$ phải có $1$ mối liên hệ, ví dụ $F(x, y) = 0 \;(1)$. Phương trình $(1)$ chính là phương trình của đường $Q$ và gọi là phương trình quỹ tích.

Nếu $Q$ là $1$ miền trên $\mathbb{R}^2$ thì giữa các tọa độ $(x, y)$ của các điểm thuộc $Q$ thường có liên hệ dưới dạng bất đẳng thức. Để chỉ ra miền $Q$, ta phải viết được phương trình các đường biên của $Q$.

## B. Phương pháp giải bài toán quỹ tích đại số

**Bài toán:** Tìm quỹ tích các điểm $M(x, y)$ thỏa mãn điều kiện $T$.

### Trường hợp 1: Điểm chạy $M(x, y)$ phụ thuộc tham số $m$

- **Bước 1:** Biểu diễn các tọa độ của điểm chạy qua tham số $m$ dựa vào điều kiện $T$, ta có hệ:

$$\begin{cases} x = x(m) & (\alpha) \\ y = y(m) & (\beta) \end{cases} \tag{I}$$

- **Bước 2:** Khử $m$ từ hệ $(I)$ được hệ thức liên hệ giữa $x, y$: $F(x, y) = 0 \;(1)$. Phương trình $(1)$ chính là phương trình quỹ tích.
- **Bước 3:** Giới hạn quỹ tích.
  - Nếu tham số $m$ biến thiên tùy ý thì quỹ tích là toàn bộ đường cong cho bởi phương trình $(1)$ (kí hiệu $d_1$).
  - Nếu tham số $m$ chỉ biến thiên trong miền $(*)$ thì từ $(\alpha) \Rightarrow x$ chỉ biến thiên trong miền $(*_1) = [\min_{(*)} x(m), \max_{(*)} x(m)]$ và quỹ tích chỉ là phần của đường $(d_1)$ vẽ trong $(*_1)$.

### Trường hợp 2: Điểm $M(x, y)$ không phụ thuộc tham số $m$

- **Bước 1:** Chuyển từ điều kiện quỹ tích $T$ đối với điểm chạy $M(x, y)$ về điều kiện đối với các tọa độ $(x, y)$ của nó.
- **Bước 2:** Giải điều kiện ấy được biểu diễn quỹ tích cần tìm.

*Chú ý:* Quỹ tích trong trường hợp này thường là miền.

## C. Các thí dụ minh họa

### Thí dụ 1

Cho họ đường cong

$$y = x - 2 + \frac{m}{x} \tag{1}$$

Tìm quỹ tích cực đại, cực tiểu của đồ thị.

**Lời giải:** Miền xác định $\forall x \ne 0$.

Ta có: $y' = 1 - \dfrac{m}{x^2} = \dfrac{x^2 - m}{x^2}$.

Để tồn tại cực đại, cực tiểu, phương trình $y' = 0$ có $2$ nghiệm phân biệt $\Leftrightarrow x^2 - m = 0$ có $2$ nghiệm phân biệt $\ne 0 \Leftrightarrow m > 0 \;(*)$.

Khi đó: $y' = 0 \Leftrightarrow x = \sqrt{m}$ hoặc $x = -\sqrt{m}$.

**Bảng biến thiên:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-10-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên của hàm số y = x - 2 + m/x">
  <figcaption>Bảng biến thiên của hàm số $y = x - 2 + \dfrac{m}{x}$ với $m > 0$</figcaption>
</figure>

- **Quỹ tích điểm cực đại:** Từ bảng $\Rightarrow$ điểm cực đại có hoành độ $x = -\sqrt{m} \;(\alpha) \Leftrightarrow \begin{cases} x < 0 \\ m = x^2 \end{cases} \;(*_1)$.
  Do điểm cực đại nằm trên đồ thị hàm số $(1)$ nên ta có phương trình quỹ tích là $y = x - 2 + \dfrac{x^2}{x} = 2x - 2$. Do $x$ phải thỏa mãn $(*_1)$ nên quỹ tích điểm cực đại là phần đường thẳng $y = 2x - 2$ có hoành độ $< 0$.

- **Quỹ tích điểm cực tiểu:** Từ bảng $\Rightarrow$ điểm cực tiểu có hoành độ $x = \sqrt{m} \;(\alpha) \Leftrightarrow \begin{cases} x > 0 \\ m = x^2 \end{cases} \;(*_2)$.
  Do điểm cực tiểu nằm trên đồ thị hàm số $(1)$ nên ta có phương trình quỹ tích: $y = x - 2 + \dfrac{x^2}{x} = 2x - 2$. Do $x$ phải thỏa mãn $(*_2)$ nên quỹ tích điểm cực tiểu là phần đường thẳng $y = 2x - 2$ có hoành độ $> 0$.

### Thí dụ 2

Cho Parabol $y = x^2$. Tìm $m$ để đường thẳng $y = mx - m$ cắt parabol tại $2$ điểm $A, B$ và tìm quỹ tích trung điểm $I$ của đoạn thẳng $AB$.

**Lời giải:** Đường thẳng $y = mx - m$ cắt $y = x^2$ tại $2$ điểm $A, B$

$$\Leftrightarrow \text{Phương trình } x^2 = mx - m \text{ có } 2 \text{ nghiệm} \Leftrightarrow x^2 - mx + m = 0 \text{ có } 2 \text{ nghiệm}$$

$$\Leftrightarrow \Delta = m^2 - 4m \ge 0 \Leftrightarrow m \le 0 \text{ hoặc } 4 \le m \quad (*)$$

Gọi $I(x, y)$ là điểm thuộc quỹ tích cần tìm; với điều kiện $(*)$ ta có $x = \dfrac{1}{2}(x_1 + x_2)$, trong đó $x_1, x_2$ là nghiệm của phương trình $x^2 - mx + m = 0$.

$$\Rightarrow x = \frac{1}{2}(x_1 + x_2) = \frac{m}{2} \quad (\text{theo định lý Vi-ét}) \Rightarrow m = 2x$$

Do $I(x, y)$ nằm trên đồ thị hàm số $y = mx - m$ nên ta được phương trình quỹ tích điểm $I(x, y)$ là:

$$y = 2x(x - 1) = 2x^2 - 2x$$

$m$ thỏa mãn $(*) \Rightarrow \dfrac{m}{2} \le 0$ hoặc $2 \le \dfrac{m}{2} \Rightarrow x \le 0$ hoặc $2 \le x \;(*_1)$.

Vậy quỹ tích cần tìm là phần Parabol $y = 2x^2 - 2x$ vẽ trong $(*_1)$.

### Thí dụ 3

Tìm quỹ tích giao điểm của họ đường cong

$$y = \frac{x^2 + (2m - 1)x + m^2 + m + 1}{x^2 + m^2 - m + 1}$$

với $Ox, Oy$.

**Lời giải:**

- Gọi $A(0, y)$ là giao điểm của đồ thị đã cho với $Oy$. Khi đó phương trình

$$y = \frac{0^2 + (2m - 1)\cdot 0 + m^2 + m + 1}{0^2 + m^2 - m + 1} \quad (\text{ẩn } m)$$

có nghiệm $\Leftrightarrow$ phương trình $(m^2 - m + 1)y = m^2 + m + 1$ có nghiệm (vì $m^2 - m + 1 = \left(m - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0 \; \forall m$)

$$\Leftrightarrow \text{Phương trình } (y - 1)m^2 - (y + 1)m + y - 1 = 0 \text{ có nghiệm}$$

$$\Leftrightarrow \begin{cases} y - 1 = 0 \\ y + 1 \ne 0 \end{cases} \text{ hoặc } \begin{cases} y - 1 \ne 0 \\ \Delta = (y + 1)^2 - 4(y - 1)^2 \ge 0 \end{cases}$$

$$\Leftrightarrow y = 1 \text{ hoặc } \begin{cases} y \ne 1 \\ (y - 3)(3y - 1) \le 0 \end{cases} \Leftrightarrow y = 1 \text{ hoặc } \begin{cases} y \ne 1 \\ \dfrac{1}{3} \le y \le 3 \end{cases} \Leftrightarrow \frac{1}{3} \le y \le 3 \quad (*)$$

Vậy quỹ tích giao điểm của họ đường cong với $Oy$ là đoạn trên trục $Oy$ có tung độ thỏa mãn $(*)$.

- Gọi $B(x, 0)$ là giao điểm của đồ thị với $Ox$. Khi đó phương trình

$$\frac{x^2 + (2m - 1)x + m^2 + m + 1}{x^2 + m^2 - m + 1} = 0$$

có nghiệm $\Leftrightarrow$ phương trình $x^2 + (2m - 1)x + m^2 + m + 1 = 0$ có nghiệm (vì $x^2 + m^2 - m + 1 = x^2 + \left(m - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0 \; \forall x, m$)

$$\Leftrightarrow \text{Phương trình } m^2 + (2x + 1)m + x^2 - x + 1 = 0 \text{ có nghiệm}$$

$$\Leftrightarrow \Delta = (2x + 1)^2 - 4(x^2 - x + 1) \ge 0 \Leftrightarrow 8x - 3 \ge 0 \Leftrightarrow x \ge \frac{3}{8} \quad (*_1)$$

Vậy quỹ tích giao điểm của họ đường cong với $Ox$ là tia trên trục $Ox$ có hoành độ thỏa mãn $(*_1)$.

### Thí dụ 4

Tìm quỹ tích những điểm trên mặt phẳng tọa độ có khoảng cách đến $y = -\dfrac{1}{4}$ và đến điểm $\left(0, \dfrac{1}{4}\right)$ bằng nhau.

**Lời giải:** Gọi $A(x, y)$ là điểm thuộc quỹ tích. Khi đó:

$$\left|y + \frac{1}{4}\right| = \sqrt{x^2 + \left(y - \frac{1}{4}\right)^2} \Leftrightarrow \left(y + \frac{1}{4}\right)^2 = x^2 + \left(y - \frac{1}{4}\right)^2 \quad (\text{do cả } 2 \text{ vế} \ge 0) \Leftrightarrow y = x^2$$

Vậy quỹ tích cần tìm là parabol $y = x^2$.

### Thí dụ 5

Cho hàm số $y = x^2$.

a) Tìm quỹ tích những điểm mà từ đó có thể kẻ được $2$ tiếp tuyến tới đồ thị.

b) Tìm quỹ tích những điểm mà từ đó có thể kẻ được $2$ tiếp tuyến vuông góc với nhau tới đồ thị.

**Lời giải:**

a) Gọi $M(x_0, y_0)$ là điểm thuộc quỹ tích. Tiếp tuyến là đường thẳng qua $M(x_0, y_0)$ nên có phương trình $y = K(x - x_0) + y_0 \;(d)$.

$(d)$ là tiếp tuyến tới đồ thị đã cho $\Leftrightarrow$ phương trình $x^2 = K(x - x_0) + y_0$ có nghiệm kép $\Leftrightarrow$ phương trình $x^2 - Kx + Kx_0 - y_0 = 0 \;(1)$ có nghiệm kép

$$\Leftrightarrow \Delta = K^2 - 4(Kx_0 - y_0) = 0 \Leftrightarrow K^2 - 4Kx_0 + 4y_0 = 0 \tag{2}$$

Ta cần tìm $(x_0, y_0)$ để $(1)$ có nghiệm kép với $2$ giá trị của $K$ $\Leftrightarrow$ phương trình $(2)$ có $2$ nghiệm phân biệt $\Leftrightarrow \Delta' = (2x_0)^2 - 4y_0 > 0 \Leftrightarrow y_0 < x_0^2$.

Vậy quỹ tích những điểm mà từ đó kẻ được $2$ tiếp tuyến tới đồ thị là những điểm nằm dưới parabol $y = x^2$.

b) Gọi $A(x_0, y_0)$ là những điểm mà từ đó có thể kẻ được $2$ tiếp tuyến vuông góc với nhau tới đồ thị. Khi đó phương trình $(1)$ có nghiệm kép với $K_1, K_2$ thỏa mãn $K_1 \cdot K_2 = -1$ $\Leftrightarrow$ phương trình $(2)$ có $2$ nghiệm $K_1, K_2$ thỏa mãn:

$$K_1 K_2 = -1 \Leftrightarrow \frac{4y_0}{1} = -1 \Leftrightarrow y_0 = -\frac{1}{4}$$

Vậy quỹ tích cần tìm là đường thẳng $y = -\dfrac{1}{4}$.

## D. Bài tập tự giải

1. Tìm quỹ tích tâm đối xứng của họ đường cong $y = \dfrac{mx + 2}{x + m - 1}$.
2. Cho hàm số $y = \dfrac{x^2 + 1}{x}$.
   a) Tìm quỹ tích những điểm có thể kẻ được $2$ tiếp tuyến tới đồ thị.
   b) Tìm quỹ tích những điểm có thể kẻ được $2$ tiếp tuyến vuông góc với nhau tới đồ thị.
3. Cho họ đường cong $(H_m): y = \dfrac{2mx + m^2 + 2m}{2(x + m)}$. Tìm quỹ tích những điểm trên mặt phẳng tọa độ mà có đúng $1$ đường cong của họ $(H_m)$ đi qua.
4. $a, b$ thay đổi sao cho hệ $\begin{cases} y = x^2 + a \\ x = y^2 + b \end{cases}$ luôn có nghiệm duy nhất. Gọi nghiệm đó là $(x_0, y_0)$. Tìm quỹ tích của điểm $M(x_0, y_0)$ khi $a, b$ biến thiên.
5. Cho $y = x + \sqrt{2x^2 + 1}$. Tìm quỹ tích những điểm thuộc $Oy$ mà từ đó có thể kẻ được ít nhất $1$ tiếp tuyến tới đồ thị hàm số.
