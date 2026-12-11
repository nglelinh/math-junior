---
layout: thtt_article
title: "Họ bài toán"
slug: "09-ho-bai-toan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Lê Văn Quang (GV Quốc học Huế)"
issue: 272
month: "02"
year: 2000
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/272/09-ho-bai-toan/
---

Xuất phát từ một phương pháp nào đó, ta có thể minh họa nó nhờ vào một hệ thống bài toán làm ví dụ. Ngược lại, cũng có trường hợp từ một bài toán cụ thể, lại có thể minh họa cùng lúc nhiều cách giải rất đặc sắc, góp phần rất lớn cho việc luyện tập toán. Việc kết hợp được cả hai hướng trên tôi nghĩ là một điều thú vị. Muốn vậy, ta có thể xuất phát từ một bài toán có chứa biến. Ta thử chọn bài toán sau:

**Bài toán (*).** Cho $n$ là số nguyên lớn hơn hoặc bằng $3$; $k$ là số nguyên thỏa mãn $2 \le k < n$. Xét $n$ số thực không âm $x_1, x_2, \dots, x_n$ có tổng bằng $1$. Đặt
$$T(n, k) = x_1x_2 \dots x_k + x_2x_3 \dots x_{k+1} + \dots + x_nx_1 \dots x_{k-1}.$$
Tìm giá trị lớn nhất của $T(n, k)$.

Ta bắt đầu từ các bài toán đơn giản sau:

## Bài toán 1.1

Xét $x_1, x_2, x_3 \ge 0$ và $x_1 + x_2 + x_3 = 1$. Tìm $\max T(3, 2)$.

**Giải.** Ta có:
$$(x_1 + x_2 + x_3)^2 = \frac{1}{2}\big[(x_1 - x_2)^2 + (x_2 - x_3)^2 + (x_3 - x_1)^2\big] + 3(x_1x_2 + x_2x_3 + x_3x_1),$$
$T(3, 2) = x_1x_2 + x_2x_3 + x_3x_1$. Do đó $T(3, 2) \le \dfrac{1}{3}$.

Đẳng thức xảy ra $\iff x_1 = x_2 = x_3 = \dfrac{1}{3}$. Vậy $\max T(3, 2) = \dfrac{1}{3}$.

## Bài toán 1.2

Xét $x_1, x_2, x_3, x_4 \ge 0$ và $x_1 + x_2 + x_3 + x_4 = 1$. Tìm $\max T(4, 2)$.

**Giải.** Ta có:
$$T(4, 2) = x_1x_2 + x_2x_3 + x_3x_4 + x_4x_1 = (x_1 + x_3)(x_2 + x_4) \le \left[\frac{(x_1 + x_3) + (x_2 + x_4)}{2}\right]^2 = \frac{1}{4}.$$

Do đó $T(4, 2) \le \dfrac{1}{4}$. Đẳng thức xảy ra $\iff x_1 + x_3 = \dfrac{1}{2}$ và $x_2 + x_4 = \dfrac{1}{2}$. Vậy $\max T(4, 2) = \dfrac{1}{4}$.

## Bài toán 1.3

Xét $x_1, x_2, x_3, x_4, x_5 \ge 0$ và $x_1 + x_2 + x_3 + x_4 + x_5 = 1$. Tìm $\max T(5, 2)$.

$$T(5, 2) = x_1x_2 + x_2x_3 + x_3x_4 + x_4x_5 + x_5x_1.$$

**Giải.** Không mất tính tổng quát có thể xem $x_1 = \min(x_i)$. Nếu cần ta có thể đánh chỉ số lại. Lúc đó:
$$T(5, 2) \le x_1x_2 + x_2x_3 + x_3x_4 + x_4x_5 + x_5x_2 \le (x_1 + x_3 + x_5)(x_2 + x_4) \le \left[\frac{(x_1 + x_3 + x_5) + (x_2 + x_4)}{2}\right]^2 = \frac{1}{4}.$$

