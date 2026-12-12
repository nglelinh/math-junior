---
layout: thtt_article
title: "Xây dựng một số hệ thức Viète lạ và đẹp"
slug: "01-xay-dung-mot-so-he-thuc-viete-la-va-dep"
section: "Dành cho Trung học Cơ sở"
author: "Bùi Minh Trung (GV THCS Mỹ Long Nam, H. Cầu Ngang, Trà Vinh)"
issue: 542
month: 8
year: 2022
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/542/xay-dung-mot-so-he-thuc-viete-la-va-dep/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Hệ thức Viète xuất hiện thường xuyên trong các đề thi học sinh giỏi cấp tỉnh, đề tuyển sinh vào lớp 10 thường hoặc chuyên ở hầu hết các tỉnh. Với mức độ khó dễ khác nhau. Những năm gần đây dạng toán này được xây dựng với một kiểu dáng mới, lạ mắt. Trong bài viết này tác giả xin giới thiệu một số hệ thức lạ và đẹp về hệ thức Viète như vậy.

## Dạng đa thức, phân thức

**Thí dụ 1.** Cho phương trình $x^2 - (2m + 1)x + 4m - 2 = 0$. Tìm giá trị của $m$ để phương trình có hai nghiệm $x_1; x_2$ sao cho $x_1^4 + 3x_2 = 7$.

**Lời giải.** Ta có $\Delta = (2m + 1)^2 - 4(4m - 2) = (2m - 3)^2$. Khi đó phương trình có hai nghiệm $x = 2m - 1; x = 2$. Theo giả thiết:
$$x_1^4 + 3x_2 = 7 \Leftrightarrow \left[\begin{array}{l} (2m - 1)^4 + 3 \cdot 2 = 7 \\ 2^4 + 3(2m - 1) = 7 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} (2m - 1)^4 = 1 \\ 3(2m - 1) = -9 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = 1 \\ m = 0 \\ m = -1. \end{array}\right.$$

**Thí dụ 2.** Tìm $m$ để phương trình $x^2 - 2(m - 3)x + 3m^2 - 8m + 5 = 0$ (với $m$ là tham số) có $2$ nghiệm $x_1; x_2$ phân biệt thỏa mãn điều kiện $x_1^2 + 2x_2^2 - 3x_1 x_2 = x_1 - x_2$. *(Chuyên Toán Bình Phước 2021 – 2022)*

**Lời giải.** Phương trình có hai nghiệm phân biệt khi $\Delta' = (m - 3)^2 - 3m^2 + 8m - 5 > 0 \Leftrightarrow -2m^2 + 2m + 4 > 0 \Leftrightarrow -1 < m < 2$.

Theo hệ thức Viète ta có $\begin{cases} x_1 + x_2 = 2(m - 3) \quad (1) \\ x_1 x_2 = 3m^2 - 8m + 5 \quad (2). \end{cases}$

