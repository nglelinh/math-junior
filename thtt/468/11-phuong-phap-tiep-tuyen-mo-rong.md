---
layout: thtt_article
title: "Phương pháp tiếp tuyến mở rộng"
slug: 11-phuong-phap-tiep-tuyen-mo-rong
section: "Diễn đàn phương pháp giải toán"
author: "Đặng Xuân Sơn và Lớp chuyên Tin khóa 2014 – 2017 (THPT chuyên Trần Phú, Hải Phòng)"
issue: 468
month: "06"
year: 2016
magazine_pages: "31–33"
pages: [33, 34, 35]
lang: vi
permalink: /thtt/468/11-phuong-phap-tiep-tuyen-mo-rong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

Chúng ta biết đến phương pháp tiếp tuyến từ khá lâu, nó được dùng để ước lượng một biểu thức phức tạp một biến về một biểu thức bậc nhất. Trong các bài toán BĐT nhiều biến đối xứng mà biểu thức cần đánh giá có dạng $S = f(a) + f(b) + f(c)$ (chúng tôi gọi là biểu thức này là *phân ly biến*) thì phương pháp này được xem như là cách đánh giá *đại diện*. Tuy nhiên nếu dừng lại ở việc đánh giá độc lập từng biến thì lãng phí một ý tưởng tốt và hơn nữa có nhiều các biểu thức mà không thể phân ly biến được. Bài viết này khai thác theo hướng ấy để làm giàu thêm một lớp các bài toán BĐT.

**Định lý.** *Cho hàm $f$ có đạo hàm cấp $2$ trên khoảng $D$ thỏa mãn $f''(x) \ge 0,\; \forall x \in D$ (hoặc $f''(x) \le 0,\; \forall x \in D$). Khi ấy:*

- *Nếu $f''(x) \ge 0,\; \forall x \in D$ thì*

$$f(x) \ge f'(x_0)(x - x_0) + f(x_0), \quad \forall x, x_0 \in D. \quad (*)$$

- *Nếu $f''(x) \le 0,\; \forall x \in D$ thì*

$$f(x) \le f'(x_0)(x - x_0) + f(x_0), \quad \forall x, x_0 \in D. \quad (**)$$

*Nhận xét.* Điều kiện $f''(x) \ge 0$ (hay $f''(x) \le 0$) $\forall x \in D$ chỉ là điều kiện đủ để có $(*)$ (hay $(**)$). Do vậy, trong thực tế giải toán nhiều khi ta không quan tâm đến dấu của $f''(x)$ mà chỉ xem $(*)$ hoặc $(**)$ như là một dự đoán, một định hướng giải, còn trong lời giải BĐT sẽ được chứng minh chặt chẽ bằng các biến đổi tương đương. Điều này được thể hiện thông qua các thí dụ trong bài viết này.

---

## A. Biểu thức phân ly biến

### Thí dụ 1
*Cho $a, b, c > -1$ và $a + b + c = 1$. Tìm giá trị nhỏ nhất của*

$$S = a^3 + b^3 + c^3 + 5(a^2 + b^2 + c^2).$$

**Phân tích.** Với điều kiện $a + b + c = 1$ ta chọn điểm rơi tại $a = b = c = \dfrac{1}{3} = x_0$ và đặt $f(a) = a^3 + 5a^2$. Khi đó

$$f'(a) = 3a^2 + 10a, \quad f'\!\left(\frac{1}{3}\right) = \frac{11}{3}, \quad f\!\left(\frac{1}{3}\right) = \frac{16}{27}.$$

**Lời giải.** Ta chứng minh

$$a^3 + 5a^2 \ge \frac{11}{3}\left(a - \frac{1}{3}\right) + \frac{16}{27}$$

$$\Leftrightarrow a^3 + 5a^2 - \frac{11}{3}a + \frac{17}{27} \ge 0 \Leftrightarrow \left(a - \frac{1}{3}\right)^2\left(a + \frac{17}{3}\right) \ge 0$$

(BĐT cuối luôn đúng với điều kiện $a > -1$).

Chứng minh tương tự với các biến còn lại:

$$b^3 + 5b^2 \ge \frac{11}{3}\left(b - \frac{1}{3}\right) + \frac{16}{27}, \qquad c^3 + 5c^2 \ge \frac{11}{3}\left(c - \frac{1}{3}\right) + \frac{16}{27}.$$

