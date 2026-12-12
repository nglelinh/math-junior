---
layout: thtt_article
title: "Các dạng toán liên quan đến đường tiệm cận của đồ thị hàm số phân thức"
slug: "11-cac-dang-toan-lien-quan-den-duong-tiem-can-cua-do-thi-ham-so-phan-thuc"
section: "Diễn đàn dạy học toán"
author: "Lưu Vũ Phong (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 415
month: "01"
year: 2012
magazine_pages: "27–28"
pages: "27–28"
lang: vi
permalink: /thtt/415/11-cac-dang-toan-lien-quan-den-duong-tiem-can-cua-do-thi-ham-so-phan-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/photos/header-diendan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

*Khi khảo sát và vẽ đồ thị $(C)$ của hàm số dạng phân thức $y = \dfrac{ax + b}{cx + d}$ ($c \ne 0$; $ad - bc \ne 0$), ta thấy các đường tiệm cận của $(C)$ có những tính chất như: giao điểm của hai đường tiệm cận là tâm đối xứng của $(C)$, hai nhánh của đồ thị luôn nằm về hai phía của đường tiệm cận đứng, hai đường tiệm cận vuông góc với nhau...*

*Sau đây chúng tôi xin giới thiệu việc vận dụng các tính chất đó trong việc giải một số bài toán liên quan đến tiệm cận.*

---

## Dạng 1. Bài toán liên quan đến khoảng cách

**Thí dụ 1.** *Cho hàm số $y = \dfrac{x - 1}{x - 2}$ $(C)$.*
- *a) Chứng minh rằng tích các khoảng cách từ điểm $M$ thuộc $(C)$ đến hai đường tiệm cận bằng một số không đổi.*
- *b) Tìm điểm $M$ thuộc $(C)$ để tổng các khoảng cách từ $M$ đến hai đường tiệm cận đạt giá trị nhỏ nhất.*

*Lời giải.*

a) Tiệm cận đứng $x = 2$; tiệm cận ngang $y = 1$, $M\left(x_0; 1 + \dfrac{1}{x_0 - 2}\right) \in (C)$.

Gọi $d_1, d_2$ lần lượt là khoảng cách từ $M$ đến tiệm cận đứng và tiệm cận ngang thì:

$$d_1 \cdot d_2 = |x_0 - 2| \cdot \left|1 + \frac{1}{x_0 - 2} - 1\right| = 1 \text{ (không đổi).}$$

b) Ta có $d_1 + d_2 = |x_0 - 2| + \dfrac{1}{|x_0 - 2|} \ge 2$.

$$\min(d_1 + d_2) = 2 \Leftrightarrow |x_0 - 2| = \frac{1}{|x_0 - 2|} \Leftrightarrow \left[\begin{array}{l} x_0 = 3 \\ x_0 = 1. \end{array}\right.$$

Vậy các điểm cần tìm là $M_1(3; 2)$, $M_2(1; 0)$. $\square$

---

## Dạng 2. Dựa vào tính chất hai nhánh của đồ thị $(C)$ nằm về hai phía của đường tiệm cận đứng

**Thí dụ 2.** *Cho hàm số $y = \dfrac{x + 2}{2x + 1}$ $(C)$. Với giá trị nào của $m$, đường thẳng $(d_m): y = mx + m - 1$ cắt $(C)$:*
- *a) Tại hai điểm thuộc cùng một nhánh của đồ thị.*
- *b) Tại hai điểm thuộc hai nhánh của đồ thị.*

*Lời giải.* Phương trình hoành độ giao điểm của đường thẳng $(d_m)$ và đồ thị $(C)$ là:

$$mx + m - 1 = \frac{x + 2}{2x + 1} \Leftrightarrow \begin{cases} x \ne -\dfrac{1}{2} \\ 2mx^2 + 3(m - 1)x + m - 3 = 0. \qquad (1) \end{cases}$$

a) Đường thẳng $(d_m)$ cắt $(C)$ tại hai điểm thuộc cùng một nhánh của đồ thị khi PT (1) có hai nghiệm $x_1, x_2$ sao cho $x_1 < x_2 < -\dfrac{1}{2}$ (hoặc $-\dfrac{1}{2} < x_1 < x_2$).

