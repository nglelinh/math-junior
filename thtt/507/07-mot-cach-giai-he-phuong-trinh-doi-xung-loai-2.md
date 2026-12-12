---
layout: thtt_article
title: "Một cách giải hệ phương trình đối xứng loại 2"
slug: 07-mot-cach-giai-he-phuong-trinh-doi-xung-loai-2
section: "Diễn đàn dạy học Toán"
author: "Võ Hữu Hà (GV Trường THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 507
month: "09"
year: 2019
magazine_pages: "28–31"
pages: [32, 33, 34, 35]
lang: vi
permalink: /thtt/507/07-mot-cach-giai-he-phuong-trinh-doi-xung-loai-2/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Mục Diễn đàn dạy học Toán">
</figure>

Hệ phương trình đối xứng được khai thác nhiều trong các đề thi đại học, cao đẳng và đề thi học sinh giỏi các cấp. Phương pháp giải hệ phương trình đối xứng loại 2 được trình bày như là thuật toán quen thuộc. Thuật toán được trình bày như sau: Trừ theo vế các phương trình, quy về phương trình tích rồi xét hai hệ độc lập; trường hợp $x = y$ được giải tương đối dễ dàng, tuy nhiên trường hợp còn lại là khá phức tạp, hầu hết các đề thi ra dưới dạng trường hợp 2 vô nghiệm.

Trong quá trình giảng dạy và nghiên cứu về hệ phương trình dạng này chúng tôi thấy điều thú vị là các hệ phương trình đối xứng loại 2 đều quy về được hệ phương trình đối xứng loại 1, qua đây chúng ta có thể giải quyết được trường hợp 2 của hệ một cách dễ dàng và hiệu quả, xin trao đổi cùng quý độc giả. Nội dung bài viết được trình bày thông qua các thí dụ và bài tập tự luyện.

## I. Kiến thức cơ bản

1) Cho hệ phương trình $\begin{cases} f(x, y) = 0 \\ g(x, y) = 0 \end{cases} \quad (*)$.
   - Hệ phương trình $(*)$ được gọi là hệ phương trình đối xứng loại 1 nếu $\begin{cases} f(x, y) = f(y, x) \\ g(x, y) = g(y, x). \end{cases}$
   - Hệ phương trình $(*)$ được gọi là hệ phương trình đối xứng loại 2 nếu $f(x, y) = g(y, x)$.

2) Cho hai số thực $x, y \in D$ có tổng bằng $S$ và tích bằng $P$. Khi đó $S^2 \ge 4P$ và $x, y$ là hai nghiệm thuộc $D$ của phương trình $X^2 - SX + P = 0$.

## II. Nội dung

**Bài toán xuất phát.** *Giải hệ phương trình*

$$\begin{cases} 3y = \dfrac{y^2 + 2}{x^2} & (1) \\ 3x = \dfrac{x^2 + 2}{y^2} & (2). \end{cases}$$

*(Trích đề thi Đại học khối B năm 2003)*

**Lời giải.** ĐK: $x \neq 0,\; y \neq 0$. Khi đó hệ đã cho tương đương với

$$\begin{cases} 3x^2y = y^2 + 2 \\ 3xy^2 = x^2 + 2 \end{cases} \Leftrightarrow \begin{cases} (x - y)(3xy + x + y) = 0 \\ 3xy^2 = x^2 + 2. \end{cases}$$

- *Trường hợp 1:* $\begin{cases} x = y \\ 3xy^2 = x^2 + 2 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1. \end{cases}$
- *Trường hợp 2:* $\begin{cases} 3xy + x + y = 0 \\ 3xy^2 = x^2 + 2 \end{cases}$ vô nghiệm, vì từ (1) và (2) suy ra $x > 0,\; y > 0$.

Đây là đáp án của Bộ Giáo dục và Đào tạo, là lời giải hay, độc đáo và có tính nhạy cảm trong nhận xét $x > 0,\; y > 0$ và chỉ giải được khi trường hợp 2 của hệ vô nghiệm. Từ lời giải bài toán và quá trình suy nghĩ chúng tôi đưa ra cách giải khác và mở rộng bài toán như sau.

