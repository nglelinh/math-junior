---
layout: thtt_article
title: "Bài toán giá trị lớn nhất, giá trị nhỏ nhất liên quan đến đường thẳng $(d): y = ax + b$"
slug: 01-bai-toan-gia-tri-lon-nhat-gia-tri-nho-nhat-lien-quan-den-duong-thang-y-ax-b
section: "Dành cho Trung học Cơ sở"
author: "Trịnh Phong Quang (GV THCS Quảng Lạc, Nho Quan, Ninh Bình)"
issue: 506
month: "08"
year: 2019
magazine_pages: "1–4"
pages: [3, 4, 5, 6]
lang: vi
permalink: /thtt/506/01-bai-toan-gia-tri-lon-nhat-gia-tri-nho-nhat-lien-quan-den-duong-thang-y-ax-b/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

## I. Một số kiến thức cơ bản

1. Trong mặt phẳng tọa độ $Oxy$, khoảng cách giữa $A(x_1; y_1)$ và $B(x_2; y_2)$ là $AB = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$.
2. Hai đường thẳng $(d_1): y = ax + b$ và $(d_2): y = a'x + b'$ ($a, a' \ne 0$) vuông góc nhau $\Leftrightarrow a \cdot a' = -1$.
3. Tam giác $OAB$ vuông tại $O$ ($A, B$ là giao điểm của $(d)$ với hai trục tọa độ), $H$ là chân đường cao kẻ từ $O$ tới $AB$: $\dfrac{1}{OH^2} = \dfrac{1}{OA^2} + \dfrac{1}{OB^2}$.
4. Đường thẳng $(d)$ cắt $Ox, Oy$ tại $A(a; 0), B(0; b)$ ($a, b \ne 0$) có phương trình đoạn chắn $\dfrac{x}{a} + \dfrac{y}{b} = 1$.

## II. Các thí dụ

**Thí dụ 1** *(HSG Toán 9 Hưng Yên 2015–2016)*. *Cho $(d): y = mx + 1 - m$ ($m \ne 0$). Tìm $m$ để khoảng cách từ $O$ đến $(d)$ lớn nhất.*

**Lời giải.** $(d)$ cắt $Ox, Oy$ tại $A\left(\dfrac{m - 1}{m}; 0\right)$, $B(0; 1 - m)$. Nếu $m = 1$ thì $(d)$ qua $O$, khoảng cách bằng $0$. Với $m \ne 1$, ta có

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} = \frac{m^2 + 1}{(m - 1)^2} = 2\left(\frac{1}{m - 1} + \frac{1}{2}\right)^2 + \frac{1}{2} \ge \frac{1}{2} \Rightarrow OH \le \sqrt{2}.$$

Đẳng thức xảy ra khi $m = -1$.

**Thí dụ 2** *(Tuyển sinh lớp 10 TP. Hà Nội 2007–2008)*. *Cho $(d): y = (m - 1)x + 2$. Tìm $m$ để khoảng cách từ $O$ đến $(d)$ lớn nhất.*

**Lời giải.** Xét $m = 1 \Rightarrow y = 2$, khoảng cách bằng $2$. Với $m \ne 1$, hình chiếu $H$ của $O$ trên $(d)$ có $x_H = \dfrac{-2(m - 1)}{(m - 1)^2 + 1}$, $y_H = \dfrac{2}{(m - 1)^2 + 1}$, nên $OH = \dfrac{2}{\sqrt{(m - 1)^2 + 1}} < 2$. Vậy $OH_{\max} = 2$ khi $m = 1$.

**Thí dụ 3** *(HSG Toán 9 Hưng Yên 2016–2017)*. *Lập phương trình $(d): y = ax + b$ ($a \ne 0$) đi qua $A(1; 2)$, cắt $Ox$ tại $B(x_B > 0)$ và $Oy$ tại $C(y_C > 0)$ sao cho $OB + OC$ nhỏ nhất.*

**Lời giải.** $(d): y = ax + 2 - a$ cắt $Ox, Oy$ tại $B\left(\dfrac{a - 2}{a}; 0\right)$ và $C(0; 2 - a)$ với $a < 0$. Ta có

$$OB + OC = \frac{a - 2}{a} + 2 - a = 3 + \frac{-2}{a} + (-a) \ge 3 + 2\sqrt{2}.$$

Dấu bằng xảy ra khi $a = -\sqrt{2}$, khi đó $(d): y = -\sqrt{2}x + 2 + \sqrt{2}$.

**Thí dụ 4.** *Cho $(d): y = (2m - 1)x + m + 1$. Tìm $m$ để khoảng cách từ $O$ đến $(d)$ lớn nhất và tìm giá trị lớn nhất đó.*

**Lời giải.** $(d)$ luôn đi qua điểm cố định $M\left(-\dfrac{1}{2}; \dfrac{3}{2}\right)$. Gọi $H$ là hình chiếu của $O$ lên $(d)$, ta có $OH \le OM = \dfrac{\sqrt{10}}{2}$. Đẳng thức xảy ra $\Leftrightarrow OM \perp (d) \Leftrightarrow -3(2m - 1) = -1 \Leftrightarrow m = \dfrac{2}{3}$.

**Thí dụ 5.** *Cho $(d): (k - 2)x + (k - 1)y = 1$. Tìm $k$ để khoảng cách từ $O$ đến $(d)$ lớn nhất.*

**Lời giải.** Với $k = 1$ hoặc $k = 2$, khoảng cách bằng $1$. Với $k \notin \{1, 2\}$, $OA = \dfrac{1}{|k - 2|}$, $OB = \dfrac{1}{|k - 1|}$, nên

