---
layout: thtt_article
title: "Sử dụng máy tính cầm tay trong việc dạy và học toán"
slug: "08-su-dung-may-tinh-cam-tay-trong-viec-day-va-hoc-toan"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Hồng Trung (GV THPT Hàm Thuận Bắc, Bình Thuận)"
issue: 390
month: "12"
year: 2009
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/390/08-su-dung-may-tinh-cam-tay-trong-viec-day-va-hoc-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*Trong chương trình sách giáo khoa mới có giới thiệu cách sử dụng máy tính cầm tay vào giải toán. Trong bài viết này, chúng tôi sử dụng hiệu quả máy tính cầm tay CASIO fx-570ES vào dạy và học toán nhằm tiết kiệm thời gian tính toán, rèn luyện khả năng dự đoán, phản ứng linh hoạt, đặc biệt vào giải các bài toán dạng trắc nghiệm khách quan. Đây là một hướng đổi mới dạy và học toán xin mạnh dạn đưa ra để các bạn đồng nghiệp cùng tham khảo và góp ý kiến.*

### 1. Tiết kiệm thời gian giải toán khi sử dụng máy tính CASIO fx-570ES

#### Thí dụ 1 *(Đề thi HSG MTCT lớp 11 và 12)*
*Tìm một cặp số $(x; y)$ nguyên dương với $x$ nhỏ nhất thỏa mãn phương trình*

$$\sqrt[3]{156x^2 + 807} + (12x)^2 = 20y^2 + 52x + 59.$$

**Hướng dẫn giải.** Rút $y$ theo $x$, ta có $y = \sqrt{\dfrac{\sqrt[3]{156x^2 + 807} + (12x)^2 - 52x - 59}{20}} = f(x)$.

- Dùng lệnh `MODE` `7` xuất hiện $f(x)$; nhập toàn bộ hàm số trên vào máy.
- Bấm `=` xuất hiện `Start?` nhập `1`; bấm `=` xuất hiện `End?` nhập `30`; bấm `=` xuất hiện `Step?` nhập `1`.
- Bấm `=` xem bảng giá trị (`REPLAY`), tại $x = 11$ có $F(11) = 29$.
- *Kết quả:* $x = 11$ ứng với $y = 29$. $\square$

#### Thí dụ 2 *(Đề thi HSG MTCT lớp 11)*
*Viết $10$ số hạng đầu tiên của dãy $(u_n)$ rồi tính tích $(P_{10})$ của $10$ số hạng đó, biết rằng $u_n = \dfrac{3^n}{n^3}$, $n \in \mathbb{N}^*$.*

**Hướng dẫn giải.** Ghi vào máy `X = X + 1 : B = 3^X / X^3 : D = BD`. Bấm `CALC`, gán `X = 0`, `D = 1`, rồi lặp lại phím `=` đến khi $X = 10$, nhận được:

$$u_1 = 3,\; u_2 = \frac{9}{8},\; u_3 = 1,\; u_4 = \frac{81}{64},\; u_5 = \frac{243}{125},\; u_6 = \frac{27}{8},\; u_7 = \frac{2187}{343},\; u_8 = \frac{6561}{512},\; u_9 = 27,\; u_{10} = \frac{59049}{1000},$$

$$P_{10} \approx 3650731{,}65. \quad \square$$

#### Thí dụ 3 *(Lớp 11)*
*Cho dãy số $(u_n)$ với $u_n = \dfrac{(3 + \sqrt{2})^n - (3 - \sqrt{2})^n}{2\sqrt{2}}$, $n \in \mathbb{N}^*$.*  
a) *Tính $5$ số hạng đầu tiên của dãy số.*  
b) *Tìm hệ thức truy hồi của dãy số.*

**Hướng dẫn giải.**

a) Ghi vào máy `X = X + 1 : B = ((3+√2)^X - (3-√2)^X)/(2√2)`, bấm `CALC`, gán $X = 0$ rồi bấm `=` liên tiếp nhận được $u_1 = 1$, $u_2 = 6$, $u_3 = 29$, $u_4 = 132$, $u_5 = 589$.

b) Giả sử $u_{n+2} = au_{n+1} + bu_n + c$, $n \in \mathbb{N}^*$. Theo câu a) ta có hệ phương trình

$$\begin{cases} 6a + b + c = 29 \\ 29a + 6b + c = 132 \\ 132a + 29b + c = 589. \end{cases}$$

Dùng `MODE` `5` `2` giải hệ tìm được $a = 6, b = -7, c = 0$. Do đó $u_{n+2} = 6u_{n+1} - 7u_n$, $n \in \mathbb{N}^*$ (chứng minh bằng quy nạp toán học). $\square$

#### Thí dụ 4 *(Lớp 12)*
*Cho hàm số $y = f(x) = -2x^3 + 4x^2 - 3$ có đồ thị $(C)$.*  
a) *Khảo sát và vẽ đồ thị $(C)$ của hàm số.*  
b) *Tìm tọa độ giao điểm của $(C)$ với trục hoành.*  
c) *Viết phương trình tiếp tuyến của $(C)$ khi biết hoành độ tiếp điểm bằng $1{,}5$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-08-cubic-tangent.svg' | relative_url }}" alt="Đồ thị hàm số y = -2x^3 + 4x^2 - 3 và tiếp tuyến y = -1,5x + 1,5">
  <figcaption>Đồ thị $(C): y = -2x^3 + 4x^2 - 3$ và tiếp tuyến $y = -1{,}5x + 1{,}5$ tại $x_0 = 1{,}5$.</figcaption>
</figure>

**Hướng dẫn giải.**

a) Lập bảng giá trị bằng `MODE` `7` với `Start = -1`, `End = 3`, `Step = 1`:

