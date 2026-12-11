---
layout: thtt_article
title: "Suy nghĩ về một bài toán"
slug: "05-suy-nghi-ve-mot-bai-toan"
section: "Học sinh tìm tòi"
author: "Ngô Minh Nghĩa (Lớp 12T2, chuyên cấp 2–3 Lê Khiết, Quảng Ngãi)"
issue: 230
month: "08"
year: 1996
magazine_pages: "11, 15"
pages: "11, 15"
lang: vi
permalink: /thtt/230/05-suy-nghi-ve-mot-bai-toan/
---

Xuất phát từ bài toán T5/195 trên tạp chí *Toán học và Tuổi trẻ*, tác giả trình bày cách giải và quá trình từng bước tổng quát hóa bài toán lên dạng nhiều hàm số.

## Bài toán xuất phát (Bài T5/195)

**Đề bài:** Giải phương trình:

$$x^2 + x - 1 = x \cdot e^{x^2 - 1} + (x^2 - 1) e^x. \tag{*}$$

**Lời giải.** Chuyển vế và nhóm nhân tử, phương trình $(*)$ tương đương với:

$$x\left(e^{x^2 - 1} - 1\right) + (x^2 - 1)\left(e^x - 1\right) = 0. \tag{**}$$

Xét ba trường hợp theo dấu của tích $x(x^2 - 1)$:

**1. $x(x^2 - 1) = 0$:** Ta được $x = 0$, $x = 1$ hoặc $x = -1$. Thử lại vào $(**)$ thấy cả ba giá trị này đều là nghiệm.

**2. $x(x^2 - 1) < 0$:** Có hai khả năng:

- **a)** $\begin{cases} x < 0 \\ x^2 - 1 > 0 \end{cases} \Rightarrow \begin{cases} e^x - 1 < 0 \\ e^{x^2 - 1} - 1 > 0 \end{cases}$ (vì $e > 1$). Suy ra $(x^2 - 1)(e^x - 1) < 0$ và $x(e^{x^2 - 1} - 1) < 0$, nên vế trái của $(**)$ âm: phương trình vô nghiệm.
- **b)** $\begin{cases} x > 0 \\ x^2 - 1 < 0 \end{cases} \Rightarrow \begin{cases} e^x - 1 > 0 \\ e^{x^2 - 1} - 1 < 0 \end{cases}$. Suy ra $(x^2 - 1)(e^x - 1) < 0$ và $x(e^{x^2 - 1} - 1) < 0$, nên phương trình $(**)$ vô nghiệm.

**3. $x(x^2 - 1) > 0$:** Có hai khả năng:

- **a)** $\begin{cases} x > 0 \\ x^2 - 1 > 0 \end{cases} \Rightarrow \begin{cases} e^x - 1 > 0 \\ e^{x^2 - 1} - 1 > 0 \end{cases} \Rightarrow \begin{cases} (x^2 - 1)(e^x - 1) > 0 \\ x(e^{x^2 - 1} - 1) > 0 \end{cases}$, nên phương trình $(**)$ vô nghiệm.
- **b)** $\begin{cases} x < 0 \\ x^2 - 1 < 0 \end{cases} \Rightarrow \begin{cases} e^x - 1 < 0 \\ e^{x^2 - 1} - 1 < 0 \end{cases} \Rightarrow \begin{cases} (x^2 - 1)(e^x - 1) > 0 \\ x(e^{x^2 - 1} - 1) > 0 \end{cases}$, nên phương trình $(**)$ vô nghiệm.

Vậy phương trình đã cho có đúng 3 nghiệm là $x = 0$, $x = -1$ và $x = 1$.

## Mở rộng thứ nhất

Quan sát cấu trúc của $(*)$, ta thấy phương trình có dạng:

$$f(x) + g(x) = f(x) \cdot e^{g(x)} + g(x) \cdot e^{f(x)},$$