Cộng vế với vế, ta được

$$S \ge \frac{11}{3}(a + b + c - 1) + \frac{16}{9} = \frac{16}{9}.$$

Khi $a = b = c = \dfrac{1}{3}$ thì $S = \dfrac{16}{9}$. Vậy $\min S = \dfrac{16}{9}$ tại $a = b = c = \dfrac{1}{3}$.

---

### Thí dụ 2
*Cho $a + b + c = -6$ với $a, b, c < -1$. Tìm giá trị lớn nhất của*

$$S = \frac{a}{a^2 + a + 1} + \frac{b}{b^2 + b + 1} + \frac{c}{c^2 + c + 1}.$$

**Phân tích.** Chọn điểm rơi $a = b = c = -2$ và đặt $f(a) = \dfrac{a}{a^2 + a + 1}$. Tính được $f'(-2) = -\dfrac{1}{3}$, $f(-2) = -\dfrac{2}{3}$. Ghép vào công thức $(**)$.

**Lời giải.** Ta sẽ chứng minh

$$\frac{a}{a^2 + a + 1} \le -\frac{1}{3}(a + 2) - \frac{2}{3}$$

$$\Leftrightarrow -a^3 - 5a^2 - 8a - 4 \ge 0 \Leftrightarrow (a + 2)^2(a + 1) \le 0 \quad (\text{luôn đúng với } a < -1).$$

Chứng minh tương tự với các biến $b, c$, ta có:

$$\frac{b}{b^2 + b + 1} \le -\frac{1}{3}(b + 2) - \frac{2}{3}, \qquad \frac{c}{c^2 + c + 1} \le -\frac{1}{3}(c + 2) - \frac{2}{3}.$$

Cộng vế với vế được

$$S \le -\frac{1}{3}(a + b + c) - 4 = 2 - 4 = -2.$$

Với $a = b = c = -2$ thì $S = -2$. Vậy $\max S = -2$ tại $a = b = c = -2$.

*Nhận xét.* Để ra đề toán, chỉ việc chọn những hàm số thỏa mãn định lý đã trình bày ở trên và có nhiều tác giả đã khai thác theo hướng này.

---

## B. Biểu thức không phân ly biến được

### Thí dụ 3
*Cho $a, b, c > -\dfrac{2}{3}$ và $4(ab + bc + ca) + a + b + c \ge 15$. Tìm giá trị nhỏ nhất của biểu thức*

$$S = a^3 + b^3 + c^3 + 2(a^2b + b^2c + c^2a).$$

**Phân tích.** Lần này $3$ biến không còn đối xứng nữa (chỉ là hoán vị vòng quanh) và cũng không nhóm dạng phân ly biến được. Ta sẽ nhóm riêng $(a^3 + 2a^2b)$ để đánh giá và coi $b$ là tham số (hoặc có thể nhóm $a^3 + 2c^2a$). Từ điều kiện ta có thể nhẩm ra dấu bằng xảy ra khi $a = b = c = 1$ và đặt $f(a) = a^3 + 2a^2b \Rightarrow f'(a) = 3a^2 + 4ab,\; f'(1) = 3 + 4b,\; f(1) = 1 + 2b$.

**Lời giải.** Ta có

$$a^3 + 2a^2b \ge (3 + 4b)(a - 1) + (1 + 2b)$$

$$\Leftrightarrow (a^3 - 1) + (2a^2b - 2b) - (3 + 4b)(a - 1) \ge 0$$

$$\Leftrightarrow (a - 1)^2(a + 2b + 2) \ge 0$$

(BĐT cuối luôn đúng với điều kiện ban đầu).

Chứng minh tương tự, ta có:

$$b^3 + 2b^2c \ge (3 + 4c)(b - 1) + (1 + 2c), \qquad c^3 + 2c^2a \ge (3 + 4a)(c - 1) + (1 + 2a).$$

Cộng vế với vế được:

$$S \ge 4(ab + bc + ca) + a + b + c - 6 \ge 15 - 6 = 9.$$

Với $a = b = c = 1$ thì $S = 9$. Vậy $\min S = 9$ tại $a = b = c = 1$.

---