Do đó $T(5, 2) \le \dfrac{1}{4}$. Khi $x_1 = x_2 = x_3 = 0$, $x_4 = x_5 = \dfrac{1}{2}$ thì đẳng thức xảy ra. Vậy $\max T(5, 2) = \dfrac{1}{4}$.

## Bài toán 1.4

Tìm $\max T(2m, 2)$ với $m \ge 3$.

Cùng cách giải như bài toán 1.2 ta có $\max T(2m, 2) = \dfrac{1}{4}$.

## Bài toán 1.5

Tìm $\max T(2m + 1, 2)$ với $m \ge 3$.

Cùng cách giải như bài toán 1.3 ta cũng có $\max T(2m + 1, 2) = \dfrac{1}{4}$. Từ việc giải các bài toán trên ta có thể đưa ra lời giải cho bài toán sau:

**Bài toán (I).** Xét $x_1, x_2, \dots, x_n$ là các số thực không âm, có tổng bằng $1$. Đặt $T(n, 2) = x_1x_2 + x_2x_3 + \dots + x_nx_1$ ($n \ge 3$). Chứng minh rằng:
$$\max T(n, 2) = \frac{n + 4 + |n - 4|}{8n}.$$

Ta lại tiếp tục bài toán như sau:

## Bài toán 2.1

Xét $x_1, x_2, x_3, x_4 \ge 0$ và $x_1 + x_2 + x_3 + x_4 = 1$. Tìm $\max T(4, 3)$.

**Giải.** Ta có:
$$\begin{aligned}
T(4, 3) &= x_1x_2(x_3 + x_4) + x_3x_4(x_1 + x_2) \\
&\le \left(\frac{x_1 + x_2}{2}\right)^2 (x_3 + x_4) + \left(\frac{x_3 + x_4}{2}\right)^2 (x_1 + x_2) \\
&= \frac{(x_1 + x_2)(x_3 + x_4)(x_1 + x_2 + x_3 + x_4)}{4} \\
&\le \frac{(x_1 + x_2 + x_3 + x_4)^3}{16} = \frac{1}{16}.
\end{aligned}$$

Khi $x_1 = x_2 = x_3 = x_4 = \dfrac{1}{4}$ thì $T(4, 3) = \dfrac{1}{16}$. Vậy $\max T(4, 3) = \dfrac{1}{16}$.

## Bài toán 2.2

Xét $x_1, x_2, x_3, x_4, x_5 \ge 0$ và $x_1 + x_2 + x_3 + x_4 + x_5 = 1$. Tìm $\max T(5, 3)$.

**Giải.** Có thể giả sử $x_1 = \min(x_i)$. Ta có:
$$\begin{aligned}
T(5, 3) &= x_1(x_2 + x_4)(x_3 + x_5) + x_3x_4(x_2 + x_5 + x_1) \\
&\le x_1\left[\frac{(x_1 + x_4 + x_3 + x_5)}{2}\right]^2 + \left[\frac{(x_3 + x_4 + x_2 + x_5 + x_1)}{3}\right]^3
\end{aligned}$$
*(trong đó dùng $x_2 + x_4 + x_3 + x_5 = 1 - x_1$ và $x_3 + x_4 + (x_2 + x_5 + x_1) = 1$, thực tế đánh giá $x_3x_4(x_2 + x_5) \le \left(\dfrac{1 - 2x_1}{3}\right)^3$)*:
$$T(5, 3) \le \frac{x_1(1 - x_1)^2}{4} + \frac{(1 - 2x_1)^3}{27} \le \frac{-5x_1^3 - 6x_1^2 + 3x_1 + 4}{108}.$$

Xét $f(x) = -5x^3 - 6x^2 + 3x + 4$ với $0 \le x \le \dfrac{1}{5}$ (chú ý $\min(x_i) \le \dfrac{1}{5}$).