Đặt $t = x + \dfrac{1}{2}$. Từ PT (1) ta có:

$$2mt^2 + (m - 3)t - \frac{3}{2} = 0. \qquad (2)$$

Đòi hỏi PT (2) có hai nghiệm $t_1, t_2$ sao cho $t_1 < t_2 < 0$ (hoặc $0 < t_1 < t_2$). Do đó $m < 0$ và $m \ne -3$.

b) Đường thẳng $(d_m)$ cắt $(C)$ tại hai điểm thuộc hai nhánh của đồ thị khi PT (2) có hai nghiệm $t_1, t_2$ thỏa mãn $t_1 < 0 < t_2$. Do đó $2m\left(-\dfrac{3}{2}\right) < 0 \Leftrightarrow m > 0$. $\square$

---

**Thí dụ 3.** *Cho hàm số $y = \dfrac{x + 2}{x - 1}$ $(C)$.*
- *a) Tìm các điểm thuộc hai nhánh của $(C)$ sao cho khoảng cách của chúng là ngắn nhất.*
- *b) Gọi $(d)$ là đường thẳng qua $A(1; 0)$ có hệ số góc $k$. Tìm $k$ để $(d)$ cắt $(C)$ tại hai điểm $M, N$ thuộc hai nhánh của $(C)$ sao cho $\overrightarrow{AM} = -2\overrightarrow{AN}$.*

*Lời giải.*

a) Gọi $P$ và $Q$ lần lượt là các điểm thuộc nhánh phải và nhánh trái của $(C)$ thì $P\left(1 + a; 1 + \dfrac{3}{a}\right)$ ($a > 0$); $Q\left(1 - b; 1 - \dfrac{3}{b}\right)$ ($b > 0$).

$$PQ^2 = (a + b)^2 + 9\left(\frac{1}{a} + \frac{1}{b}\right)^2 \ge 4ab + \frac{36}{ab} \ge 24,$$

$$\min PQ = 2\sqrt{6} \Leftrightarrow \begin{cases} a = b \\ 4ab = \dfrac{36}{ab} \end{cases} \Leftrightarrow a = b = \sqrt{3}.$$

Vậy $P(1 + \sqrt{3}; 1 + \sqrt{3})$, $Q(1 - \sqrt{3}; 1 - \sqrt{3})$.

b) PT của $(d)$: $y = k(x - 1)$. PT hoành độ giao điểm của $(d)$ và $(C)$ là:

$$\frac{x + 2}{x - 1} = k(x - 1) \Leftrightarrow \begin{cases} x \ne 1 \\ kx^2 - (2k + 1)x + k - 2 = 0. \qquad (1) \end{cases}$$

Đặt $t = x - 1$. Thay vào PT (1) ta được:

$$kt^2 - t - 3 = 0. \qquad (2)$$

Để $d$ cắt $(C)$ tại hai nhánh của $(C)$ thì PT (1) có hai nghiệm thỏa mãn $x_1 < 1 < x_2 \Leftrightarrow$ PT (2) có hai nghiệm thỏa mãn $t_1 < 0 < t_2 \Leftrightarrow \dfrac{-3}{k} < 0 \Leftrightarrow k > 0$ $(*)$.

Ta có $M(x_1; y_1)$, $N(x_2; y_2)$ nên $\overrightarrow{AM} = (x_1 - 1; y_1)$; $\overrightarrow{AN} = (x_2 - 1; y_2)$.

$$\overrightarrow{AM} = -2\overrightarrow{AN} \Leftrightarrow x_1 - 1 = -2(x_2 - 1). \qquad (3)$$

$$x_1 + x_2 = \frac{2k + 1}{k} \quad (4); \qquad x_1 x_2 = \frac{k - 2}{k}. \quad (5)$$

Từ (3) và (4) tìm được $x_1, x_2$ sau đó thay vào (5) tìm được $k = \dfrac{2}{3}$ (thỏa mãn điều kiện $(*)$). $\square$

