---
layout: thtt_article
title: "Sử dụng phương pháp hàm số để giải phương trình, bất phương trình mũ và lôgarit chứa hai ẩn"
slug: "05-phuong-phap-ham-so-giai-pt-bpt-mu-logarit-hai-an"
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Nguyễn Công Chuẩn (GV THPT chuyên, Đại học Vinh, Nghệ An)"
issue: 563
month: 5
year: 2024
magazine_pages: "16–22"
pages: "16–22"
lang: vi
permalink: /thtt/563/05-phuong-phap-ham-so-giai-pt-bpt-mu-logarit-hai-an/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Trong kì thi Tốt nghiệp THPT Quốc gia và thi học sinh giỏi tỉnh những năm gần đây thường xuất hiện các câu phân loại rơi vào dạng toán liên quan đến phương trình, bất phương trình mũ và lôgarit chứa hai biến. Xuất phát từ thực tiễn dạy học tôi thấy các em thường lúng túng và gặp nhiều khó khăn khi giải dạng toán này. Để giúp các em ôn tập và chuẩn bị tốt cho kì thi sắp đến gần, bài viết này xin giới thiệu một số kĩ năng sử dụng phương pháp hàm số để giải dạng toán này.

### 1. Xem một biến là tham số, biến còn lại là ẩn

**Thí dụ 1** *(Đề TN THPT, năm 2023, mã đề 106)*. *Gọi $S$ là tập hợp các giá trị nguyên của $y$ sao cho ứng với mỗi $y$, tồn tại duy nhất một giá trị $x \in \left[\dfrac{3}{2}; \dfrac{9}{2}\right]$ thỏa mãn*
$$\log_2(x^3 - 6x^2 + 9x + y) = \log_3(-x^2 + 6x).$$
*Số phần tử của $S$ là:*
- A. $3$ · B. $1$ · C. $7$ *(Đáp án đúng)* · D. $8$.

**Lời giải.** Phương trình đã cho tương đương với
$$x^3 - 6x^2 + 9x + y = 2^{\log_3(-x^2 + 6x)} \Leftrightarrow y = 2^{\log_3(-x^2 + 6x)} - x^3 + 6x^2 - 9x \quad (1).$$
Bài toán quy về tìm các giá trị nguyên của $y$ để phương trình (1) có một nghiệm duy nhất $x \in \left[\dfrac{3}{2}; \dfrac{9}{2}\right]$.

Xét hàm $f(x) = 2^{\log_3(-x^2 + 6x)} - x^3 + 6x^2 - 9x$ trên $\left[\dfrac{3}{2}; \dfrac{9}{2}\right]$. Ta có:
$$f'(x) = \frac{(-2x + 6)2^{\log_3(-x^2 + 6x)}\ln 2}{(-x^2 + 6x)\ln 3} - 3x^2 + 12x - 9 = -(x - 3)\left[\frac{2 \cdot 2^{\log_3(-x^2 + 6x)}\ln 2}{(-x^2 + 6x)\ln 3} + 3(x - 1)\right].$$
Ta có nhận xét: $\dfrac{2 \cdot 2^{\log_3(-x^2 + 6x)}\ln 2}{(-x^2 + 6x)\ln 3} + 3(x - 1) > 0, \forall x \in \left[\dfrac{3}{2}; \dfrac{9}{2}\right]$. Do đó $f'(x) = 0 \Leftrightarrow x = 3$.

Bảng biến thiên trên $\left[\dfrac{3}{2}; \dfrac{9}{2}\right]$: $f'(x) > 0$ trên $\left(\dfrac{3}{2}; 3\right)$, $f'(3) = 0$, $f'(x) < 0$ trên $\left(3; \dfrac{9}{2}\right)$; $f\left(\dfrac{3}{2}\right) \approx -0{,}04$, $f(3) = 4$, $f\left(\dfrac{9}{2}\right) \approx -6{,}8$.