**Thí dụ 1.** *Giải hệ phương trình*

$$\begin{cases} 3y = \dfrac{x^2 + 2}{x^2} & (1) \\ 3x = \dfrac{y^2 + 2}{y^2} & (2). \end{cases}$$

*Nhận xét.* Ta thấy đối với hệ này phương pháp trên không còn giải được nữa và bài toán có thể giải như sau.

**Lời giải.** ĐK: $x > 0,\; y > 0$. Quy đồng mẫu số, cộng và trừ theo vế các phương trình, ta có

$$\begin{cases} (x - y)(3xy - x - y) = 0 \\ 3xy(x + y) = x^2 + y^2 + 4, \end{cases}$$

khi đó hệ tương đương với

$$\begin{cases} x - y = 0 \\ 3xy(x + y) = x^2 + y^2 + 4 \end{cases} \quad \text{hoặc} \quad \begin{cases} 3xy - x - y = 0 \\ 3xy(x + y) = x^2 + y^2 + 4. \end{cases}$$

- Hệ $\begin{cases} x - y = 0 \\ 3xy(x + y) = x^2 + y^2 + 4 \end{cases} \Leftrightarrow \begin{cases} x = y \\ 3x^3 - x^2 - 2 = 0 \end{cases} \Leftrightarrow x = y = 1$.
- Xét hệ $\begin{cases} 3xy - x - y = 0 \\ 3xy(x + y) = x^2 + y^2 + 4. \end{cases}$ Đặt $S = x + y,\; P = xy,\; S^2 \ge 4P$, hệ PT trở thành

$$\begin{cases} S = 3P \\ 3PS = S^2 - 2P + 4 \end{cases} \Leftrightarrow \begin{cases} P = 2 \\ S = 6, \end{cases}$$

khi đó $x, y$ là hai nghiệm phương trình $X^2 - 6X + 2 = 0 \Leftrightarrow \begin{cases} x = 3 - \sqrt{7} \\ y = 3 + \sqrt{7} \end{cases}$ hoặc $\begin{cases} x = 3 + \sqrt{7} \\ y = 3 - \sqrt{7}. \end{cases}$

*Nhận xét.* Qua đây ta thấy các hệ phương trình đối xứng loại 2 có thể đưa về hệ đối xứng loại 1 và có lẽ đây là cách giải tối ưu cho hệ phương trình đối xứng loại 2. Các thí dụ sau đây minh họa cụ thể hơn.

**Thí dụ 2.** *Giải hệ phương trình:*

$$\begin{cases} x^3 = 2y^2 + 4xy + x \\ y^3 = 2x^2 + 4xy + y. \end{cases}$$

**Lời giải.** Cộng và trừ theo vế các phương trình, ta có

$$\begin{cases} (x - y)(x^2 + y^2 + xy + 2x + 2y - 1) = 0 \\ x^3 + y^3 = 2(x^2 + y^2) + 8xy + x + y. \end{cases}$$

- Hệ PT $\begin{cases} x = y \\ x^3 + y^3 = 2(x^2 + y^2) + 8xy + x + y \end{cases} \Leftrightarrow \begin{cases} x = y \\ x^3 - 6x^2 - x = 0 \end{cases}$ nên hệ có các nghiệm là $(0; 0),\; (3 + \sqrt{10}; 3 + \sqrt{10}),\; (3 - \sqrt{10}; 3 - \sqrt{10})$.
- Xét hệ $\begin{cases} x^2 + y^2 + xy + 2x + 2y - 1 = 0 \\ x^3 + y^3 = 2(x^2 + y^2) + 8xy + x + y. \end{cases}$ Đặt $S = x + y,\; P = xy,\; S^2 \ge 4P$, hệ này trở thành

$$\begin{cases} S^2 + 2S - P - 1 = 0 \\ S^3 - 2S^2 - 3SP - S - 4P = 0. \end{cases}$$