trong đó $(x^2 - 1)$ và $x$ có thể thay bằng hai biểu thức $f(x), g(x)$ bất kì, còn cơ số $e$ có thể thay bằng một số thực dương $a \ne 1$. Từ đó ta thu được:

### Bài toán 1
Giải phương trình:

$$f(x) + g(x) = f(x) \cdot a^{g(x)} + g(x) \cdot a^{f(x)} \quad (a > 0,\ a \ne 1).$$

Lời giải hoàn toàn tương tự: nghiệm của phương trình chính là tập nghiệm của tuyển hai phương trình $\left[\begin{array}{l} f(x) = 0, \\ g(x) = 0. \end{array}\right.$

## Thử mở rộng lên nhiều hàm số

Nếu mở rộng $f(x) + g(x)$ thành tổng $\sum_{i=1}^n f_i(x)$ thì sao? Xét thử với $n = 3$:

### Bài toán 2
Giải phương trình:

$$f_1(x) + f_2(x) + f_3(x) = f_1(x) \cdot a^{f_2(x)} + f_2(x) \cdot a^{f_3(x)} + f_3(x) \cdot a^{f_1(x)} \quad (a > 0,\ a \ne 1).$$

Viết lại phương trình thành:

$$f_1(x)\left[a^{f_2(x)} - 1\right] + f_2(x)\left[a^{f_3(x)} - 1\right] + f_3(x)\left[a^{f_1(x)} - 1\right] = 0.$$

- Khi $f_1(x) f_2(x) f_3(x) = 0$ hoặc khi $f_1(x), f_2(x), f_3(x)$ cùng dấu: xử lí tương tự Bài toán 1.
- Tuy nhiên, khi một hàm trái dấu với hai hàm còn lại (chẳng hạn $f_1(x)$ trái dấu với $f_2(x), f_3(x)$), lập luận về dấu bị bế tắc vì không còn sự đối xứng từng cặp giữa $f_i(x)[a^{f_j(x)} - 1]$ và $f_j(x)[a^{f_i(x)} - 1]$.

## Khắc phục và bài toán tổng quát

Để khôi phục tính đối xứng từng cặp cho trường hợp $n = 3$, ta thay bằng phương trình:

### Bài toán 3
Giải phương trình:

$$2\left[f_1(x) + f_2(x) + f_3(x)\right] = f_1(x)\cdot a^{f_2(x)} + f_1(x)\cdot a^{f_3(x)} + f_2(x)\cdot a^{f_1(x)} + f_2(x)\cdot a^{f_3(x)} + f_3(x)\cdot a^{f_1(x)} + f_3(x)\cdot a^{f_2(x)}$$

với $a > 0,\ a \ne 1$. Khi chuyển vế, các số hạng ghép thành từng cặp đối xứng $f_i(x)[a^{f_j(x)} - 1] + f_j(x)[a^{f_i(x)} - 1]$ ($i \ne j$), nên lời giải tương tự hoàn toàn như trên.

Từ nhận xét này, ta đi tới dạng tổng quát cho $n$ hàm số bất kì:

### Bài toán 4
Giải phương trình với $a > 0,\ a \ne 1$:

$$(n-1)\sum_{i=1}^n f_i(x) = f_1(x)\sum_{i=1}^n \left[a^{f_i(x)} - a^{f_1(x)}\right] + f_2(x)\sum_{i=1}^n \left[a^{f_i(x)} - a^{f_2(x)}\right] + \dots + f_n(x)\sum_{i=1}^n \left[a^{f_i(x)} - a^{f_n(x)}\right].$$

*(Lưu ý: với mỗi $k$, số hạng $i = k$ trong tổng $\sum_{i=1}^n \left[a^{f_i(x)} - a^{f_k(x)}\right]$ bị triệt tiêu, còn lại đúng $n-1$ cặp đối xứng tương ứng với $i \ne k$.)*