| $x$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | $3$ | $-3$ | $-1$ | $-3$ | $-21$ |

b) Giải phương trình $-2x^3 + 4x^2 - 3 = 0$ bằng `MODE` `5` `4` tìm được nghiệm thực $x_1 \approx -0{,}74$ (phương trình có một nghiệm thực duy nhất).

c) Bấm `SHIFT` `d/dx` để tính $f'(1{,}5) = -1{,}5$; thay $x_0 = 1{,}5$ vào $(C)$ tìm được $y_0 = -\dfrac{3}{4}$. Vậy phương trình tiếp tuyến là

$$y = f'(x_0)(x - x_0) + y_0 = -1{,}5(x - 1{,}5) - \frac{3}{4} = -1{,}5x + 1{,}5. \quad \square$$

#### Thí dụ 5 *(Đề thi HSG MTCT Lớp 11)*
*Tìm số nguyên $n$ sao cho $1 + \sqrt{2} + \sqrt[3]{3} + \sqrt[4]{4} + \dots + \sqrt[n]{n} \approx 13{,}15116473$.*

**Hướng dẫn giải.** Xóa bộ nhớ tạm bằng `SHIFT` `CLR` `3` `=`, ghi `A = A + 1 : B = A^(1/A) : C = C + B`, dùng `CALC` bấm `=` liên tục cho tới khi xuất hiện $13{,}15116473$. Kết quả $n = 10$. $\square$

### 2. Giải toán nhanh trên máy tính CASIO fx-570ES rèn luyện khả năng dự đoán, phản ứng linh hoạt

#### Thí dụ 6 *(Lớp 12)*
*Viết phương trình mặt cầu $(S)$ ngoại tiếp tứ diện $ABCD$ biết: $A(6; -2; 3)$, $B(0; 1; 6)$, $C(2; 0; -1)$ và $D(4; 1; 0)$.*

**Hướng dẫn giải.** Phương trình mặt cầu $(S)$ có dạng $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ với $a^2 + b^2 + c^2 - d > 0$.

$$A, B, C, D \in (S) \Leftrightarrow \begin{cases} 12a - 4b + 6c + d = -49 \\ 2b + 12c + d = -37 \\ 4a - 2c + d = -5 \\ 8a + 2b + d = -17 \end{cases} \Rightarrow \begin{cases} 12a - 6b - 6c = -12 \\ -4a + 2b + 14c = -32 \\ -4a - 2b - 2c = 12. \end{cases}$$

Bấm `MODE` `5` `2` giải hệ tìm được $a = -2, b = 1, c = -3, d = -3$.

### 3. Hiệu quả của việc sử dụng máy tính CASIO fx-570ES giải các bài toán ở dạng trắc nghiệm khách quan

#### Thí dụ 7 *(Lớp 10)*
*Phương trình đường tròn đi qua ba điểm $M(1; 2)$, $N(5; 2)$ và $P(1; -3)$ là:*  
A. $x^2 + y^2 + 6x + y - 1 = 0$ &nbsp; B. $x^2 + y^2 - 6x + y - 1 = 0$ &nbsp; C. $x^2 + y^2 + 6x + y = 1$ &nbsp; D. $x^2 + y^2 - 6x - y - 1 = 0$.

**Hướng dẫn giải.** Thay tọa độ $M, N, P$ vào $x^2 + y^2 + 2ax + 2by + c = 0$ ta có hệ

$$\begin{cases} 2a + 4b + c = -5 \\ 10a + 4b + c = -29 \\ 2a - 6b + c = -10. \end{cases}$$

Dùng `MODE` `5` `2` tìm được $a = -3, b = \dfrac{1}{2}, c = -1$. Chọn **B**. $\square$

#### Thí dụ 8 *(Lớp 12)*
*Diện tích hình phẳng giới hạn bởi các đường $y = 5x^4 + 3x^2 + 3$; $y = 0$; $x = 0$; $x = 1$ là:* A. $4$ &nbsp; B. $5$ &nbsp; C. $6$ &nbsp; D. $7$.

**Hướng dẫn giải.** $S = \displaystyle\int_0^1 (5x^4 + 3x^2 + 3)\,dx = 5$ (tính trực tiếp bằng phím tích phân). Chọn **B**. $\square$

#### Thí dụ 9 *(Lớp 11)*
*Phương trình tiếp tuyến của đồ thị hàm số $y = \dfrac{x^2 - 3x + 3}{x - 1}$ tại điểm có hoành độ $x_0 = \dfrac{5}{2}$ là:*  
A. $y = -\dfrac{5}{9}x + \dfrac{7}{6}$ &nbsp; B. $y = \dfrac{5}{9}x - \dfrac{2}{9}$ &nbsp; C. $y = \dfrac{5}{9}x + \dfrac{7}{6}$ &nbsp; D. $y = -\dfrac{5}{9}x + \dfrac{2}{9}$.

**Hướng dẫn giải.** Dùng MTCT tính $y_0 = \dfrac{7}{6}$, $y'(x_0) = \dfrac{5}{9}$. Tiếp tuyến tại $\left(\dfrac{5}{2}; \dfrac{7}{6}\right)$ là $y = \dfrac{5}{9}\left(x - \dfrac{5}{2}\right) + \dfrac{7}{6} = \dfrac{5}{9}x - \dfrac{2}{9}$. Chọn **B**. $\square$

*Việc sử dụng có hiệu quả máy tính CASIO fx-570ES trong việc dạy học toán phụ thuộc vào giáo viên. Tuy nhiên, MTCT không thể thay thế được vị trí của con người, những suy luận của con người khi giải toán. Vì vậy giáo viên nên hướng dẫn học sinh chỉ sử dụng MTCT nhằm nâng cao hiệu quả trong việc giải toán, tránh việc ỷ lại hoàn toàn.*