Theo giả thiết: $x_1^2 + 2x_2^2 - 3x_1 x_2 = x_1 - x_2 \Leftrightarrow (x_1 - x_2)(x_1 - 2x_2 - 1) = 0 \Leftrightarrow \left[\begin{array}{l} x_1 - x_2 = 0 \\ x_1 - 2x_2 - 1 = 0. \end{array}\right.$

- TH1: $x_1 - x_2 = 0$ (loại vì $x_1 \neq x_2$).
- TH2: $x_1 - 2x_2 - 1 = 0$, kết hợp với (1) ta có hệ $\begin{cases} x_1 + x_2 = 2(m - 3) \\ x_1 - 2x_2 - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x_2 = \dfrac{2m - 7}{3} \\ x_1 = \dfrac{4m - 11}{3}. \end{cases}$

Thay $x_1; x_2$ tìm được vào (2) ta có:
$$\dfrac{4m - 11}{3} \cdot \dfrac{2m - 7}{3} = 3m^2 - 8m + 5 \Leftrightarrow 19m^2 - 22m - 32 = 0 \Leftrightarrow \left[\begin{array}{l} m = 2 \\ m = \dfrac{-16}{19}. \end{array}\right.$$

Kết hợp với điều kiện ta có $m = \dfrac{-16}{19}$ thì thỏa mãn yêu cầu bài toán.

**Thí dụ 3.** Cho phương trình $x^2 - 2(m - 1)x + 2m - 5 = 0$ (trong đó $m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có $2$ nghiệm $x_1; x_2$ thỏa mãn điều kiện $(x_1^2 - 2mx_1 + 2m - 1)(x_2^2 - 2mx_2 + 2m - 1) < 0$. *(Chuyên Toán Lào Cai 2021 – 2022)*

**Lời giải.** Ta có $\Delta' = [-(m - 1)]^2 - 2m + 5 = m^2 - 4m + 6 = (m - 2)^2 + 2 > 0, \forall m$. Suy ra phương trình luôn có $2$ nghiệm phân biệt với mọi $m$. Theo hệ thức Viète ta có $\begin{cases} x_1 + x_2 = 2(m - 1) \\ x_1 x_2 = 2m - 5. \end{cases}$

Vì $x_1; x_2$ là nghiệm của phương trình nên ta có:
$$\begin{cases} x_1^2 - 2(m - 1)x_1 + 2m - 5 = 0 \\ x_2^2 - 2(m - 1)x_2 + 2m - 5 = 0 \end{cases} \Rightarrow \begin{cases} x_1^2 - 2mx_1 + 2m - 1 = 4 - 2x_1 \\ x_2^2 - 2mx_2 + 2m - 1 = 4 - 2x_2. \end{cases}$$

Do đó:
$$(x_1^2 - 2mx_1 + 2m - 1)(x_2^2 - 2mx_2 + 2m - 1) < 0 \Leftrightarrow (4 - 2x_1)(4 - 2x_2) < 0$$
$$\Leftrightarrow 16 - 8(x_1 + x_2) + 4x_1 x_2 < 0 \Leftrightarrow 16 - 8 \cdot 2(m - 1) + 4(2m - 5) < 0 \Leftrightarrow 12 - 8m < 0 \Leftrightarrow m > \dfrac{3}{2}.$$

**Thí dụ 4.** Cho phương trình $x^2 + 4x - m^2 + 4 = 0$ (trong đó $m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có $2$ nghiệm $x_1; x_2$ thỏa mãn $x_2 = x_1^3 + 4x_1^2$.

**Lời giải.** Ta có $\Delta' = 2^2 - 1 \cdot (-m^2 + 4) = m^2$. Suy ra phương trình luôn có $2$ nghiệm phân biệt khi $\Delta' > 0 \Leftrightarrow m^2 > 0 \Leftrightarrow m \neq 0$. Theo hệ thức Viète ta có $\begin{cases} x_1 + x_2 = -4 \\ x_1 x_2 = -m^2 + 4. \end{cases}$

Thay $x_2 = x_1^3 + 4x_1^2$ vào $x_1 + x_2 = -4$, ta được:
$$x_1 + (x_1^3 + 4x_1^2) = -4 \Leftrightarrow (x_1 + 4)(x_1^2 + 1) = 0 \Rightarrow \begin{cases} x_1 = -4 \\ x_2 = 0. \end{cases}$$

Thay $x_1 = -4; x_2 = 0$ vào $x_1 x_2 = -m^2 + 4$ suy ra $-m^2 + 4 = 0 \Rightarrow m = \pm 2$. Vậy $m = \pm 2$ là các giá trị cần tìm.

**Thí dụ 5.** Cho phương trình $4x^2 + (m^2 + 2m - 15)x + (m + 1)^2 - 20 = 0$ ($m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có hai nghiệm $x_1; x_2$ thỏa mãn $x_1^2 + x_2 + 2019 = 0$.

**Lời giải.** Phương trình đã cho tương đương với $4x^2 + (m^2 + 2m - 15)x + m^2 + 2m - 19 = 0$. Vì $a - b + c = 0$ nên phương trình có hai nghiệm là $x = -1; x = \dfrac{19 - 2m - m^2}{4}$.

- TH1: $x_1 = -1; x_2 = \dfrac{19 - 2m - m^2}{4}$. Khi đó $x_1^2 + x_2 + 2019 = 0 \Leftrightarrow 1 + \dfrac{19 - 2m - m^2}{4} + 2019 = 0 \Leftrightarrow m^2 + 2m - 8099 = 0 \Leftrightarrow \left[\begin{array}{l} m = 89 \\ m = -91. \end{array}\right.$
- TH2: $x_1 = \dfrac{19 - 2m - m^2}{4}; x_2 = -1$. Khi đó $\left(\dfrac{19 - 2m - m^2}{4}\right)^2 - 1 + 2019 = 0 \Leftrightarrow \left(\dfrac{19 - 2m - m^2}{4}\right)^2 = -2018$ (vô lý).

Vậy $m \in \{89; -91\}$ là các giá trị cần tìm.

**Thí dụ 6.** Cho phương trình $x^2 + 5x + m - 2 = 0$ ($m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có hai nghiệm $x_1; x_2$ thỏa mãn $x_1(32x_1^4 - 1) + x_2(x_2^4 - 1) = 5$.

**Lời giải.** Ta có $\Delta = 5^2 - 4(m - 2) = 33 - 4m$. Suy ra phương trình luôn có $2$ nghiệm khi $\Delta \ge 0 \Leftrightarrow m \le \dfrac{33}{4}$. Theo hệ thức Viète ta có $\begin{cases} x_1 + x_2 = -5 \\ x_1 x_2 = m - 2. \end{cases}$ Do đó:
$$x_1(32x_1^4 - 1) + x_2(x_2^4 - 1) = 5 \Leftrightarrow 32x_1^5 - x_1 + x_2^5 - x_2 = 5 \Leftrightarrow 32x_1^5 = -x_2^5 + (x_1 + x_2) + 5 \Leftrightarrow 32x_1^5 = -x_2^5 \Leftrightarrow x_2 = -2x_1.$$

Khi đó $x_1 + x_2 = x_1 - 2x_1 = -5 \Leftrightarrow x_1 = 5, x_2 = -10$. Mà $x_1 x_2 = m - 2 \Rightarrow m - 2 = -50 \Leftrightarrow m = -48$ (thỏa mãn). Vậy $m = -48$ là giá trị cần tìm.

**Thí dụ 7.** Cho phương trình $x^2 - mx - m - 1 = 0$ ($m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1; x_2$ thỏa mãn $2x_1 - 3x_2 = 5$.

**Lời giải.** Ta có $\Delta = (-m)^2 - 4 \cdot 1 \cdot (-m - 1) = (m + 2)^2$. Suy ra phương trình có $2$ nghiệm phân biệt khi $\Delta > 0 \Leftrightarrow m \neq -2$. Theo hệ thức Viète ta có $\begin{cases} x_1 + x_2 = m \\ x_1 x_2 = -m - 1. \end{cases}$

Giải hệ $\begin{cases} x_1 + x_2 = m \\ 2x_1 - 3x_2 = 5 \end{cases} \Leftrightarrow x_1 = \dfrac{3m + 5}{5}; x_2 = \dfrac{2m - 5}{5}$. Thay vào $x_1 x_2 = -m - 1$ ta được:
$$\dfrac{3m + 5}{5} \cdot \dfrac{2m - 5}{5} = -m - 1 \Leftrightarrow 6m^2 + 20m = 0 \Leftrightarrow \left[\begin{array}{l} m = 0 \\ m = -\dfrac{10}{3}. \end{array}\right.$$
Vậy $m = 0; m = -\dfrac{10}{3}$ là các giá trị cần tìm.

## Dạng biểu thức chứa căn

**Thí dụ 8.** Tìm tất cả các giá trị của tham số $m$ để phương trình $x^2 - 5x + 2m - 2 = 0$ có hai nghiệm dương phân biệt $x_1; x_2$ thỏa mãn $\sqrt{x_1^2 - 4x_1 + 2m - 2} + \sqrt{x_2} = 3$. *(Chuyên Toán Quảng Ngãi 2021 – 2022)*

**Lời giải.** Phương trình có $2$ nghiệm dương phân biệt $x_1, x_2 \Leftrightarrow \begin{cases} \Delta = 25 - 4(2m - 2) > 0 \\ S = x_1 + x_2 = 5 > 0 \\ P = x_1 x_2 = 2m - 2 > 0 \end{cases} \Leftrightarrow 1 < m < \dfrac{33}{8}$.

Ta có:
$$\sqrt{x_1^2 - 4x_1 + 2m - 2} + \sqrt{x_2} = 3 \Leftrightarrow \sqrt{x_1^2 - 5x_1 + 2m - 2 + x_1} + \sqrt{x_2} = 3 \Leftrightarrow \sqrt{x_1} + \sqrt{x_2} = 3$$
(vì $x_1^2 - 5x_1 + 2m - 2 = 0$) $\Leftrightarrow x_1 + x_2 + 2\sqrt{x_1 x_2} = 9 \Leftrightarrow \sqrt{x_1 x_2} = 2 \Leftrightarrow 2m - 2 = 4 \Leftrightarrow m = 3$ (thỏa mãn).

**Thí dụ 9.** Cho phương trình $x^2 - (m - 2)x - 2 = 0$ (trong đó $m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có $2$ nghiệm phân biệt $x_1; x_2$ thỏa mãn điều kiện $\sqrt{x_1^2 + 2022} - 2x_1 = \sqrt{x_2^2 + 2022} + 2x_2$.

**Lời giải.** Ta có $\Delta = (m - 2)^2 - 4(-2) = (m - 2)^2 + 8 > 0 \Rightarrow$ phương trình đã cho luôn có hai nghiệm phân biệt $x_1; x_2$ với mọi $m$. Theo giả thiết:
$$\sqrt{x_1^2 + 2022} - \sqrt{x_2^2 + 2022} - 2(x_1 + x_2) = 0 \Leftrightarrow \dfrac{x_1^2 + 2022 - (x_2^2 + 2022)}{\sqrt{x_1^2 + 2022} + \sqrt{x_2^2 + 2022}} - 2(x_1 + x_2) = 0$$
$$\Leftrightarrow (x_1 + x_2)\left(\dfrac{x_1 - x_2}{\sqrt{x_1^2 + 2022} + \sqrt{x_2^2 + 2022}} - 2\right) = 0.$$

- TH1: $x_1 + x_2 = 0 \Leftrightarrow -\dfrac{b}{a} = m - 2 = 0 \Rightarrow m = 2$.
- TH2: $\dfrac{x_1 - x_2}{\sqrt{x_1^2 + 2022} + \sqrt{x_2^2 + 2022}} = 2\ (*) \Rightarrow x_1 - x_2 = 2\left(\sqrt{x_1^2 + 2022} + \sqrt{x_2^2 + 2022}\right)$. Mà $\sqrt{x_1^2 + 2022} + \sqrt{x_2^2 + 2022} > \sqrt{x_1^2} + \sqrt{x_2^2} = |x_1| + |x_2| \ge x_1 - x_2$, nên phương trình $(*)$ vô nghiệm.

Vậy $m = 2$ là giá trị cần tìm.

**Thí dụ 10.** Cho phương trình $x^2 - 5x + m - 1 = 0$ (trong đó $m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có $2$ nghiệm phân biệt $x_1; x_2$ sao cho $2x_1 = \sqrt{x_2}$.

**Lời giải.** Ta có $\Delta = (-5)^2 - 4 \cdot 1 \cdot (m - 1) = 29 - 4m$. Phương trình có hai nghiệm phân biệt khi $\Delta > 0 \Leftrightarrow m < \dfrac{29}{4}$. Theo hệ thức Viète ta có $x_1 + x_2 = 5;\ x_1 x_2 = m - 1$.

Theo giả thiết $2x_1 = \sqrt{x_2} \Leftrightarrow \begin{cases} x_1 > 0 \\ x_2 > 0 \\ 4x_1^2 = x_2 \end{cases} \Leftrightarrow \begin{cases} m > 1 \\ 4x_1^2 = x_2. \end{cases}$

Thay $4x_1^2 = x_2$ vào $x_1 + x_2 = 5$ suy ra $4x_1^2 + x_1 - 5 = 0 \Leftrightarrow \left[\begin{array}{l} x_1 = 1 \text{ (nhận)} \\ x_1 = -\dfrac{5}{4} \text{ (loại)}. \end{array}\right.$

Với $x_1 = 1 \Rightarrow x_2 = 4$, thay vào $x_1 x_2 = m - 1$ suy ra $1 \cdot 4 = m - 1 \Leftrightarrow m = 5$ (nhận). Vậy $m = 5$ là giá trị cần tìm.

**Thí dụ 11.** Cho phương trình $x^2 - (2m + 1)x + m^2 + m = 0$ (trong đó $m$ là tham số). Tìm tất cả các giá trị của $m$ để phương trình có $2$ nghiệm phân biệt $x_1; x_2$ thỏa mãn điều kiện $\sqrt{2x_1} + 1 = x_2$.

**Lời giải.** Ta có $\Delta = (2m + 1)^2 - 4(m^2 + m) = 1 > 0$. Phương trình có hai nghiệm phân biệt $x = m + 1; x = m$.

- Xét $x_1 = m + 1; x_2 = m$. Khi đó $\sqrt{2(m + 1)} + 1 = m \Leftrightarrow \sqrt{2(m + 1)} = m - 1 \Leftrightarrow \begin{cases} m \ge 1 \\ m^2 - 4m - 1 = 0 \end{cases} \Leftrightarrow m = 2 + \sqrt{5}$.
- Xét $x_1 = m; x_2 = m + 1$. Khi đó $\sqrt{2m} + 1 = m + 1 \Leftrightarrow \sqrt{2m} = m \Leftrightarrow \begin{cases} m \ge 0 \\ 2m = m^2 \end{cases} \Leftrightarrow m = 0; m = 2$.

Vậy ta được $m = 0; m = 2; m = 2 + \sqrt{5}$.

## Dạng biểu thức chứa dấu giá trị tuyệt đối

**Thí dụ 12.** Cho phương trình $x^2 + (m - 1)x - m^2 - 2 = 0$ ($x$ là ẩn, $m$ là tham số). Tìm giá trị của $m$ để phương trình có hai nghiệm trái dấu thỏa mãn $2|x_1| - |x_2| = 4$ (biết $x_1 < x_2$). *(Chuyên Toán Lâm Đồng 2021 – 2022)*

**Lời giải.** Phương trình có hai nghiệm trái dấu thì $P < 0 \Leftrightarrow ac = 1 \cdot (-m^2 - 2) < 0$ (luôn đúng với mọi $m$). Vì $x_1 < 0 < x_2 \Rightarrow 2|x_1| - |x_2| = 4 \Rightarrow -2x_1 - x_2 = 4$ (1).

Theo hệ thức Viète ta có $\begin{cases} x_1 + x_2 = 1 - m \quad (2) \\ x_1 x_2 = -m^2 - 2 \quad (3). \end{cases}$

Từ (1) và (2) suy ra $\begin{cases} x_1 = m - 5 \\ x_2 = 6 - 2m. \end{cases}$ Vì $x_1 < 0 < x_2$ nên $m < 3$. Thay vào (3) ta được $(m - 5)(6 - 2m) = -m^2 - 2 \Leftrightarrow \left[\begin{array}{l} m = 2 \\ m = 14. \end{array}\right.$ Kết hợp $m < 3$ ta được $m = 2$.

**Thí dụ 13.** Cho phương trình $x^2 - 2mx - 1 = 0$ ($x$ là ẩn, $m$ là tham số). Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1; x_2$ thỏa mãn $x_1 < x_2$ và $|x_2| = |x_1| + 2022$.

**Lời giải.** Ta có $\Delta = 4m^2 + 4 > 0$ nên phương trình có hai nghiệm phân biệt với mọi $m$. Theo hệ thức Viète: $\begin{cases} x_1 + x_2 = 2m \\ x_1 x_2 = -1. \end{cases}$ Vì $x_1 x_2 = -1$ và $x_1 < x_2$ nên $x_1 < 0 < x_2$. Do đó $|x_2| = |x_1| + 2022 \Leftrightarrow x_2 = -x_1 + 2022 \Leftrightarrow x_1 + x_2 = 2022 \Leftrightarrow 2m = 2022 \Leftrightarrow m = 1011$.

**Thí dụ 14.** Cho phương trình $x^2 - mx + 2m - 4 = 0$ ($x$ là ẩn, $m$ là tham số). Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1; x_2$ thỏa mãn $|x_1| + |x_2| = 3$.

**Lời giải.** Ta có $\Delta = (-m)^2 - 4(2m - 4) = (m - 4)^2$. Phương trình có hai nghiệm phân biệt $\Leftrightarrow m \neq 4$. Theo Viète: $x_1 + x_2 = m;\ x_1 x_2 = 2m - 4$.

Xét $(|x_1| + |x_2|)^2 = x_1^2 + x_2^2 + 2|x_1 x_2| = (x_1 + x_2)^2 - 2x_1 x_2 + 2|x_1 x_2| = m^2 - 4m + 8 + 4|m - 2| = (m - 2)^2 + 4|m - 2| + 4$.

Mà $|x_1| + |x_2| = 3 \Leftrightarrow (m - 2)^2 + 4|m - 2| - 5 = 0 \Leftrightarrow |m - 2| = 1 \Leftrightarrow \left[\begin{array}{l} m = 1 \\ m = 3. \end{array}\right.$ Vậy $m = 1; m = 3$.

**Thí dụ 15.** Cho phương trình $x^2 - 2mx - 3 = 0$ ($x$ là ẩn, $m$ là tham số). Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1; x_2$ thỏa mãn $|x_1| + 3|x_2| = 6$.

**Lời giải.** Ta có $\Delta = 4m^2 + 12 > 0, \forall m$. Theo Viète: $x_1 + x_2 = 2m;\ x_1 x_2 = -3$. Mặt khác, theo BĐT Cauchy: $|x_1| + 3|x_2| \ge 2\sqrt{3|x_1 x_2|} = 2\sqrt{3 \cdot |-3|} = 6$.

Dấu đẳng thức xảy ra khi $|x_1| = 3|x_2| \Rightarrow |x_1 x_2| = 3(|x_2|)^2 = 3 \Leftrightarrow x_2 = \pm 1$.
- Với $x_2 = 1 \Rightarrow x_1 = -3$, do đó $2m = -2 \Leftrightarrow m = -1$.
- Với $x_2 = -1 \Rightarrow x_1 = 3$, do đó $2m = 2 \Leftrightarrow m = 1$.

Vậy $m = 1; m = -1$ là các giá trị cần tìm.

**Thí dụ 16.** Cho phương trình $x^2 + 4(m - 1)x - 12 = 0\ (*)$, với $m$ là tham số. Tìm tất cả các giá trị của tham số $m$ để phương trình $(*)$ có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn $4|x_1 - 2|\sqrt{4 - mx_2} = (x_1 + x_2 - x_1 x_2 - 8)^2$. *(Đề tuyển sinh 10 Đà Nẵng, 2021 – 2022)*

**Lời giải.** Ta có $\Delta' = 4(m - 1)^2 + 12 > 0, \forall m$. Theo Viète: $x_1 + x_2 = -4(m - 1);\ x_1 x_2 = -12$.

Vì $x_2$ là nghiệm của $(*)$ nên $x_2^2 + 4(m - 1)x_2 - 12 = 0 \Leftrightarrow 4(4 - mx_2) = x_2^2 - 4x_2 + 4 = (x_2 - 2)^2 \Rightarrow 2\sqrt{4 - mx_2} = |x_2 - 2|$.

Khi đó:
$$2|x_1 - 2||x_2 - 2| = [4(1 - m) + 12 - 8]^2 \Leftrightarrow 2|x_1 x_2 - 2(x_1 + x_2) + 4| = (8 - 4m)^2$$
$$\Leftrightarrow 2|-12 - 2 \cdot 4(1 - m) + 4| = 64 - 64m + 16m^2 \Leftrightarrow |m - 2| = (m - 2)^2 \Rightarrow (m - 2)^2[(m - 2)^2 - 1] = 0 \Leftrightarrow m \in \{1; 2; 3\}.$$

## Dạng hệ thức liên quan đến yếu tố hình học

**Thí dụ 17.** Cho phương trình $x^2 - 2(m - 1)x + 2m - 3 = 0$. Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1, x_2$ là độ dài hai cạnh của một hình chữ nhật có đường chéo bằng $\sqrt{10}$.

**Lời giải.** $\Delta' = (m - 2)^2 > 0 \Leftrightarrow m \neq 2$. Theo Viète: $x_1 + x_2 = 2m - 2;\ x_1 x_2 = 2m - 3$. Điều kiện $x_1, x_2 > 0 \Leftrightarrow m > \dfrac{3}{2}$. Đường chéo bằng $\sqrt{10}$ nên:
$$x_1^2 + x_2^2 = 10 \Leftrightarrow (2m - 2)^2 - 2(2m - 3) = 10 \Leftrightarrow 4m^2 - 12m = 0 \Leftrightarrow \left[\begin{array}{l} m = 0 \text{ (loại)} \\ m = 3 \text{ (nhận)}. \end{array}\right.$$
Vậy $m = 3$.

**Thí dụ 18.** Cho phương trình $x^2 - (m - 2)x + m - 3 = 0$. Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1, x_2$ là độ dài hai cạnh của một tam giác vuông cân.

**Lời giải.** $\Delta = (m - 4)^2 > 0 \Leftrightarrow m \neq 4$. Hai nghiệm là $x = 1$ và $x = m - 3$. Điều kiện $x_1, x_2 > 0 \Leftrightarrow m > 3$. Do $x_1 \neq x_2$ nên hai nghiệm không thể cùng là hai cạnh góc vuông:
- TH1: $1^2 + 1^2 = (m - 3)^2 \Leftrightarrow m = 3 + \sqrt{2}$ (nhận), $m = 3 - \sqrt{2}$ (loại).
- TH2: $(m - 3)^2 + (m - 3)^2 = 1^2 \Leftrightarrow m = 3 + \dfrac{1}{\sqrt{2}}$ (nhận), $m = 3 - \dfrac{1}{\sqrt{2}}$ (loại).

Vậy $m = 3 + \dfrac{1}{\sqrt{2}};\ m = \sqrt{2} + 3$.

**Thí dụ 19.** Cho phương trình $x^2 - (m + 5)x + 3m + 6 = 0$. Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1, x_2$ là độ dài hai cạnh góc vuông của một tam giác vuông có độ dài cạnh huyền bằng $5$.

**Lời giải.** $\Delta = (m - 1)^2 > 0 \Leftrightarrow m \neq 1$. Điều kiện $x_1, x_2 > 0 \Leftrightarrow m > -2$. Từ $x_1^2 + x_2^2 = 25 \Leftrightarrow (m + 5)^2 - 2(3m + 6) = 25 \Leftrightarrow m^2 + 4m - 12 = 0 \Leftrightarrow m = 2$ (nhận), $m = -6$ (loại). Vậy $m = 2$.

**Thí dụ 20.** Cho phương trình $x^2 - 2(m - 1)x + m^2 - 3m = 0$. Tìm giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1, x_2$ là chiều dài và chiều rộng của một hình chữ nhật có diện tích bằng $\dfrac{7}{4}$.

**Lời giải.** $\Delta' = m + 1 > 0 \Leftrightarrow m > -1$. Theo Viète: $x_1 + x_2 = 2m - 2;\ x_1 x_2 = m^2 - 3m$. Ta có:
$$\begin{cases} x_1 + x_2 > 0 \\ x_1 x_2 = \dfrac{7}{4} \end{cases} \Leftrightarrow \begin{cases} m > 1 \\ 4m^2 - 12m - 7 = 0 \end{cases} \Leftrightarrow m = \dfrac{7}{2}.$$
Vậy $m = \dfrac{7}{2}$ là giá trị cần tìm.
