---
layout: thtt_article
title: "Khai thác định nghĩa hàm số tuần hoàn"
slug: "06-khai-thac-dinh-nghia-ham-so-tuan-hoan"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Việt Hải"
issue: 271
month: "01"
year: 2000
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/271/06-khai-thac-dinh-nghia-ham-so-tuan-hoan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Trong sách giáo khoa Đại số và Giải tích lớp 11 có nêu định nghĩa hàm số tuần hoàn (HSTH) như sau:

*Hàm số $f(x)$ trên tập xác định $D \subset \mathbb{R}$ (hoặc viết $D_f$) được gọi là tuần hoàn (trên $D$) nếu tồn tại một số $T \ne 0$ sao cho với mọi $x \in D$ ta có:*
- *a) $x + T \in D$ và $x - T \in D$*
- *b) $f(x + T) = f(x)$*

*Số dương $T$ thỏa mãn điều kiện trên gọi là chu kì của hàm số tuần hoàn $f(x)$.*

Sau đó trong SGK chỉ ra rằng các hàm số lượng giác $\sin x, \cos x, \operatorname{tg} x, \operatorname{cotg} x$ là các HSTH có chu kì tương ứng là $2\pi, 2\pi, \pi, \pi$. Ở phần bài tập học sinh được biết thêm một số dạng HSTH đều là hàm số lượng giác. Vì các ví dụ về HSTH còn ít nên đa số học sinh rất lúng túng khi giải bài tập về chúng. Trong bài này xin nêu thêm một số ví dụ và các tính chất đơn giản của HSTH suy ra ngay từ định nghĩa để học sinh có quan niệm rõ ràng hơn về HSTH.

## I. Các tính chất cơ bản

*(Bạn đọc tự suy ra từ định nghĩa)*

1. Giả sử $f(x)$ là HSTH. Nếu $x_0 \in D$ thì $x_0 + nT \in D$ với mọi $n \in \mathbb{Z}$. Nếu $x \notin D$ thì $x_0 + nT \notin D$ với mọi $n \in \mathbb{Z}$.

2. Nếu $f(x)$ là HSTH mà $f(x_0) = a$ thì tồn tại vô số giá trị $x_0 + nT$ ($n \in \mathbb{Z}$) để $f(x_0 + nT) = a$. Từ đó: nếu HSTH $f(x)$ có chu kì $T$ mà bị chặn (nghĩa là $|f(x)| \le c$ trong đó $c$ là hằng số) với mọi $x \in D$ và thỏa mãn $a \le x \le a + T$ thì $f(x)$ bị chặn trên tập xác định $D$.

3. Nếu các số dương $T_1, T_2$ là chu kì của HSTH $f(x)$ trên tập $D$ thì các số dương $mT_1,\; nT_2,\; mT_1 + nT_2$ (với $m, n \in \mathbb{Z}\setminus\{0\}$) đều là chu kì của $f(x)$ trên tập $D$.

4. Nếu HSTH $f(x)$ có chu kì nhỏ nhất $T_0$ thì $T_0$ gọi là chu kì cơ sở (CKCS) của $f(x)$. Lúc đó với $T$ là chu kì nào đó của $f(x)$ ta có $T = nT_0$ với $n$ là số nguyên dương.

   - **a) Ví dụ về HSTH có chu kì cơ sở:**
     - Các hàm số $\sin x, \cos x$ có CKCS là $T_0 = 2\pi$, các hàm số $\operatorname{tg} x, \operatorname{cotg} x, |\sin x|, |\cos x|$ có CKCS là $T_0 = \pi$.
     - Hàm số $y = x - [x]$ ($[x]$ là phần nguyên của $x$) có CKCS là $T_0 = 1$.
   - **b) Ví dụ về HSTH không có chu kì cơ sở:**
     - Hàm số $f(x) = 2$ là tuần hoàn với chu kì là số $T$ dương bất kì.
     - Hàm số $f(x) = \begin{cases} 1 & \text{nếu } x \text{ hữu tỉ} \\ 0 & \text{nếu } x \text{ vô tỉ} \end{cases}$ là tuần hoàn với chu kì là số hữu tỉ $T$ dương bất kì.

5. Giả sử hai HSTH $f(x), g(x)$ xác định trên cùng một tập $D_f = D_g$, có chu kì tương ứng là $T_1, T_2$. Nếu $\dfrac{T_1}{T_2} \in \mathbb{Q}$ (tập số hữu tỉ) thì các hàm số $f(x) + g(x),\; f(x) - g(x),\; f(x)\cdot g(x)$ cũng là HSTH với chu kì là $T = mT_1 = nT_2$ ($m, n$ là các số nguyên dương).

## II. Các bài tập áp dụng