$$OH = \frac{1}{\sqrt{2k^2 - 6k + 5}} = \frac{1}{\sqrt{2\left(k - \frac{3}{2}\right)^2 + \frac{1}{2}}} \le \sqrt{2}.$$

Đẳng thức xảy ra khi $k = \dfrac{3}{2}$.

**Thí dụ 6.** *Cho $(d): mx + (m - 1)y - 2m + 1 = 0$. Tìm $m$ để khoảng cách từ $P(0; 5)$ đến $(d)$ lớn nhất.*

**Lời giải.** $(d)$ luôn qua điểm cố định $A(1; 1)$. Khoảng cách $PH \le PA$, lớn nhất khi $(d) \perp PA$. Vì đường thẳng $PA$ có phương trình $y = -4x + 5$ nên điều kiện vuông góc cho $\dfrac{m}{1 - m}(-4) = -1 \Leftrightarrow m = \dfrac{1}{5}$.

**Thí dụ 7.** *Cho $(d): y = ax + b$ ($a \ne 0$) đi qua $M(1; 2)$, cắt $Ox, Oy$ tại $A, B$ phân biệt sao cho $P = \dfrac{1}{OA^2} + \dfrac{1}{OB^2}$ nhỏ nhất.*

**Lời giải.** $P = \dfrac{1}{OH^2}$ nhỏ nhất $\Leftrightarrow OH$ lớn nhất $\Leftrightarrow H \equiv M \Leftrightarrow (d) \perp OM$. Đường thẳng $OM: y = 2x$, nên $2a = -1 \Leftrightarrow a = -\dfrac{1}{2} \Rightarrow b = \dfrac{5}{2}$.

**Thí dụ 8.** *Cho $M, N$ di động trên $Ox, Oy$ sao cho $MN$ luôn đi qua $I(1; 2)$. Tìm hệ thức liên hệ giữa $m = x_M, n = y_N$ và tìm giá trị nhỏ nhất của $Q = \dfrac{1}{OM^2} + \dfrac{1}{ON^2}$.*

**Lời giải.** Hệ thức là $2m + n = mn \Leftrightarrow \dfrac{1}{m} + \dfrac{2}{n} = 1$. Khi đó $1 = \left(\dfrac{1}{m} + \dfrac{2}{n}\right)^2 = 5\left(\dfrac{1}{m^2} + \dfrac{1}{n^2}\right) - \left(\dfrac{2}{m} - \dfrac{1}{n}\right)^2 \Rightarrow Q \ge \dfrac{1}{5}$. Dấu bằng khi $m = 5, n = 2{,}5$.

**Thí dụ 9.** *Đường thẳng $(d)$ đi qua $M(1; 2)$ cắt tia $Ox, Oy$ tại $A, B$. Viết phương trình $(d)$ khi $OA + OB$ nhỏ nhất.*

**Lời giải.** Phương trình $(d): \dfrac{x}{a} + \dfrac{y}{b} = 1$ ($a, b > 0$) với $\dfrac{1}{a} + \dfrac{2}{b} = 1$. Theo Bunyakovsky: $(a + b)\left(\dfrac{1}{a} + \dfrac{2}{b}\right) \ge (1 + \sqrt{2})^2 = 3 + 2\sqrt{2}$. Dấu bằng khi $a = 1 + \sqrt{2}, b = 2 + \sqrt{2}$, tức $(d): y = -\dfrac{2 + \sqrt{2}}{1 + \sqrt{2}}x + 2 + \sqrt{2}$.

**Thí dụ 10.** *Đường thẳng $(d)$ qua $M(1; 4)$ cắt tia $Ox, Oy$ tại $A, B$. Tìm giá trị nhỏ nhất của diện tích $\triangle OAB$.*

**Lời giải.** $\dfrac{1}{a} + \dfrac{4}{b} = 1 \ge 2\sqrt{\dfrac{4}{ab}} \Rightarrow ab \ge 16 \Rightarrow S = \dfrac{1}{2}ab \ge 8$. Dấu bằng khi $A(2; 0), B(0; 8)$.

**Thí dụ 11.** *Đường thẳng $AB$ ($A \in Ox, B \in Oy$) luôn tiếp xúc với đường tròn $(O; R)$. Xác định tọa độ $A, B$ để $S_{OAB}$ nhỏ nhất.*

**Lời giải.** Với $A(a; 0), B(0; b)$ ($a, b > 0$), ta có $\dfrac{1}{a^2} + \dfrac{1}{b^2} = \dfrac{1}{R^2} \Rightarrow a^2 b^2 = R^2(a^2 + b^2) \ge 2R^2 ab \Rightarrow S_{OAB} = \dfrac{ab}{2} \ge R^2$. Do tính đối xứng có $4$ cặp điểm $(\pm R\sqrt{2}; 0), (0; \pm R\sqrt{2})$.

## III. Bài tập áp dụng

1. Cho $(d): y = (m - 3)x - m + 5$ ($m \ne 3$). Tìm $m$ để khoảng cách từ $O$ đến $(d)$ lớn nhất.
2. Cho $(d): mx + 2(2 - 3m)y + m - 1 = 0$. Tìm $m$ để khoảng cách từ $O$ đến $(d)$ lớn nhất.
3. Cho $(d_1): mx + (m - 1)y - 2m + 1 = 0$ và $(d_2): (1 - m)x + my - 4m + 1 = 0$.
   a) Chứng minh $(d_1)$ và $(d_2)$ luôn cắt nhau tại $I$.
   b) Tìm giá trị lớn nhất của diện tích $\triangle IAB$ với $A, B$ là hai điểm cố định mà $(d_1), (d_2)$ luôn đi qua.