### Thí dụ 4
*Cho $a, b, c \in \left[0, \dfrac{4}{3}\right]$ và $-2(ab + bc + ac) + 3(a + b + c) = 3$. Tìm giá trị nhỏ nhất*

$$S = 2(a^3 + b^3 + c^3) - 3(a^2b + b^2c + c^2a).$$

**Phân tích.** Từ điều kiện đề bài nhẩm ra $a = b = c = 1$. Đặt $f(a) = 2a^3 - 3a^2b \Rightarrow f'(1) = 6 - 6b,\; f(1) = 2 - 3b$.

**Lời giải.** Ta có

$$2a^3 - 3a^2b \ge (6 - 6b)(a - 1) + 2 - 3b \Leftrightarrow (a - 1)^2(2a - 3b + 4) \ge 0$$

(BĐT cuối luôn đúng bởi điều kiện xác định).

Chứng minh tương tự, ta có:

$$2b^3 - 3b^2c \ge (6 - 6c)(b - 1) + 2 - 3c, \qquad 2c^3 - 3c^2a \ge (6 - 6a)(c - 1) + 2 - 3a.$$

Cộng vế với vế ta được:

$$S \ge 9(a + b + c) - 6(ab + bc + ac) - 12 \ge 3 \cdot 3 - 12 = -3.$$

Với $a = b = c = 1$, thì $S = -3$. Vậy $\min S = -3$ tại $a = b = c = 1$.

---

### Thí dụ 5
*Cho các số dương $a, b, c$ thỏa mãn $ab + bc + ca = 3$. Tìm giá trị nhỏ nhất của*

$$S = 5(a^3 + b^3 + c^3) + 2(a^2b + b^2c + c^2a).$$

**Phân tích.** Đặt $f(a) = 5a^3 + 2a^2b$, tính được $f'(1) = 15 + 4b,\; f(1) = 5 + 2b$.

**Lời giải.** Ta có

$$5a^3 + 2a^2b \ge (15 + 4b)(a - 1) + 5 + 2b$$

$$\Leftrightarrow 5(a - 1)(a^2 + a + 1) + 2b(a - 1)(a + 1) - (15 + 4b)(a - 1) \ge 0$$

$$\Leftrightarrow (a - 1)[5a^2 + 5a - 10 + 2b(a - 1)] \ge 0$$

$$\Leftrightarrow (a - 1)^2(5a + 2b + 10) \ge 0$$

(BĐT cuối luôn đúng vì điều kiện xác định).

Chứng minh tương tự rồi cộng vế với vế được

$$S \ge 13(a + b + c) + 4(ab + bc + ac) - 30.$$

Lại có: $(a + b + c) \ge \sqrt{3(ab + bc + ca)} = 3 \Rightarrow S \ge 13 \cdot 3 + 4 \cdot 3 - 30 = 21$. Với $a = b = c = 1$ thì $S = 21$. Vậy $\min S = 21$ tại $a = b = c = 1$.

---

### Thí dụ 6
*Cho $a, b, c \in \left[\dfrac{1}{2}, \sqrt{2}\right]$ và $ab + bc + ca + 9 = 4(a + b + c)$. Tìm giá trị nhỏ nhất của*

$$T = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} - \left(\frac{b}{a} + \frac{a}{c} + \frac{c}{b}\right).$$

**Phân tích.** Đặt $f(a) = \dfrac{1}{a^2} - \dfrac{b}{a}$, tính được $f'(1) = -2 + b,\; f(1) = 1 - b$.

**Lời giải.** Ta có

$$\frac{1}{a^2} - \frac{b}{a} \ge (-2 + b)(a - 1) + 1 - b$$

$$\Leftrightarrow (1 - a)\left(\frac{1 + a}{a^2}\right) + b\left(\frac{a - 1}{a}\right) + (-2 + b)(1 - a) \ge 0$$

$$\Leftrightarrow (1 - a)\left(\frac{1 + a}{a^2} - 2 + b - \frac{b}{a}\right) \ge 0$$

$$\Leftrightarrow (1 - a)^2\left(\frac{2a + 1}{a^2} - \frac{b}{a}\right) \ge 0$$

(BĐT cuối luôn đúng vì điều kiện xác định).

Chứng minh tương tự rồi cộng vế với vế được:

$$T \ge -4(a + b + c) + ab + bc + ca + 9 = 0.$$