Trong các bài tập sau yêu cầu xét xem mỗi hàm số có tuần hoàn không và nếu có thì tìm chu kì của nó. Nếu biết sử dụng các tính chất trên thì có lời giải khá đơn giản.

- **BT1.** $f(x) = \log_2 \cos\dfrac{2\pi x}{\sqrt{3}}$.
  *ĐS:* Xét $D_f$. HSTH, CKCS $T_0 = \sqrt{3}$.

- **BT2.** $f(x) = \sin(\sqrt{x})^2$.
  *Hướng dẫn:* Nếu là HSTH thì $\exists n > 0,\; T > 0$ để $1 - nT \notin D_f$. Sử dụng tính chất 1.

- **BT3.** $f(x) = \dfrac{10x^2 - x + 1}{x^2 + x + 1}$.
  *Hướng dẫn:* Chọn $a$ để phương trình $f(x) = a$ có 2 nghiệm. Sử dụng tính chất 2.

- **BT4.** $f(x) = \cos^2 x + \cos^2(1 + x) - 2\cos 1 \cdot \cos x \cdot \cos(1 + x) - \dfrac{1}{2}$.
  *Hướng dẫn:* Biến đổi tương đương về dạng $f(x) = \dfrac{-\cos 2}{2}$ (hằng số).

- **BT5.** $f(x) = 2^{\frac{1}{x(1+x)}}$.
  *ĐS:* Không là HSTH vì chỉ có hữu hạn $x_0 \notin D_f$.

- **BT6.** $f(x) = x^2\cdot \cos x$.
  *Hướng dẫn:* Nếu $f(x)$ có chu kì $T$ thì tồn tại hằng số $c > 0$ để $|x^2\cos x| \le c$ với mọi $x$ thuộc $[a;\; a + T]$. Chọn $x_0 = (2 + 2c)\pi$ thì $|f(x_0)| = \pi^2(2 + 2c)^2 > c$ *(bản in ghi $\pi^2(c + 2c)^2 > c$)*. Sử dụng tính chất 2.

- **BT7.** $f(x) = x - [x] + \operatorname{arctg} x$, trong đó $[x]$ là phần nguyên của $x$.
  *Giải.* Giả sử $f(x)$ là HSTH có chu kì $T$ thì $f(x + T) = f(x)$ với mọi $x \in \mathbb{R}$, từ đó:
  - lấy $x = 0$ có $T - [T] + \operatorname{arctg} T = 0 \quad (1)$
  - lấy $x = -T$ có $-T - [-T] - \operatorname{arctg} T = 0 \quad (2)$

  Từ (1) và (2) suy ra $[T] + [-T] = 0 \implies T \in \mathbb{Z}$, thay vào (1) rút ra $T = 0$. Vậy $f(x)$ không là HSTH.

## III. Các bài toán

- **BT1.** Mỗi hàm số sau có là HSTH không và nếu có thì tìm chu kì, chu kì cơ sở của nó:
  - a) $f(x) = \cos 3\pi x + \sin 2\pi x$
  - b) $f(x) = \sin\dfrac{3x}{2} - \cos\dfrac{x}{3}$

- **BT2.** Cho hàm số $f(x) = a\sin ux + b\cos vx$ xác định trên tập số thực, trong đó $a, b, u, v$ là các hằng số thực khác $0$. Chứng minh rằng $f(x)$ là HSTH khi và chỉ khi $\dfrac{u}{v}$ là số hữu tỉ. *(Thi HS giỏi THPT toàn quốc bảng B năm học 1996–1997. Xem THVTT số 248 (2/1998)).*

- **BT3.** Chứng minh rằng nếu đồ thị hàm số $f(x)$ ($x \in \mathbb{R}$) có $2$ trục đối xứng $x = a$ và $x = b$ với $a \ne b$ thì $f(x)$ là HSTH.
  *Hướng dẫn:* Đồ thị $f(x)$ đối xứng qua trục $x = a \iff f(x) = f(2a - x) \iff f(a + x) = f(a - x)$ với mọi $x \in \mathbb{R}$. Xem THVTT bài T6/260 (6/1999).

- **BT4.** Chứng minh rằng nếu đồ thị hàm số $f(x)$ ($x \in \mathbb{R}$) có tâm đối xứng $E(a, b)$ và có trục đối xứng $x = c$ với $a \ne c$ thì $f(x)$ là HSTH.
  *Hướng dẫn:* Đồ thị $f(x)$ đối xứng qua tâm $E(a, b) \iff f(x) + f(2a - x) = 2b \iff f(a + x) + f(a - x) = 2b$ với mọi $x \in \mathbb{R}$.

- **BT5.** Chứng minh rằng nếu đồ thị hàm số $f(x)$ ($x \in \mathbb{R}$) có $2$ tâm đối xứng phân biệt thì $f(x)$ biểu diễn được thành tổng của một HSTH và một hàm số tuyến tính.