---

## Dạng 3. Tính chất của tiếp tuyến tại điểm $M$ tùy ý trên $(C)$

**Thí dụ 4.** *Cho hàm số $y = \dfrac{2x - 1}{1 - x}$ $(C)$. Gọi $I$ là giao điểm của hai tiệm cận, $M$ là một điểm trên $(C)$. Tiếp tuyến tại $M$ của đồ thị $(C)$ cắt hai đường tiệm cận tại $P$ và $Q$.*
- *a) Chứng minh rằng $M$ là trung điểm của $PQ$ và diện tích tam giác $IPQ$ không đổi.*
- *b) Tìm trên đồ thị $(C)$ điểm $M$ sao cho $\left|\overrightarrow{IP} + \overrightarrow{IQ}\right| = 2\sqrt{2}$.*

*Lời giải.* Ta có $I(1; -2)$, $M\left(x_0; \dfrac{2x_0 - 1}{1 - x_0}\right) \in (C)$, tiệm cận đứng $x = 1$, tiệm cận ngang $y = -2$. Phương trình tiếp tuyến $(\Delta)$ tại $M$ là:

$$y = \frac{1}{(1 - x_0)^2}(x - x_0) + \frac{2x_0 - 1}{1 - x_0}.$$

$(\Delta)$ cắt tiệm cận đứng và tiệm cận ngang theo thứ tự tại $P\left(1; \dfrac{2x_0}{1 - x_0}\right)$ và $Q(2x_0 - 1; -2)$.

a) Ta có $x_P + x_Q = 2x_M$. Vậy $M$ là trung điểm của $PQ$, và

$$S_{IPQ} = \frac{1}{2} IP \cdot IQ = \frac{1}{2} \cdot \frac{2}{|1 - x_0|} \cdot 2|x_0 - 1| = 2.$$

b) Theo kết quả a) thì $M$ là trung điểm $PQ$ nên $\left|\overrightarrow{IP} + \overrightarrow{IQ}\right| = \left|2\overrightarrow{IM}\right| \Rightarrow IM = \sqrt{2}$ $(1)$.

$$(1) \Leftrightarrow (x_0 - 1)^2 + \frac{1}{(x_0 - 1)^2} = 2 \Leftrightarrow (x_0 - 1)^2 = 1 \Leftrightarrow \left[\begin{array}{l} x_0 = 2 \\ x_0 = 0. \end{array}\right.$$

*(Lưu ý: Trên bản in gốc ghi nhầm $(x_0 + 1)^2$ nên ghi kết quả $M_1(0; -1)$ và $M_2(-2; 5)$; với $I(1; -2)$ đúng thì $x_0 = 2 \Rightarrow M_1(2; -3)$ và $x_0 = 0 \Rightarrow M_2(0; -1)$).* $\square$

---

## Bài tập

1. Cho hàm số $y = \dfrac{2x - 1}{1 + x}$ $(C)$. Gọi $I$ là giao điểm của hai tiệm cận. Tìm trên đồ thị $(C)$ điểm $M$ sao cho tiếp tuyến tại $M$ với đồ thị $(C)$ cắt hai đường tiệm cận tại $A$ và $B$ thỏa mãn $\left|\overrightarrow{IA} + \overrightarrow{IB}\right| = 2\sqrt{10}$.
2. Cho hàm số $y = \dfrac{2x - 3}{x - 2}$ $(C)$. Tiếp tuyến của $(C)$ tại $M$ là điểm bất kì trên $(C)$ cắt hai tiệm cận tại $A$ và $B$. Gọi $I$ là giao điểm của hai tiệm cận. Tìm tọa độ điểm $M$ sao cho hình tròn ngoại tiếp tam giác $IAB$ có diện tích nhỏ nhất.
3. Cho hàm số $y = \dfrac{-2x - 4}{x + 1}$ $(C)$. Tìm điểm $M$ thuộc $(C)$ để tiếp tuyến với đồ thị $(C)$ tại $M$ tạo với hai đường tiệm cận một tam giác có chu vi nhỏ nhất.