Với $a = b = c = 1$, thì $T = 0$. Vậy $\min T = 0$ tại $a = b = c = 1$.

---

### Thí dụ 7
*Cho các số dương $a, b, c$ thỏa mãn $3(ab + bc + ca) - (a + b + c) = 6$. Tìm giá trị nhỏ nhất của*

$$A = a^5 + b^5 + c^5 + 3(a^4b + b^4c + c^4a).$$

**Phân tích.** Đặt $f(a) = a^5 + 3a^4b$, tính được $f'(1) = 5 + 12b,\; f(1) = 1 + 3b$.

**Lời giải.** Ta có

$$a^5 + 3a^4b \ge (5 + 12b)(a - 1) + 1 + 3b$$

$$\Leftrightarrow (a - 1)(a^4 + a^3 + a^2 + a + 1) + 3b(a - 1)(a^3 + a^2 + a + 1) - (5 + 12b)(a - 1) \ge 0$$

$$\Leftrightarrow (a - 1)\left[3b(a^3 + a^2 + a - 3) + a^4 + a^3 + a^2 + a - 4\right] \ge 0$$

$$\Leftrightarrow (a - 1)^2\left[3b(a^2 + 2a + 3) + a^3 + 2a^2 + 3a + 4\right] \ge 0$$

(BĐT cuối luôn đúng vì điều kiện xác định).

Chứng minh tương tự rồi cộng vế với vế được

$$A \ge 12(ab + bc + ca) - 4(a + b + c) - 12 = 24 - 12 = 12.$$

Với $a = b = c = 1$ thì $A = 12$. Vậy $\min A = 12$ tại $a = b = c = 1$.

---

### Thí dụ 8
*Cho $a, b, c \in [0, 4]$ thỏa mãn $ab + bc + ac \ge 3$. Tìm giá trị nhỏ nhất của*

$$B = (a^2 + b^2 + c^2) + \sqrt{3a + 1}\,b + \sqrt{3b + 1}\,c + \sqrt{3c + 1}\,a.$$

**Phân tích.** Đặt $f(a) = a^2 + \sqrt{3a + 1}\,b$, tính được $f'(1) = 2 + \dfrac{3}{4}b,\; f(1) = 1 + 2b$. Ghép vào công thức.

**Lời giải.** Ta có

$$a^2 + \sqrt{3a + 1}\,b \ge \left(2 + \frac{3}{4}b\right)(a - 1) + 1 + 2b$$

$$\Leftrightarrow (a - 1)\left(a + 1 + \frac{3b}{\sqrt{3a + 1} + 2} - 2 - \frac{3}{4}b\right) \ge 0$$

$$\Leftrightarrow (a - 1)^2\left(1 - \frac{9b}{4(\sqrt{3a + 1} + 2)^2}\right) \ge 0$$

(BĐT cuối luôn đúng vì điều kiện xác định).

Chứng minh tương tự rồi cộng vế với vế được

$$B \ge \frac{3}{4}(ab + bc + ca) + \frac{13}{4}(a + b + c) - 3 \ge 9.$$

Với $a = b = c = 1$ thì $B = 9$. Vậy $\min B = 9$ tại $a = b = c = 1$.

---

Trên đây là một số bài toán được vận dụng bởi phương pháp tiếp tuyến, từ đó bạn đọc có thể tiếp cận và giải quyết các bài toán khác theo mô hình này, đồng thời có thể sáng tạo những bất đẳng thức hay hơn nữa. Sau đây là một số bài tập thực hành:

### Bài tập thực hành

1. *(HongKong 2002)* Cho $a, b, c, d > 0$ thỏa mãn $a + b + c + d = 1$. Chứng minh rằng

$$6(a^3 + b^3 + c^3 + d^3) \ge a^2 + b^2 + c^2 + d^2 + \frac{1}{8}.$$

2. Cho $a, b, c > 0$ thỏa mãn $3(a + b + c) + 6abc \ge ab + bc + ca + 12$. Tìm giá trị nhỏ nhất của

$$S = a^3 + b^3 + c^3 + abc(a + b + c).$$

3. *(Romania 2005)* Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh rằng

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge a^2 + b^2 + c^2.$$

4. *(Russia 2002)* Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh rằng

$$\sqrt{a} + \sqrt{b} + \sqrt{c} \ge ab + bc + ca.$$
