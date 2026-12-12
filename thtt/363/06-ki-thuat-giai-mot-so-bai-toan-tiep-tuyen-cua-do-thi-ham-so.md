---
layout: thtt_article
title: "Kĩ thuật giải một số bài toán tiếp tuyến của đồ thị hàm số"
slug: "06-ki-thuat-giai-mot-so-bai-toan-tiep-tuyen-cua-do-thi-ham-so"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Dương Đức Lâm (SV lớp K51 XD9, ĐHXD Hà Nội)"
issue: 363
month: "09"
year: 2007
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/363/06-ki-thuat-giai-mot-so-bai-toan-tiep-tuyen-cua-do-thi-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán về sự tiếp xúc — tiêu biểu là bài toán tiếp tuyến — luôn xuất hiện thường xuyên trong các đề thi tuyển sinh Đại học – Cao đẳng. Theo quan điểm hiện hành, điều kiện tiếp xúc của hai đồ thị $(C): y = f(x)$ và $(C'): y = g(x)$ được xác định bởi hệ phương trình đạo hàm:

$$\begin{cases} f(x) = g(x) \\ f'(x) = g'(x) \end{cases} \qquad \text{(I)}$$

Dưới đây là một số kĩ thuật biến đổi giúp khử ẩn $x$ để đưa hệ (I) về phương trình theo hệ số góc $k$ hoặc các hệ số của tiếp tuyến.

### Thí dụ 1

*Cho hàm số $y = \dfrac{x^2 - x + a}{x - 1}$ ($a \ne 0$). Tùy theo $a$, viết các phương trình tiếp tuyến của đồ thị hàm số kẻ từ gốc tọa độ.*

**Lời giải.** Đường thẳng $(d)$ có hệ số góc $k$ đi qua $O(0; 0)$ có phương trình $y = kx$. $(d)$ là tiếp tuyến của đồ thị khi và chỉ khi hệ sau có nghiệm:

$$\begin{cases} x + \dfrac{a}{x - 1} = kx & (1) \\ 1 - \dfrac{a}{(x - 1)^2} = k & (2) \end{cases}$$

Hệ tương đương với:

$$\begin{cases} x - 1 + \dfrac{a}{x - 1} = kx - 1 & (3) \\ x - 1 - \dfrac{a}{x - 1} = k(x - 1) & (4) \end{cases}$$

Trừ theo vế (3) cho (4) ta được $\dfrac{2a}{x - 1} = k - 1 \Leftrightarrow \dfrac{1}{x - 1} = \dfrac{k - 1}{2a}$.

Kết hợp với (2) ta có:

$$\begin{cases} \dfrac{1}{x - 1} = \dfrac{k - 1}{2a} \\ 1 - \dfrac{(k - 1)^2}{4a} = k \end{cases} \Rightarrow \begin{cases} k \ne 1 \\ (k - 1)(k - 1 + 4a) = 0 \end{cases} \Leftrightarrow k = 1 - 4a.$$

Vậy phương trình tiếp tuyến cần tìm là $y = (1 - 4a)x$. $\square$

*Nhận xét.* Bằng phép trừ vế theo vế, ta đưa hệ trực tiếp về phương trình ẩn $k$ mà không cần giải qua $x$.

### Thí dụ 2

*Cho đường cong $(C): y = \dfrac{x^2 - 2x + 2}{x - 1}$. Tìm các điểm trên mặt phẳng tọa độ mà từ đó kẻ được hai tiếp tuyến tới $(C)$ và hai tiếp tuyến này vuông góc với nhau.*

**Lời giải.** Đường thẳng hệ số góc $k$ đi qua $M(a; b)$ có phương trình $y = k(x - a) + b$. Nó là tiếp tuyến của $(C)$ khi và chỉ khi hệ sau có nghiệm:

$$\begin{cases} x - 1 + \dfrac{1}{x - 1} = k(x - a) + b & (1) \\ 1 - \dfrac{1}{(x - 1)^2} = k & (2) \end{cases}$$

Biến đổi tương đương thành:

$$\begin{cases} x - 1 + \dfrac{1}{x - 1} = k(x - a) + b & (3) \\ x - 1 - \dfrac{1}{x - 1} = k(x - 1) & (4) \end{cases}$$

Lấy (3) trừ (4) theo vế thu được $\dfrac{1}{x - 1} = \dfrac{k(1 - a) + b}{2}$. Kết hợp với (2):

$$\begin{cases} k \ne 1 \\ 1 - \left(\dfrac{k(1 - a) + b}{2}\right)^2 = k \end{cases} \Leftrightarrow \begin{cases} k \ne 1 \\ (a - 1)^2 k^2 + 2\big((1 - a)b + 2\big)k + b^2 - 4 = 0. \end{cases}$$

Từ $M$ kẻ được hai tiếp tuyến vuông góc tới $(C)$ khi và chỉ khi hệ có hai nghiệm phân biệt $k_1, k_2$ thỏa mãn $k_1 k_2 = -1$:

$$\Leftrightarrow \begin{cases} a - 1 \ne 0 \\ \dfrac{b^2 - 4}{(a - 1)^2} = -1 \\ (a - 1)^2 + 2\big((1 - a)b + 2\big) + b^2 - 4 \ne 0 \end{cases} \Leftrightarrow \begin{cases} a \ne 1 \\ (a - 1)^2 + b^2 = 4 \\ -a + b + 1 \ne 0. \end{cases}$$

Vậy tập hợp các điểm $M$ là đường tròn tâm $I(1; 0)$, bán kính $2$, bỏ đi bốn giao điểm của đường tròn với các đường thẳng $x = 1$ và $-x + y + 1 = 0$, tức là $A(1; 2)$, $B(1; -2)$, $C(1 + \sqrt{2}; \sqrt{2})$, $D(1 - \sqrt{2}; -\sqrt{2})$. $\square$

### Thí dụ 3

*Tìm tiếp tuyến cố định của họ đường cong $y = \dfrac{(m - 1)x + m}{x - m}$ ($m \ne 0$).*

**Lời giải.** Đường thẳng $y = ax + b$ là tiếp tuyến cố định của họ đường cong khi và chỉ khi hệ sau có nghiệm với mọi $m \ne 0$:

$$\begin{cases} m - 1 + \dfrac{m^2}{x - m} = ax + b & (1) \\ -\dfrac{m^2}{(x - m)^2} = a & (2) \end{cases}$$

Từ (2) suy ra $-\dfrac{m^2}{x - m} = a(x - m)$ (3). Trừ theo vế (1) cho (3) và biến đổi ta được:

$$\frac{1}{x - m} = \frac{m(a - 1) + b + 1}{2m^2} \qquad (4)$$

Kết hợp (2) và (4):

$$a = -\frac{1}{4m^2}\big(m(a - 1) + b + 1\big)^2 \Leftrightarrow (a + 1)^2 m^2 + 2(a - 1)(b + 1)m + (b + 1)^2 = 0.$$

Phương trình nghiệm đúng với mọi $m \ne 0$ khi và chỉ khi

$$\begin{cases} (a + 1)^2 = 0 \\ 2(a - 1)(b + 1) = 0 \\ (b + 1)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} a = -1 \\ b = -1. \end{cases}$$

Vậy họ đồ thị có một tiếp tuyến cố định là $y = -x - 1$. $\square$

### Bài tập tự luyện

- **Bài 1.** Tìm tất cả các điểm trên đường thẳng $y = 7$ mà từ đó kẻ được hai tiếp tuyến hợp với nhau một góc $45^\circ$ tới đồ thị hàm số $y = \dfrac{2x^2 - x + 1}{x - 1}$.
- **Bài 2.** Cho đường cong $(C): y = \dfrac{x^2 - 4}{x + 1}$. Tìm trên trục hoành các điểm mà từ đó vẽ được đúng một tiếp tuyến tới $(C)$.
- **Bài 3.** Cho đường cong $(C): y = \dfrac{x^2 - x + 1}{x - 1}$. Tìm trên trục tung các điểm mà từ đó vẽ được ít nhất một tiếp tuyến tới $(C)$.
- **Bài 4.** Chứng minh rằng họ đường cong $y = \dfrac{(m - 2)x - m^2 + 2m - 4}{x - m}$ luôn tiếp xúc với hai đường thẳng cố định.