Giải ra ta có $\begin{cases} S = -1 \\ P = -2 \end{cases}$ hoặc $\begin{cases} S = \dfrac{-5 + \sqrt{33}}{2} \\ P = \dfrac{17 - 3\sqrt{33}}{2} \end{cases}$ hoặc $\begin{cases} S = \dfrac{-5 - \sqrt{33}}{2} \\ P = \dfrac{17 + 3\sqrt{33}}{2}. \end{cases}$
  - Với $S = -1,\; P = -2$, hệ có nghiệm $(1; -2),\; (-2; 1)$.
  - Với $S = \dfrac{-5 + \sqrt{33}}{2},\; P = \dfrac{17 - 3\sqrt{33}}{2}$, hệ có nghiệm $\left(\dfrac{-5 + \sqrt{33}}{4} + \sqrt{\dfrac{7\sqrt{33} - 39}{8}};\; \dfrac{-5 + \sqrt{33}}{4} - \sqrt{\dfrac{7\sqrt{33} - 39}{8}}\right)$ và hoán vị.
  - Hệ thứ ba vô nghiệm vì $S^2 < 4P$.

**Thí dụ 3.** *Tìm $m$ để hệ phương trình $\begin{cases} 2x^2y = y^2 + m \\ 2y^2x = x^2 + m \end{cases}$ có nghiệm duy nhất.*

**Lời giải.** Trừ và cộng theo vế các phương trình, ta có:

$$\begin{cases} (x - y)(2xy + x + y) = 0 \\ 2xy(x + y) = x^2 + y^2 + 2m. \end{cases}$$

Khi đó hệ đã cho tương đương với:

$$\text{(I)}\; \begin{cases} x = y \\ 2xy(x + y) = x^2 + y^2 + 2m \end{cases} \quad \text{hoặc} \quad \text{(II)}\; \begin{cases} 2xy + x + y = 0 \\ 2xy(x + y) = x^2 + y^2 + 2m. \end{cases}$$

- *Trường hợp 1:* Hệ (I) $\Leftrightarrow \begin{cases} x = y \\ m = 2x^3 - x^2. \end{cases}$ Khảo sát hàm số $f(x) = 2x^3 - x^2$ ta thấy:
  - $m > 0$ hoặc $m < -\dfrac{1}{27}$ thì hệ (I) có nghiệm duy nhất.
  - $m = 0$ hoặc $m = -\dfrac{1}{27}$ thì hệ (I) có 2 nghiệm (1 nghiệm kép và 1 nghiệm đơn).
  - $-\dfrac{1}{27} < m < 0$ thì hệ (I) có 3 nghiệm phân biệt.
- *Trường hợp 2:* Đặt $S = x + y,\; P = xy,\; S^2 \ge 4P$, từ hệ (II) $\Rightarrow \begin{cases} S = -2P,\; S \le -2 \text{ hoặc } S \ge 0 \\ 2SP = S^2 - 2P + 2m \end{cases} \Leftrightarrow \begin{cases} S = -2P,\; S \le -2 \text{ hoặc } S \ge 0 \\ m = -S^2 - \dfrac{S}{2}. \end{cases}$
  Hệ có nghiệm duy nhất khi và chỉ khi phương trình $m = -S^2 - \dfrac{S}{2}$ vô nghiệm hoặc có tất cả các nghiệm $S \in (-2; 0)$. Lập bảng biến thiên tìm được $m > 0$.

Kết hợp hai trường hợp trên suy ra $m > 0$ thỏa mãn bài toán.

**Thí dụ 4.** *Biện luận số nghiệm của HPT*

$$\begin{cases} 2x^2 = y + 5x + \dfrac{m}{y} \\ 2y^2 = x + 5y + \dfrac{m}{x} \end{cases} \qquad \text{(I)}.$$

**Lời giải.** ĐK: $x \neq 0,\; y \neq 0$. Khi đó hệ đã cho tương đương với $\begin{cases} 2x^2y = y^2 + 5xy + m \\ 2y^2x = x^2 + 5xy + m \end{cases}$ (II).

Trừ theo vế các phương trình của hệ ta được $(x - y)(2xy + x + y) = 0$.