Từ bảng biến thiên kết hợp với $y \in \mathbb{Z}$, ta được điều kiện cần tìm là:
$$\left[\begin{array}{l} y = 4 \\ y \in \{-6, -5, -4, -3, -2, -1\} \end{array}\right.$$
Vậy số phần tử của tập $S$ là $7$. Chọn **C**.

**Thí dụ 2** *(Đề thi thử TN THPT, liên trường THPT Nghệ An, 2023)*. *Có bao nhiêu bộ số $(x; y)$ trong đó $x \in \mathbb{N}^*, y \in \mathbb{R}$ và thỏa mãn điều kiện $\ln(2 + 3x + 4y) = 7x + 4y - 2023$?*
- A. $2023$ · B. $1011$ *(Đáp án đúng)* · C. $1012$ · D. $2024$.

**Lời giải.** Điều kiện: $2 + 3x + 4y > 0 \Leftrightarrow y > \dfrac{-3x - 2}{4}$.

Phương trình đã cho tương đương với $\ln(2 + 3x + 4y) - 7x - 4y + 2023 = 0$ (2).

Bài toán quy về tìm $x \in \mathbb{N}^*$ để phương trình (2) có nghiệm $y \in \left(\dfrac{-3x - 2}{4}; +\infty\right)$. Xét hàm $f(y) = \ln(2 + 3x + 4y) - 7x - 4y + 2023$ trên $\left(\dfrac{-3x - 2}{4}; +\infty\right)$. Ta có:
$$f'(y) = \frac{4}{4y + 3x + 2} - 4 = \frac{4(-1 - 3x - 4y)}{4y + 3x + 2}; \qquad f'(y) = 0 \Leftrightarrow y = \frac{-3x - 1}{4}.$$
Từ bảng biến thiên, $f(y)$ đạt cực đại tại $y = \dfrac{-3x - 1}{4}$ với $f_{\max} = 2024 - 4x$, và tiến tới $-\infty$ khi $y \to \left(\dfrac{-3x - 2}{4}\right)^+$ và $y \to +\infty$.

Phương trình (2) có nghiệm $y \in \left(\dfrac{-3x - 2}{4}; +\infty\right)$ khi $2024 - 4x \ge 0 \Leftrightarrow x \le 506$. Do $x \in \mathbb{N}^*$ nên $1 \le x \le 506$. Khi $x = 506$ ta có $1$ cặp $(x; y)$. Khi $1 \le x \le 505$ ta có $2 \cdot 505 = 1010$ cặp $(x; y)$.

Vậy ta tìm được $1011$ cặp $(x; y)$ thỏa mãn yêu cầu bài toán. Chọn **B**.

**Thí dụ 3** *(Đề chọn HSG lớp 12, Sở GD&ĐT Hà Tĩnh, năm học 2023–2024)*. *Tìm tất cả các số nguyên $x$, sao cho ứng với mỗi $x$ có không quá $2$ số nguyên $y$ thỏa mãn:*
$$2^{x^2 - 5y + 19} + 4^{-x - y + 8} \ge 2048 \quad \text{và} \quad x + y > 0.$$

**Lời giải.** Vì $x + y > 0 \Leftrightarrow y > -x$ nên $y \in (-x; +\infty)$. Bất phương trình tương đương với
$$2^{x^2 - 5y + 19} + 4^{-x - y + 8} - 2048 \ge 0 \quad (3).$$
Xét hàm $f(y) = 2^{x^2 - 5y + 19} + 4^{-x - y + 8} - 2048$ trên $(-x; +\infty)$. Ta có:
$$f'(y) = -5 \cdot 2^{x^2 - 5y + 19}\ln 2 - 4^{-x - y + 8}\ln 4 < 0, \quad \forall y \in (-x; +\infty).$$
Suy ra hàm số $f(y)$ nghịch biến trên $(-x; +\infty)$. Ta nhận thấy:
$$f(-x + 1) = 2^{x^2 + 5x + 14} + 4^7 - 2048 > 0, \ \forall x \in \mathbb{R}; \qquad f(-x + 2) = 2^{x^2 + 5x + 9} + 4^6 - 2048 > 0, \ \forall x \in \mathbb{R}.$$
Có nghĩa $-x + 1, -x + 2$ là hai nghiệm của bất phương trình. Do đó để bất phương trình đã cho có không quá $2$ nghiệm nguyên $y$ thì điều kiện là:
$$f(-x + 3) = 2^{x^2 + 5x + 4} + 4^5 - 2048 < 0 \Leftrightarrow 2^{x^2 + 5x + 4} < 1024 = 2^{10}$$
$$\Leftrightarrow x^2 + 5x + 4 < 10 \Leftrightarrow x^2 + 5x - 6 < 0 \Leftrightarrow -6 < x < 1 \Leftrightarrow x \in \{-5; -4; -3; -2; -1; 0\} \quad (\text{vì } x \in \mathbb{Z}).$$
Vậy các số giá trị nguyên $x$ cần tìm là: $x \in \{-5; -4; -3; -2; -1; 0\}$.

**Thí dụ 4** *(Đề TN THPT, năm 2020, mã đề 104)*. *Có bao nhiêu số nguyên $x$ sao cho ứng với mỗi $x$ có không quá $255$ số nguyên $y$ thỏa mãn $\log_3(x^2 + y) \ge \log_2(x + y)$?*
- A. $80$ · B. $70$ · C. $157$ · D. $158$ *(Đáp án đúng)*.

**Lời giải.** Điều kiện: $\begin{cases} x^2 + y > 0 \\ x + y > 0 \end{cases} \Leftrightarrow \begin{cases} y > -x^2 \\ y > -x \end{cases} \Leftrightarrow y > -x$ (vì $x \in \mathbb{Z}$ nên $-x \ge -x^2$).

Bất phương trình tương đương với $\log_2(x + y) - \log_3(x^2 + y) \le 0$ (3).

Xét hàm $f(y) = \log_2(x + y) - \log_3(x^2 + y)$ trên $(-x; +\infty)$. Ta có:
$$f'(y) = \frac{1}{(x + y)\ln 2} - \frac{1}{(x^2 + y)\ln 3}.$$
Vì $\begin{cases} 0 < \ln 2 < \ln 3 \\ 0 < x + y \le x^2 + y \end{cases} \Rightarrow f'(y) > 0, \forall y \in (-x; +\infty)$. Suy ra hàm số $f(y)$ đồng biến trên $(-x; +\infty)$.

Ta nhận thấy $f(-x + 1) = -\log_3(x^2 - x + 1) \le 0$, có nghĩa là $-x + 1$ là một nghiệm của bất phương trình (3). Do đó để bất phương trình đã cho có không quá $255$ nghiệm nguyên thì điều kiện là:
$$f(-x + 256) = \log_2(256) - \log_3(x^2 - x + 256) > 0 \Leftrightarrow \log_3(x^2 - x + 256) < 8$$
$$\Leftrightarrow x^2 - x - 6305 < 0 \Leftrightarrow -78 \le x \le 79 \quad (\text{vì } x \in \mathbb{Z}).$$
Vậy số giá trị nguyên $x$ cần tìm là $158$. Chọn **D**.

**Thí dụ 5** *(Đề thi thử TN THPT, Sở GD&ĐT Bình Phước, lần 1, năm 2023)*. *Có bao nhiêu số nguyên $x \in (0; 2025)$ sao cho ứng với mỗi $x$, tồn tại ít nhất $10$ số nguyên $y \in (-3; 10)$ thỏa mãn $3^x 2^y + 6560 \le 3^{2x^2 + y}$?*
- A. $2021$ · B. $2022$ *(Đáp án đúng)* · C. $2023$ · D. $2024$.

**Lời giải.** Bất phương trình đã cho tương đương với $3^x\left(\dfrac{2}{3}\right)^y + \dfrac{6560}{3^y} - 3^{2x^2} \le 0$.

Xét hàm $f(y) = 3^x\left(\dfrac{2}{3}\right)^y + \dfrac{6560}{3^y} - 3^{2x^2}$ trên khoảng $(-3; 10)$. Ta có:
$$f'(y) = 3^x\left(\frac{2}{3}\right)^y \ln\frac{2}{3} - \frac{6560\ln 3}{3^y} < 0, \quad \forall y \in (-3; 10).$$
Suy ra hàm số $f(y)$ nghịch biến trên $(-3; 10)$. Để tồn tại ít nhất $10$ số nguyên $y \in (-3; 10)$ thỏa mãn bất phương trình $f(y) \le 0$ thì:
$$f(0) \le 0 \Leftrightarrow 3^{2x^2} - 3^x - 6560 \ge 0 \quad (4).$$
Xét hàm $g(x) = 3^{2x^2} - 3^x - 6560$ trên $[1; +\infty)$. Ta có $g'(x) = 4x \cdot 3^{2x^2}\ln 3 - 3^x\ln 3 = 3^x\ln 3\left(4x \cdot 3^{2x^2 - x} - 1\right) > 0, \forall x \ge 1$. Do đó hàm số $g(x)$ đồng biến trên $[1; +\infty)$. Hơn nữa $g(2) < 0, g(3) > 0$ nên tập hợp các số nguyên $x \in (0; 2025)$ thỏa mãn (4) là $\{3; 4; 5; \dots; 2024\}$.

Vậy có $2022$ số nguyên $x$ thỏa mãn yêu cầu bài toán. Chọn **B**.

### 2. Đặt ẩn phụ quy về khảo sát hàm một biến

**Thí dụ 6** *(Đề minh họa năm 2023)*. *Có bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn*
$$\log_3(x^2 + y^2 + x) + \log_2(x^2 + y^2) \le \log_3 x + \log_2(x^2 + y^2 + 24x)?$$
- A. $89$ · B. $48$ *(Đáp án đúng)* · C. $90$ · D. $49$.

**Lời giải.** Điều kiện: $x \ge 1$. Bất phương trình đã cho tương đương với:
$$\log_3(x^2 + y^2 + x) - \log_3 x \le \log_2(x^2 + y^2 + 24x) - \log_2(x^2 + y^2)$$
$$\Leftrightarrow \log_3\left(1 + \frac{x^2 + y^2}{x}\right) \le \log_2\left(1 + \frac{24x}{x^2 + y^2}\right).$$
Đặt $t = \dfrac{x^2 + y^2}{x}$ ($t > 0$). Bất phương trình trở thành $\log_3(1 + t) - \log_2\left(1 + \dfrac{24}{t}\right) \le 0$ (5).

Xét hàm số $f(t) = \log_3(1 + t) - \log_2\left(1 + \dfrac{24}{t}\right)$ trên $(0; +\infty)$. Bất phương trình (5) có dạng $f(t) \le f(8)$ (6). Ta có:
$$f'(t) = \frac{1}{(1 + t)\ln 3} + \frac{24}{(t^2 + 24t)\ln 2} > 0, \quad \forall t > 0.$$
Suy ra hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Do đó $(6) \Leftrightarrow t \le 8$. Trở về cách đặt ta được:
$$x^2 + y^2 \le 8x \Leftrightarrow (x - 4)^2 + y^2 \le 16 \quad (7).$$
Từ (7) suy ra $0 \le x \le 8$. Kết hợp với điều kiện ta được $1 \le x \le 8$:
- Với $x \in \{1; 7\}$: $y^2 \le 7 \Rightarrow y \in \{-2; -1; 0; 1; 2\}$ ($10$ cặp).
- Với $x \in \{2; 6\}$: $y^2 \le 12 \Rightarrow y \in \{-3; -2; -1; 0; 1; 2; 3\}$ ($14$ cặp).
- Với $x \in \{3; 5\}$: $y^2 \le 15 \Rightarrow y \in \{-3; -2; -1; 0; 1; 2; 3\}$ ($14$ cặp).
- Với $x = 4$: $y^2 \le 16 \Rightarrow y \in \{-4; -3; -2; -1; 0; 1; 2; 3; 4\}$ ($9$ cặp).
- Với $x = 8$: $y^2 \le 0 \Rightarrow y = 0$ ($1$ cặp).

Vậy có tất cả $48$ cặp số nguyên $(x; y)$ thỏa mãn đề bài. Chọn **B**.

**Thí dụ 7** *(Đề thi thử TN THPT, Sở GD&ĐT Ninh Bình lần 2, năm 2023)*. *Xét các số thực dương $a, b$ thỏa mãn $\log_2(a + b) = \log_3(a^2 + b^2)$. Khi đó $a^3 + b^3$ có thể nhận nhiều nhất bao nhiêu giá trị nguyên?*
- A. $36$ · B. $35$ · C. $37$ *(Đáp án đúng)* · D. $38$.

**Lời giải.** Đặt $\log_2(a + b) = \log_3(a^2 + b^2) = x \Rightarrow \begin{cases} a + b = 2^x \\ a^2 + b^2 = 3^x \end{cases}$.

Ta có $(a + b)^2 \le 2(a^2 + b^2) \Rightarrow 4^x \le 2 \cdot 3^x \Leftrightarrow \left(\dfrac{4}{3}\right)^x \le 2 \Leftrightarrow x \le \log_{4/3} 2$;
$$ab = \frac{(a + b)^2 - (a^2 + b^2)}{2} = \frac{1}{2}(4^x - 3^x);$$
$$a^3 + b^3 = (a + b)^3 - 3ab(a + b) = 8^x - 3 \cdot \frac{1}{2}(4^x - 3^x)2^x = -\frac{1}{2}\cdot 8^x + \frac{3}{2}\cdot 6^x.$$
Xét hàm $f(x) = -\dfrac{1}{2}\cdot 8^x + \dfrac{3}{2}\cdot 6^x$ trên khoảng $(-\infty; \log_{4/3} 2]$, ta có:
$$f'(x) = -\frac{1}{2}\cdot 8^x\ln 8 + \frac{3}{2}\cdot 6^x\ln 6; \qquad f'(x) = 0 \Leftrightarrow \left(\frac{4}{3}\right)^x = \frac{3\ln 6}{\ln 8} = \frac{\ln 6}{\ln 2} \Leftrightarrow x = \log_{4/3}\left(\frac{\ln 6}{\ln 2}\right) > \log_{4/3} 2.$$
Vậy $f(x)$ đồng biến trên $(-\infty; \log_{4/3} 2]$, suy ra $0 < f(x) \le f(\log_{4/3} 2) \approx 37{,}48$. Do đó $a^3 + b^3$ có thể nhận nhiều nhất $37$ giá trị nguyên. Chọn **C**.

### 3. Biến đổi về hàm đặc trưng

Đi theo phương pháp này ta tiến hành qua các bước sau:
- Biến đổi phương trình (bất phương trình) về dạng $f(u) = f(v)$ ($f(u) \ge f(v)$) với $u, v \in (a; b)$.
- Chứng minh hàm số $y = f(t)$ đồng biến (nghịch biến) trên khoảng $(a; b)$.
Suy ra $u = v$ ($u \ge v$ hoặc $u \le v$). Từ giả thiết này ta sẽ đưa bài toán về dạng quen thuộc để giải.

**Thí dụ 8** *(Đề thi thử TN THPT, Sở GD&ĐT Bắc Ninh, lần 1, năm 2023)*. *Có bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn*
$$\log_2 \frac{1 + x^2 + y^2}{x - 2y} \le 4^{x - 2y} - 2 \cdot 2^{x^2 + y^2} + 1?$$
- A. $6$ · B. $13$ *(Đáp án đúng)* · C. $21$ · D. $9$.

**Lời giải.** Điều kiện: $x - 2y > 0$. Bất phương trình đã cho tương đương với:
$$\log_2(1 + x^2 + y^2) + 2^{1 + x^2 + y^2} \le \log_2(2x - 4y) + 2^{2x - 4y} \quad (8).$$
Xét hàm số $f(t) = \log_2 t + 2^t$ trên $(0; +\infty)$. Bất phương trình (8) có dạng $f(x^2 + y^2 + 1) \le f(2x - 4y)$ (9).

Ta có $f'(t) = \dfrac{1}{t\ln 2} + 2^t\ln 2 > 0, \forall t > 0$. Suy ra hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Do đó:
$$(9) \Leftrightarrow 1 + x^2 + y^2 \le 2x - 4y \Leftrightarrow (x - 1)^2 + (y + 2)^2 \le 4 \quad (10).$$
Từ (10) suy ra $(x - 1)^2 \le 4 \Leftrightarrow -1 \le x \le 3$. Mà $x \in \mathbb{Z}$ nên $x \in \{-1; 0; 1; 2; 3\}$:
- $x = -1$: $(y + 2)^2 \le 0 \Leftrightarrow y = -2$ ($1$ cặp).
- $x = 0$: $(y + 2)^2 \le 3 \Rightarrow y \in \{-3; -2; -1\}$ ($3$ cặp).
- $x = 1$: $(y + 2)^2 \le 4 \Rightarrow y \in \{-4; -3; -2; -1; 0\}$ ($5$ cặp).
- $x = 2$: $(y + 2)^2 \le 3 \Rightarrow y \in \{-3; -2; -1\}$ ($3$ cặp).
- $x = 3$: $(y + 2)^2 \le 0 \Leftrightarrow y = -2$ ($1$ cặp).

Vậy có tất cả $13$ cặp số nguyên $(x; y)$ thỏa mãn đề bài. Chọn **B**.

**Thí dụ 9** *(Đề thi KSCL khối 12, Sở GD&ĐT Nghệ An, năm 2023)*. *Có bao nhiêu số nguyên dương $x$ sao cho tồn tại số thực dương $y$ thỏa mãn $x + y\log_2(x + 3y) \le 8$ và $27^y(1 + \log_3 x) \ge 1$?*
- A. $8$ · B. $16$ · C. $9$ · D. $7$ *(Đáp án đúng)*.

**Lời giải.** Ta có: $x + y\log_2(x + 3y) \le 8 \Leftrightarrow \dfrac{x}{y} + \log_2\left[y\left(\dfrac{x}{y} + 3\right)\right] \le \dfrac{8}{y}$
$$\Leftrightarrow \frac{x}{y} + \log_2 y + \log_2\left(\frac{x}{y} + 3\right) \le \frac{8}{y} \Leftrightarrow \frac{x}{y} + 3 + \log_2\left(\frac{x}{y} + 3\right) \le \frac{8}{y} + \log_2 \frac{8}{y} \quad (11).$$
Xét hàm số $f(t) = t + \log_2 t$ trên $(0; +\infty)$. Ta có $f'(t) = 1 + \dfrac{1}{t\ln 2} > 0, \forall t > 0$, suy ra $f(t)$ đồng biến trên $(0; +\infty)$. Do đó:
$$(11) \Leftrightarrow \frac{x}{y} + 3 \le \frac{8}{y} \Leftrightarrow x + 3y \le 8 \quad (12).$$
Vì $x \in \mathbb{N}^*, y > 0$ nên từ (12) ta được $x \in \{1; 2; 3; 4; 5; 6; 7\}$. Với $y > 0, x \in \{1; 2; 3; 4; 5; 6; 7\}$ dễ thấy $27^y(1 + \log_3 x) \ge 1$ luôn đúng. Vậy có $7$ giá trị nguyên $x$ thỏa mãn bài toán. Chọn **D**.

**Chú ý.** Ngoài cách giải trên ta có thể xét trực tiếp hàm $f(y) = x + y\log_2(x + 3y) - 8$ trên $(0; +\infty)$ với $f'(y) = \log_2(x + 3y) + \dfrac{3y}{(x + 3y)\ln 2} > 0, \forall y > 0$ (vì $x \ge 1$). Do $f$ đồng biến, bất phương trình $f(y) \le 0$ có nghiệm $y > 0$ khi $f(0^+) = x - 8 < 0 \Leftrightarrow x < 8$. Ta cũng thu được kết quả như trên.

### 4. Đánh giá và kết hợp với phương pháp hàm số

**Thí dụ 10** *(Đề thi thử TN THPT, Cụm liên trường Đắk Lắk, năm 2023)*. *Có bao nhiêu số nguyên dương $x$ sao cho tồn tại số thực $y$ lớn hơn $1$ thỏa mãn*
$$(xy^2 + x - 2y - 1)\log y = \log \frac{2y - x + 3}{x}?$$
- A. $2$ *(Đáp án đúng)* · B. Vô số · C. $3$ · D. $1$.

**Lời giải.** Điều kiện: $2y - x + 3 > 0$. Ta đưa phương trình đã cho về dạng:
$$(2y - x + 3)\log y + \log(2y - x + 3) = xy^2\log y + \log(xy^2) \quad (13).$$
Vì $y > 1$ nên $\log y > 0$. Do đó nếu $2y - x + 3 > xy^2$ thì $\text{VT}(13) > \text{VP}(13)$; nếu $2y - x + 3 < xy^2$ thì $\text{VT}(13) < \text{VP}(13)$. Vì vậy (13) chỉ xảy ra khi:
$$2y - x + 3 = xy^2 \Leftrightarrow x = \frac{2y + 3}{y^2 + 1} \quad (14).$$
Xét hàm $f(y) = \dfrac{2y + 3}{y^2 + 1}$ trên $(1; +\infty)$. Ta có $f'(y) = \dfrac{-2y^2 - 6y + 2}{(y^2 + 1)^2} < 0, \forall y > 1$. Hàm số nghịch biến từ $f(1) = \dfrac{5}{2}$ về $0$. Vậy (14) có nghiệm $y > 1$ khi $0 < x < \dfrac{5}{2}$. Có $2$ giá trị nguyên dương $x$ là $1, 2$. Chọn **A**.

**Thí dụ 11** *(Đề thi thử TN THPT, Trường THPT chuyên KHTN, ĐHQG Hà Nội, lần 2, năm 2023)*. *Có bao nhiêu số nguyên $x$ sao cho ứng với mỗi $x$ tồn tại $y \in [2; 8]$ thỏa mãn $(y - x)\log_2(x + y) = y + x^2$ (15)?*
- A. $5$ *(Đáp án đúng)* · B. $8$ · C. $4$ · D. $7$.

**Lời giải.** Điều kiện: $x + y > 0$. Vì $y \in [2; 8] \Rightarrow y + x^2 \ge 2 \Rightarrow \text{VP}(15) > 0$ nên $\text{VT}(15) = (y - x)\log_2(x + y) > 0$. Xét các trường hợp:
- **TH1:** $\begin{cases} \log_2(x + y) < 0 \\ y - x < 0 \end{cases} \Rightarrow \begin{cases} 0 < x + y < 1 \\ x > y \end{cases} \Rightarrow 2y < 1 \Rightarrow y < \dfrac{1}{2}$ (loại vì $y \in [2; 8]$).
- **TH2:** $\begin{cases} 1 > \log_2(x + y) > 0 \\ y - x > 0 \end{cases} \Rightarrow \begin{cases} 2 > x + y > 1 \\ y > x \end{cases} \Rightarrow x < 1$. Mà $x \in \mathbb{Z}$ nên $x \in \{\dots; -3; -2; -1; 0\} \Rightarrow x^2 + x \ge 0 \Rightarrow \text{VT}(15) < y - x \le y + x^2 = \text{VP}(15)$ (loại).
- **TH3:** $\begin{cases} \log_2(x + y) \ge 1 \\ y - x > 0 \end{cases} \Rightarrow \begin{cases} x + y \ge 2 \\ y - x > 0 \end{cases}$.

Xét hàm $f(y) = (y - x)\log_2(x + y) - y - x^2$ với $y \in [2; 8]$. Ta có:
$$f'(y) = \log_2(x + y) + \frac{y - x}{(x + y)\ln 2} - 1 > 0 \quad (\text{vì } x + y \ge 2, y - x > 0).$$
Suy ra $f(y)$ đồng biến trên $[2; 8]$. Điều kiện để phương trình $f(y) = 0$ có nghiệm là:
$$\begin{cases} f(2) \le 0 \\ f(8) \ge 0 \end{cases} \Leftrightarrow \begin{cases} (2 - x)\log_2(x + 2) - 2 - x^2 \le 0 \\ (8 - x)\log_2(x + 8) - 8 - x^2 \ge 0 \end{cases} \quad (16).$$
Điều kiện $x > -2$. Vì $y - x > 0$ và $y \in [2; 8] \Rightarrow -2 < x < 8 \Rightarrow x \in \{-1; 0; 1; 2; 3; 4; 5; 6; 7\}$. Thay các giá trị này vào (16) ta nhận được các giá trị $x$ thỏa mãn là $-1, 0, 1, 2, 3$. Vậy có $5$ giá trị nguyên $x$. Chọn **A**.

### BÀI TẬP TƯƠNG TỰ

- **Bài 1** *(Đề TN THPT, năm 2021, mã đề 102)*. Có bao nhiêu số nguyên $y$ sao cho tồn tại $x \in \left(\dfrac{1}{3}; 4\right)$ thỏa mãn $27^{3x^2 + xy} = (1 + xy)27^{12x}$?
  - A. $14$ · B. $27$ · C. $12$ · D. $15$.
- **Bài 2** *(Đề minh họa 2021)*. Có bao nhiêu số nguyên $a$ với $a \ge 2$ sao cho tồn tại số thực $x$ thỏa mãn $\left(a^{\log x} + 2\right)^{\log a} = x - 2$?
  - A. $8$ · B. $9$ · C. $1$ · D. Vô số.
- **Bài 3** *(Đề TN THPT, năm 2023, mã đề 102)*. Gọi $S$ là tập hợp các giá trị nguyên của $y$ sao cho ứng với mỗi $y$, tồn tại duy nhất một giá trị $x \in \left[\dfrac{5}{2}; \dfrac{11}{2}\right]$ thỏa mãn $\log_2(x^3 - 9x^2 + 24x + y) = \log_3(-x^2 + 8x - 7)$. Số phần tử của $S$ là:
  - A. $8$ · B. $7$ · C. $3$ · D. $1$.
- **Bài 4** *(Đề thi thử TN THPT, Sở GD&ĐT Hà Nội, lần 1, năm 2023)*. Có bao nhiêu cặp số nguyên dương $(x; y)$ thỏa mãn điều kiện $x \le 2023$ và $3(9^y + 2y) \le x + \log_3(x + 1)^3 - 2$?
  - A. $3870$ · B. $4046$ · C. $2023$ · D. $3780$.
- **Bài 5** *(Đề thi thử TN THPT, Trường THPT chuyên Hùng Vương, Gia Lai, năm 2023)*. Có bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn $\log_3(x^2 + y^2 + 7x + 14y)^2 + \log_2(x^2 + y^2) \le \log_2(x^2 + y^2 + 30x + 60y) + 2\log_3(x + 2y)$?
  - A. $11$ · B. $13$ · C. $10$ · D. $12$.
- **Bài 6** *(Đề thi thử TN THPT, Sở GD&ĐT Kon Tum, năm 2023)*. Có bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn $\log_2\left(\dfrac{5x + 4y}{x^2 + y^2 + xy + 3}\right) + 4(x + y) = (x + y - 1)^2 + (x - 2)^2 + (y - 1)^2$?
  - A. $3$ · B. $8$ · C. $6$ · D. $4$.
- **Bài 7** *(Đề thi thử TN THPT, Cụm liên trường Hà Nội, năm 2023)*. Có bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn $\log_5(10x + 5) = 25^y - 2(x - y)$, với $1 \le x \le 2023$?
  - A. $0$ · B. $2$ · C. $1$ · D. $2023$.
- **Bài 8** *(Đề thi thử TN THPT, Trường THPT chuyên Biên Hòa, Hà Nam, năm 2023)*. Có tất cả bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn bất phương trình $(x + 2y)\big[\log_2(x^2 + y^2) - \log_2(x + 2y) - 2y + x\big] < 6x + y(12 - 5y)$?
  - A. $61$ · B. $62$ · C. $64$ · D. $65$.
- **Bài 9** *(Đề thi thử TN THPT, Sở GD&ĐT Quảng Bình, năm 2023)*. Có bao nhiêu cặp số nguyên dương $(x; y)$ sao cho ứng với mỗi giá trị nguyên dương của $y$ có không quá $15$ giá trị nguyên dương của $x$ thỏa mãn $\log_5(3x^2 + xy + 36y^2) + \log_3(x^2 + 12y^2) < \log_5(xy) + \log_3(x^2 + 16xy + 12y^2) + 1$?
  - A. $40$ · B. $36$ · C. $21$ · D. $33$.