$f'(x) = -15(x + 1)\left(x - \dfrac{1}{5}\right) \ge 0$ $\forall x \in \left[0; \dfrac{1}{5}\right]$. Do đó $\max f(x) = f\left(\dfrac{1}{5}\right) = \dfrac{108}{25}$ với $x \in \left[0; \dfrac{1}{5}\right]$.

Từ đó $T(5, 3) \le \dfrac{1}{25}$. Khi $x_1 = x_2 = x_3 = x_4 = x_5 = \dfrac{1}{5}$ thì $T(5, 3) = \dfrac{1}{25}$. Vậy $\max T(5, 3) = \dfrac{1}{25}$.

## Bài toán 2.3

Xét $3m$ ($m \ge 2$) số thực không âm $x_1, x_2, \dots, x_{3m}$ có tổng bằng $1$. Tìm $\max T(3m, 3)$.

**Giải.** Ta có:
$$T(3m, 3) \le (x_1 + x_4 + \dots + x_{3m-2})(x_2 + x_5 + \dots + x_{3m-1})(x_3 + x_6 + \dots + x_{3m}) \le \left(\frac{x_1 + x_2 + \dots + x_{3m}}{3}\right)^3 = \frac{1}{27}.$$

Khi $x_1 = x_2 = x_3 = \dfrac{1}{3}$, $x_4 = x_5 = \dots = x_{3m} = 0$ thì $T(3m, 3) = \dfrac{1}{27}$. Vậy $\max T(3m, 3) = \dfrac{1}{27}$ ($m \ge 2$).

## Bài toán 2.4

Xét $3m + 1$ ($m \ge 2$) số thực không âm $x_1, x_2, \dots, x_{3m+1}$ có tổng bằng $1$. Tìm $\max T(3m + 1, 3)$.

**Giải.** Có thể giả sử $x_1 = \min(x_i)$. Ta có:
$$\begin{aligned}
T(3m + 1, 3) &= (x_1x_2x_3 + \dots + x_{3m-1}x_{3m}x_1) + x_{3m}x_{3m+1}x_1 + x_{3m+1}x_1x_2 \\
&\le x_1x_2x_3 + \dots + x_{3m-1}x_{3m}x_1 + x_{3m}x_{3m+1}x_2 + x_{3m+1}x_3x_2 \\
&\le (x_1 + x_4 + \dots + x_{3m+1})(x_2 + x_5 + \dots + x_{3m-1})(x_3 + x_6 + \dots + x_{3m}) \\
&\le \left(\frac{x_1 + x_2 + \dots + x_{3m+1}}{3}\right)^3 = \frac{1}{27}.
\end{aligned}$$

Khi $x_1 = x_2 = x_3 = \dfrac{1}{3}$, $x_4 = x_5 = \dots = x_{3m+1} = 0$ thì $T(3m + 1, 3) = \dfrac{1}{27}$. Vậy $\max T(3m + 1, 3) = \dfrac{1}{27}$.

## Bài toán 2.5

Xét $3m + 2$ ($m \ge 2$) số thực không âm $x_1, x_2, \dots, x_{3m+2}$ có tổng bằng $1$. Tìm $\max T(3m + 2, 3)$.

**Giải.** Có thể giả sử $x_3 = \max(x_i)$. Nếu cần ta có thể đánh chỉ số lại. Ta có:
$$\begin{aligned}
T(3m + 2, 3) &= (x_1x_2x_3 + \dots + x_{3m}x_{3m+1}x_{3m+2}) + x_{3m+1}x_{3m+2}x_1 + x_{3m+2}x_1x_2 \\
&\le x_1x_2x_3 + \dots + x_{3m}x_{3m+1}x_{3m+2} + x_{3m+1}x_{3m+2}x_3 + x_{3m+2}x_1x_3 \\
&\le (x_1 + x_4 + \dots + x_{3m+1})(x_2 + x_5 + \dots + x_{3m+2})(x_3 + x_6 + \dots + x_{3m}) \\
&\le \left(\frac{x_1 + x_2 + \dots + x_{3m+2}}{3}\right)^3 = \frac{1}{27}.
\end{aligned}$$