- *Trường hợp 1:* $x = y \Rightarrow 2x^3 - 6x^2 = m$. Lập bảng biến thiên $f(x) = 2x^3 - 6x^2$, suy ra: $m > 0$ hoặc $m < -8$ hệ có một nghiệm; $m = 0$ hệ có một nghiệm (vì $xy \neq 0$); $m = -8$ hệ có hai nghiệm (1 nghiệm đơn, 1 nghiệm kép); $-8 < m < 0$ hệ có ba nghiệm.
- *Trường hợp 2:* $2xy = -x - y$, cộng theo vế các phương trình của hệ suy ra hệ phương trình (III): $\begin{cases} 2xy = -x - y \\ 2xy(x + y) = x^2 + y^2 + 10xy + 2m. \end{cases}$
  Đặt $S = x + y,\; P = xy,\; S^2 \ge 4P$, hệ (III) trở thành $\begin{cases} 2P = -S;\; S \le -2 \text{ hoặc } S \ge 0 \\ -S^2 + 2S = m \quad (*). \end{cases}$
  Lập bảng biến thiên $g(S) = -S^2 + 2S$ suy ra:
  - $m > 1$: (III) vô nghiệm.
  - $m = 1$: $(*)$ có nghiệm kép $S = 1 \Rightarrow$ (III) có 2 nghiệm kép.
  - $0 < m < 1$: $(*)$ có 2 nghiệm $0 < S_{1,2} < 2 \Rightarrow$ (III) có 4 nghiệm.
  - $m = 0$: $(*)$ có 2 nghiệm $S_1 = 0 \Rightarrow P_1 = 0$ (loại vì $xy \neq 0$), $S_2 = 2 \Rightarrow$ (III) có 2 nghiệm đơn.
  - $-8 < m < 0$: $(*)$ có 1 nghiệm $S > 2 \Rightarrow$ (III) có 2 nghiệm.
  - $m = -8$: $(*)$ có 2 nghiệm $S_1 = -2,\; S_2 = 4 \Rightarrow$ (III) có 3 nghiệm (1 nghiệm kép, 2 nghiệm đơn).
  - $m < -8$: $(*)$ có 2 nghiệm $S_1 < -2,\; S_2 > 4 \Rightarrow$ (III) có 4 nghiệm.

| Giá trị của $m$ | Số nghiệm hệ (I) |
|---|---|
| $m > 1$ | Một nghiệm |
| $m = 1$ | Ba nghiệm (1 nghiệm đơn, 2 nghiệm kép) |
| $0 < m < 1$ | Năm nghiệm |
| $m = 0$ | Ba nghiệm (2 nghiệm đơn $(a; b)$, 1 nghiệm đơn $(a; a)$) |
| $-8 < m < 0$ | Năm nghiệm |
| $m = -8$ | Bốn nghiệm (2 nghiệm đơn, 2 nghiệm kép) |
| $m < -8$ | Năm nghiệm |

## III. Bài tập tự luyện

**1.** Giải các hệ phương trình:
1) $\begin{cases} x^3 = 3y^2 + 8x \\ y^3 = 3x^2 + 8y \end{cases}$
2) $\begin{cases} x^3 = 3x^2y + 4x - 6 \\ y^3 = 3xy^2 + 4y - 6 \end{cases}$
3) $\begin{cases} xy^2 - x^2 = 1 - y \\ x^2y - y^2 = 1 - x. \end{cases}$

**2.**
1) Tìm $m$ để hệ phương trình $\begin{cases} y^2 = x^3 - 4x^2 + mx \\ x^2 = y^3 - 4y^2 + my \end{cases}$ có 2 nghiệm phân biệt.
2) Tìm $m$ để hệ phương trình $\begin{cases} x^3 - 3x^2y + my = (m + 1)x \\ y^3 - 3xy^2 + mx = (m + 1)y \end{cases}$ có 2 nghiệm phân biệt.

**3.** Giải và biện luận hệ phương trình $\begin{cases} x^2y = 3y^2 + 8x + m \\ xy^2 = 3x^2 + 8y + m. \end{cases}$

---

> **Đính chính.** Trên TH&TT số 506, tháng 8 năm 2019, trang 30 ở bảng thành tích của Đội tuyển Toán Việt Nam có ghi em *Nguyễn Thuận Hưng* đoạt Huy chương Bạc. Xin sửa lại thành Huy chương Vàng. Thành thật xin lỗi em *Nguyễn Thuận Hưng* và bạn đọc. — *TH & TT*
