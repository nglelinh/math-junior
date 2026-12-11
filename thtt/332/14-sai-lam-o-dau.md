---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Ai đúng ai sai?» & Sử dụng công thức vectơ nhanh gọn!"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Vân Khanh, Hồ Công Dũng"
issue: 332
month: "02"
year: 2005
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/332/14-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: AI ĐÚNG AI SAI?

**Vân Khanh**

Cả hai bạn **A** và **B** đều mắc sai lầm khi áp dụng tính chất của dãy tỉ số bằng nhau:

$$\frac{a}{b} = \frac{c}{d} = \frac{a+c}{b+d} = \frac{a-c}{b-d}$$

mà quên kiểm tra điều kiện các mẫu số mới phải khác $0$ (tức là $b + d \neq 0$ và $b - d \neq 0$), đồng thời khi rút gọn hai phân thức có cùng tử số cần xét cả trường hợp tử số bằng $0$.

Xét hệ tỉ lệ thức đã cho:

$$\frac{5x + 3}{9} = \frac{3y - 8}{5} = \frac{5x + 9y - 21}{8x} \qquad (1)$$

Điều kiện xác định: $x \neq 0$.

### Cách giải đúng theo hướng của bạn B

Áp dụng tính chất dãy tỉ số bằng nhau cho hai tỉ số đầu (với mẫu mới $9 + 3 \cdot 5 = 24 \neq 0$), ta có:

$$\frac{5x + 3}{9} = \frac{3y - 8}{5} = \frac{9y - 24}{15} = \frac{(5x + 3) + (9y - 24)}{9 + 15} = \frac{5x + 9y - 21}{24} \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra:

$$\frac{5x + 9y - 21}{24} = \frac{5x + 9y - 21}{8x} \qquad (3)$$

Ta xét hai trường hợp:

- **Trường hợp a)** $8x \neq 24$ (tức là $x \neq 3$). Khi đó $(3)$ chỉ xảy ra khi tử số bằng $0$:
  $$5x + 9y - 21 = 0.$$
  Thay vào $(1)$, mỗi tỉ số đều bằng $0$, suy ra:
  $$\begin{cases} 5x + 3 = 0 \\ 3y - 8 = 0 \end{cases} \iff \begin{cases} x = -\dfrac{3}{5} \\ y = \dfrac{8}{3}. \end{cases}$$
  Thử lại thấy thỏa mãn điều kiện $x \neq 0$ và thỏa mãn $(1)$.

- **Trường hợp b)** $8x = 24 \iff x = 3$ (và $5x + 9y - 21 \neq 0$). Thay $x = 3$ vào tỉ số đầu của $(1)$:
  $$\frac{5 \cdot 3 + 3}{9} = 2 \implies \frac{3y - 8}{5} = 2 \implies 3y - 8 = 10 \implies y = 6.$$
  Thử lại $(x, y) = (3, 6)$ thỏa mãn $(1)$.

Vậy hệ có đúng **hai nghiệm**: $(x, y) = \left(-\dfrac{3}{5}, \dfrac{8}{3}\right)$ và $(x, y) = (3, 6)$.

### Cách giải đúng theo hướng của bạn A

Muốn trừ tử và mẫu của tỉ số thứ ba cho tỉ số thứ nhất, ta phải chia trường hợp cho mẫu $8x - 9$:

- **Trường hợp a)** $8x = 9 \iff x = \dfrac{9}{8}$. Thay vào $(1)$ được $\dfrac{3y - 8}{5} = \dfrac{5 \cdot \frac{9}{8} + 3}{9} = \dfrac{23}{24}$, không thỏa mãn đẳng thức cuối (cụ thể nếu $5x + 9y - 21 = 5x + 3$ thì $9y = 24 \Rightarrow y = \dfrac{8}{3}$, khi đó $\dfrac{3y-8}{5} = 0 \neq \dfrac{23}{24}$). Vậy trường hợp này vô nghiệm.
- **Trường hợp b)** $8x \neq 9$. Khi đó áp dụng tính chất dãy tỉ số bằng nhau:
  $$\frac{3y - 8}{5} = \frac{(5x + 9y - 21) - (5x + 3)}{8x - 9} = \frac{9y - 24}{8x - 9} = \frac{3(3y - 8)}{8x - 9}.$$
  Đưa về phương trình tích:
  $$(3y - 8)\left(\frac{1}{5} - \frac{3}{8x - 9}\right) = 0.$$
  - Nếu $3y - 8 = 0 \implies y_1 = \dfrac{8}{3}$, thay vào $(1)$ được $5x_1 + 3 = 0 \implies x_1 = -\dfrac{3}{5}$.
  - Nếu $\dfrac{1}{5} - \dfrac{3}{8x - 9} = 0 \implies 8x - 9 = 15 \implies x_2 = 3$, thay vào $(1)$ được $y_2 = 6$.

*(Tương tự, nếu khử $y$ trước thì cần chia hai trường hợp $8x = 5$ và $8x \neq 5$.)*

## SỬ DỤNG CÔNG THỨC VECTƠ NHANH GỌN!

**Hồ Công Dũng** *(GV THPT DL Lê Lợi, Phan Thiết, Bình Thuận)*

**Bài toán.** Trong không gian với hệ tọa độ $Oxyz$, cho bốn điểm $A(2; 3; -1)$, $B(0; -2; 5)$, $C(1; 4; 2)$ và $D(m; 1 - 3m; 1 - 5m)$. Tìm $m$ để bốn điểm $A, B, C, D$ tạo thành một tứ giác.

**Lời giải của một học sinh:**

Ta tính tọa độ các vectơ:
$$\overrightarrow{AB} = (-2; -5; 6), \qquad \overrightarrow{AC} = (-1; 1; 3), \qquad \overrightarrow{AD} = (m - 2; -2 - 3m; 2 - 5m).$$

Tích có hướng của hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{AC}$ là:
$$\left[\overrightarrow{AB}, \overrightarrow{AC}\right] = (-21; 0; -7).$$

Để bốn điểm $A, B, C, D$ tạo thành một tứ giác thì chúng phải đồng phẳng, tức là:
$$\left[\overrightarrow{AB}, \overrightarrow{AC}\right] \cdot \overrightarrow{AD} = 0 \iff -21(m - 2) - 7(2 - 5m) = 0$$
$$\iff 3m - 6 + 2 - 5m = 0 \iff m = -2.$$

Vậy với $m = -2$, điểm $D(-2; 7; 11)$ thỏa mãn điều kiện bài toán.

*Đố các bạn: Lời giải trên nhanh gọn như vậy đã đúng chưa? Nếu sai thì sai ở đâu?*