Khi $x_1 = x_2 = x_3 = \dfrac{1}{3}$, $x_4 = x_5 = \dots = x_{3m+2} = 0$ thì $T(3m + 2, 3) = \dfrac{1}{27}$. Vậy $\max T(3m + 2, 3) = \dfrac{1}{27}$.

Từ đây ta có thể đưa ra lời giải cho bài toán sau:

**Bài toán (II).** Xét $x_1, x_2, \dots, x_n$ là $n$ các số thực không âm, có tổng bằng $1$. Đặt $T(n, 3) = x_1x_2x_3 + x_2x_3x_4 + \dots + x_nx_1x_2$ ($n \ge 4$). Chứng minh rằng:
$$\max T(n, 3) = \frac{n^2 + 27 + |n^2 - 27|}{54n^2}.$$

Cùng một lược đồ tương tự như trên ta cũng đi tới các bài toán sau:

- *Bài toán 3.1.* Tìm $\max T(5, 4)$. ĐS: $\dfrac{1}{125}$.
- *Bài toán 3.2.* Tìm $\max T(6, 4)$. ĐS: $\dfrac{1}{216}$.
- *Bài toán 3.3.* Tìm $\max T(7, 4)$. ĐS: $\dfrac{1}{256}$.
- *Bài toán 3.4.* Tìm $\max T(4m, 4)$ ($m \ge 2$).
- *Bài toán 3.5.* Tìm $\max T(4m + 1, 4)$ ($m \ge 2$).
- *Bài toán 3.6.* Tìm $\max T(4m + 2, 4)$ ($m \ge 2$).
- *Bài toán 3.7.* Tìm $\max T(4m + 3, 4)$ ($m \ge 2$).

Các bài toán 3.4; 3.5; 3.6; 3.7 cùng có đáp số $\dfrac{1}{256}$. Từ đó các bạn thử phát biểu bài toán cho $T(n, 4)$.

Tới đây, nếu chúng ta còn thời gian và đặc biệt là hứng thú thì ta có thể hình thành các bài toán tiếp theo. Xin được phép dừng lại và có mấy nhận xét sau:

1. Việc giải được bài toán tổng quát thì thật tuyệt vời, nhưng nếu chưa giải được nó mà ta giải được các bài toán đặc biệt thì cũng rất thú vị, và cũng có ích cho việc tiếp cận đến bài toán tổng quát.
2. Trong bài toán $(*)$ thì với các trường hợp như $k = n - 1$ hoặc $n$ là bội số của $k$, ta có thể tìm ra ngay kết quả của $\max T(n, k)$. Từ các kết quả đã biết, phải chăng:
$$\max T(n, k) = \frac{n^{k-1} + k^k + |n^{k-1} - k^k|}{2k^k n^{k-1}} \quad \text{với } 2 \le k < n?$$
3. Chúng ta có thể giải hoặc đọc hằng hà sa số bài toán riêng lẻ nhưng rồi chắc cũng phải quên. Cái còn lại, theo tôi, đáng nhớ nhất là những phương pháp giải toán nào đó. Nhưng để minh họa phương pháp thì lại cần những bài toán cụ thể, rõ ràng.

Tôi ước ao có được nhiều "Họ bài toán" kiểu trên, phủ đều khắp tất cả các phân môn của toán phổ thông.

---

> **THÔNG BÁO:** Từ tháng 2 năm 2000 trụ sở Tòa soạn Tạp chí *Toán học và Tuổi trẻ* chuyển về địa điểm mới. Mọi liên lạc và thư từ xin theo địa chỉ: **Tạp chí TOÁN HỌC VÀ TUỔI TRẺ — Số 57 (cũ) Giảng Võ, Hà Nội**. Số điện thoại: 04.5142648 – 04.5142650. Số fax: (84).4.5142648.
