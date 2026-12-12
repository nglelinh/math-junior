---
layout: thtt_article
title: "Bài toán liên quan đến phương trình bậc hai một ẩn có chứa tham số mà biểu thức nghiệm có dấu giá trị tuyệt đối"
slug: "01-phuong-trinh-bac-hai-chua-tham-so-gia-tri-tuyet-doi"
section: "Dành cho Trung học cơ sở"
author: "Trịnh Phong Quang (GV THCS Quảng Phú Lộc, Nho Quan, Ninh Bình)"
issue: 524
month: 2
year: 2021
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/524/01-phuong-trinh-bac-hai-chua-tham-so-gia-tri-tuyet-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Với Kỳ thi HSG Toán lớp 9, Kỳ thi tuyển sinh vào lớp 10 THPT, và Kỳ thi tuyển sinh vào lớp 10 THPT chuyên, ta thường gặp các bài toán liên quan đến phương trình bậc hai một ẩn có chứa tham số mà bài toán liên quan đến các biểu thức của ẩn nằm trong dấu giá trị tuyệt đối. Việc giải quyết các bài toán dạng này không khó khăn nếu chúng ta nắm chắc kiến thức về giá trị tuyệt đối và một số kiến thức liên quan cùng với những kỹ năng cơ bản. Sau đây là các thí dụ minh họa:

**Thí dụ 1.** *Giả sử phương trình $2x^2 - 4ax - 1 = 0$ có hai nghiệm $x_1; x_2$. Tính giá trị của biểu thức $T = |x_1 - x_2|$.*

**Lời giải.** Vì $a$ và $c$ trái dấu nên phương trình luôn có $2$ nghiệm phân biệt $x_1, x_2$.

Theo định lí Viète ta có:
$$\begin{cases} x_1 + x_2 = 2a \\ x_1 x_2 = -\dfrac{1}{2} \end{cases}$$
và
$$T^2 = (x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1 x_2 = 4a^2 - 4\left(-\frac{1}{2}\right) = 4a^2 + 2 > 0 \Rightarrow T = \sqrt{4a^2 + 2}.$$

**Thí dụ 2.** *Cho phương trình*
$$x^2 + (4m + 1)x + 2(m - 4) = 0 \quad (1)$$
*($x$ là ẩn số, $m$ là tham số).*

*Chứng minh rằng phương trình $(1)$ luôn có hai nghiệm phân biệt với mọi $m$. Gọi $x_1, x_2$ là hai nghiệm của $(1)$. Tìm $m$ để $|x_1 - x_2| = 17$.*

**Lời giải.** Ta có:
$$\Delta = (4m + 1)^2 - 8(m - 4) = 16m^2 + 8m + 1 - 8m + 32 = 16m^2 + 33.$$

Vì $\Delta = 16m^2 + 33 > 0,\ \forall m \in \mathbb{R}$ nên phương trình $(1)$ luôn có hai nghiệm phân biệt với mọi $m$.

Phương trình $(1)$ luôn có $2$ nghiệm phân biệt với $\forall m$ nên theo định lý Viète ta có:
$$\begin{cases} x_1 + x_2 = -(4m + 1) \\ x_1 x_2 = 2(m - 4). \end{cases}$$

Theo yêu cầu bài toán:
$$|x_1 - x_2| = 17 \Leftrightarrow (x_1 - x_2)^2 = 289 \Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 = 289$$
$$\Leftrightarrow (4m + 1)^2 - 8(m - 4) = 289 \Leftrightarrow 16m^2 + 33 = 289 \Leftrightarrow 16m^2 = 256 \Leftrightarrow m = \pm 4.$$

Vậy $m = \pm 4$ là các giá trị cần tìm.

**Thí dụ 3.** *Cho phương trình*
$$x^2 - (2m + 1)x - 3 = 0 \quad (m \text{ là tham số}).$$
*Chứng minh rằng phương trình đã cho luôn có hai nghiệm phân biệt $x_1, x_2$ với mọi $m$. Tìm các giá trị của $m$ sao cho $|x_1| - |x_2| = 5$ và $x_1 < x_2$.*

*(Trích Đề thi tuyển sinh vào lớp 10 tỉnh Hải Dương năm học 2019–2020)*

**Lời giải.** Vì $a = 1,\ c = -3 \Rightarrow ac < 0 \Rightarrow$ phương trình luôn có hai nghiệm phân biệt $x_1, x_2$ với mọi $m$. Áp dụng hệ thức Viète, ta có:
$$\begin{cases} x_1 + x_2 = 2m + 1 & (1) \\ x_1 x_2 = -3 & (2) \end{cases}$$

Từ $(2) \Rightarrow x_1$ và $x_2$ trái dấu, mà $x_1 < x_2 \Rightarrow x_1 < 0 < x_2 \Rightarrow |x_1| = -x_1;\ |x_2| = x_2$.

Do đó:
$$|x_1| - |x_2| = 5 \Leftrightarrow -x_1 - x_2 = 5 \Leftrightarrow x_1 + x_2 = -5 \quad (3).$$

Từ $(1)$ và $(3) \Rightarrow 2m + 1 = -5 \Leftrightarrow m = -3$.

Vậy $m = -3$ là giá trị cần tìm.

*Chú ý.* Nếu bình phương $2$ vế của đẳng thức $|x_1| - |x_2| = 5$ để tìm $m$ thì phải thử lại.

**Thí dụ 4.** *Cho phương trình*
$$x^2 + 2(m - 2)x - m^2 - 5 = 0 \quad (\text{với } m \text{ là tham số}).$$
*Tìm tất cả các giá trị của tham số $m$ để phương trình có hai nghiệm phân biệt $x_1, x_2$ (giả sử $x_1 < x_2$) thoả mãn $|x_1| - |x_2 + 1| = 5$.*

*(Trích Đề thi tuyển sinh vào lớp 10 tỉnh Nam Định năm học 2019–2020)*

**Lời giải.** Ta có $ac = -m^2 - 5 < 0,\ \forall m$, nên phương trình có hai nghiệm trái dấu.

Mà $x_1 < x_2$ nên $x_1 < 0 < x_2 \Rightarrow |x_1| = -x_1;\ |x_2 + 1| = x_2 + 1$.

Do đó:
$$|x_1| - |x_2 + 1| = 5 \Leftrightarrow -x_1 - x_2 - 1 = 5 \Leftrightarrow x_1 + x_2 = -6.$$

Lại có: $x_1 + x_2 = -2(m - 2)$ (theo hệ thức Viète) $\Rightarrow -2(m - 2) = -6 \Leftrightarrow m = 5$.

Vậy $m = 5$ là giá trị cần tìm.

**Thí dụ 5.** *Cho Parabol $(P): y = x^2$ và đường thẳng $(d): y = -2ax - 4a$, với $a$ là tham số. Tìm tất cả các giá trị của $a$ để đường thẳng $d$ cắt parabol $(P)$ tại hai điểm phân biệt có hoành độ $x_1; x_2$ thoả mãn $|x_1| + |x_2| = 3$.*

*(Trích Đề thi tuyển sinh vào lớp 10 trường ĐHSP Hà Nội năm học 2017–2018)*

**Lời giải.** Phương trình hoành độ giao điểm của $(P)$ và $(d)$ là:
$$x^2 = -2ax - 4a \Leftrightarrow x^2 + 2ax + 4a = 0 \quad (1).$$

Đường thẳng $d$ cắt parabol $(P)$ tại hai điểm phân biệt khi phương trình $(1)$ có hai nghiệm phân biệt
$$\Leftrightarrow \Delta' > 0 \Leftrightarrow a^2 - 4a > 0 \Leftrightarrow \left[\begin{array}{l} a < 0 \\ a > 4. \end{array}\right.$$

Theo định lí Viète ta có:
$$\begin{cases} x_1 + x_2 = -2a \\ x_1 x_2 = 4a. \end{cases}$$

Từ $|x_1| + |x_2| = 3 \Leftrightarrow (|x_1| + |x_2|)^2 = 9 \Leftrightarrow x_1^2 + x_2^2 + 2|x_1 x_2| = 9$
$$\Leftrightarrow (x_1 + x_2)^2 - 2x_1 x_2 + 2|x_1 x_2| = 9 \Leftrightarrow 4a^2 - 8a + 8|a| = 9 \quad (2).$$

- Nếu $a > 4$ thì $(2)$ trở thành $4a^2 = 9 \Leftrightarrow \left[\begin{array}{l} a = \dfrac{3}{2}\ (\text{loại}) \\ a = -\dfrac{3}{2}\ (\text{loại}). \end{array}\right.$
- Nếu $a < 0$ thì $(2)$ trở thành $4a^2 - 16a - 9 = 0 \Leftrightarrow \left[\begin{array}{l} a = -\dfrac{1}{2}\ (\text{thoả mãn}) \\ a = \dfrac{9}{2}\ (\text{loại}). \end{array}\right.$

Vậy $a = -\dfrac{1}{2}$ là giá trị cần tìm.

**Thí dụ 6.** *Cho Parabol $(P): y = -x^2$ và đường thẳng $(d): y = 2mx - 1$, với $m$ là tham số.*

*Chứng minh rằng với mỗi giá trị của $m$, $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A$ và $B$. Gọi $y_1, y_2$ là tung độ của hai điểm $A$ và $B$. Tìm $m$ sao cho $|y_1^2 - y_2^2| = 3\sqrt{5}$.*

*(Trích Đề thi tuyển sinh vào lớp 10 trường ĐHSP Hà Nội năm học 2016–2017)*

**Lời giải.** Phương trình hoành độ giao điểm của $(P)$ và $(d)$ là:
$$-x^2 = 2mx - 1 \Leftrightarrow x^2 + 2mx - 1 = 0 \quad (1).$$

Ta có $\Delta' = m^2 + 1 > 0$ với mọi $m$ nên phương trình $(1)$ luôn có hai nghiệm phân biệt $x_1; x_2$ với mọi $m$ hay $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A(x_1; y_1),\ B(x_2; y_2)$ với mọi $m$.

Khi đó theo hệ thức Viète ta có:
$$\begin{cases} x_1 + x_2 = -2m \\ x_1 x_2 = -1. \end{cases}$$

Ta có: $y_1 = -x_1^2;\ y_2 = -x_2^2$ (nên $y_1^2 = x_1^4;\ y_2^2 = x_2^4$). Do đó:
$$|y_1^2 - y_2^2| = 3\sqrt{5} \Leftrightarrow |x_1^4 - x_2^4| = 3\sqrt{5} \Leftrightarrow (x_1^2 - x_2^2)^2 (x_1^2 + x_2^2)^2 = 45$$
$$\Leftrightarrow (x_1^2 + x_2^2)^2 \left[(x_1^2 + x_2^2)^2 - 4x_1^2 x_2^2\right] = 45.$$

Đặt $t = x_1^2 + x_2^2 > 0$. Vì $x_1 x_2 = -1$ nên $4x_1^2 x_2^2 = 4$, suy ra $t^2(t^2 - 4) = 45 \Leftrightarrow t^4 - 4t^2 - 45 = 0 \Leftrightarrow t^2 = 9$ (do $t^2 > 0$), tức là:
$$(x_1^2 + x_2^2)^2 = 9 \Leftrightarrow x_1^2 + x_2^2 = 3 \Leftrightarrow (x_1 + x_2)^2 - 2x_1 x_2 = 3 \Rightarrow 4m^2 + 2 = 3 \Leftrightarrow m = \pm \frac{1}{2}.$$

Vậy $m = \pm \dfrac{1}{2}$ là các giá trị cần tìm.

**Thí dụ 7.** *Cho phương trình*
$$x^2 + 2(5 - m)x + 4 + m^2 = 0.$$
*Tìm $m$ để phương trình đã cho có hai nghiệm phân biệt $x_1, x_2$ thoả mãn $\dfrac{1}{|x_1|} + \dfrac{1}{|x_2|} = \dfrac{5}{2}$.*

**Lời giải.** Phương trình đã cho có hai nghiệm phân biệt khi và chỉ khi
$$\Delta' = (5 - m)^2 - (4 + m^2) > 0 \Leftrightarrow 21 - 10m > 0 \Leftrightarrow m < \frac{21}{10}.$$

Theo định lí Viète, ta có: $x_1 + x_2 = 2(m - 5)$ và $x_1 x_2 = m^2 + 4$.

Vì $x_1 x_2 = m^2 + 4 > 0$ nên $x_1$ và $x_2$ khác $0$ và cùng dấu. Do đó:
$$\frac{1}{|x_1|} + \frac{1}{|x_2|} = \frac{5}{2} \Leftrightarrow \left|\frac{1}{x_1} + \frac{1}{x_2}\right| = \frac{5}{2} \Leftrightarrow 2|x_1 + x_2| = 5|x_1 x_2|.$$

Suy ra $2|2(m - 5)| = 5(m^2 + 4) \Leftrightarrow 4|m - 5| = 5(m^2 + 4)$
$$\Leftrightarrow \begin{cases} m - 5 \ge 0 \\ 4(m - 5) = 5(m^2 + 4) \end{cases} (*) \quad \text{hoặc} \quad \begin{cases} m - 5 < 0 \\ -4(m - 5) = 5(m^2 + 4) \end{cases} (**).$$

- Ta có $(*) \Leftrightarrow \begin{cases} m \ge 5 \\ 5m^2 - 4m + 40 = 0 \end{cases}$ (vô nghiệm).
- Ta có $(**) \Leftrightarrow \begin{cases} m < 5 \\ 5m^2 + 4m = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} m = 0 \\ m = -\dfrac{4}{5} \end{array}\right.$ (thoả mãn điều kiện $m < \dfrac{21}{10}$).

Vậy $m = 0;\ m = -\dfrac{4}{5}$ là các giá trị cần tìm.

**Thí dụ 8.** *Cho phương trình*
$$x^2 - 3x - m^2 + 1 = 0 \quad (x \text{ là ẩn}, m \text{ là tham số}).$$
*Tìm $m$ để phương trình có hai nghiệm phân biệt $x_1; x_2$ thoả mãn điều kiện $|x_1| + 2|x_2| = 3$.*

**Lời giải.**

*Cách 1.* Ta có $\Delta = 4m^2 + 5 > 0$ với mọi $m$, nên phương trình đã cho luôn có hai nghiệm phân biệt với mọi $m$.

Áp dụng hệ thức Viète ta có:
$$\begin{cases} x_1 + x_2 = 3 \\ x_1 x_2 = -m^2 + 1. \end{cases}$$

Từ điều kiện bài toán $|x_1| + 2|x_2| = 3$, ta xét các trường hợp sau:
- *Trường hợp 1:* Xét $x_1 \ge 0; x_2 \ge 0$ thì $|x_1| + 2|x_2| = 3 \Leftrightarrow x_1 + 2x_2 = 3$. Kết hợp với $x_1 + x_2 = 3$ ta tìm được $x_1 = 3;\ x_2 = 0$ (thoả mãn $x_1 \ge 0, x_2 \ge 0$). Khi đó ta có $-m^2 + 1 = 0 \Leftrightarrow m = \pm 1$.
- *Trường hợp 2:* Xét $x_1 \le 0; x_2 \le 0$ thì $|x_1| + 2|x_2| = 3 \Leftrightarrow -x_1 - 2x_2 = 3 \Leftrightarrow x_1 + 2x_2 = -3$. Kết hợp với $x_1 + x_2 = 3$ ta tìm được $x_1 = 9;\ x_2 = -6$ (không thoả mãn $x_1 \le 0, x_2 \le 0$).
- *Trường hợp 3:* Xét $x_1 > 0; x_2 < 0$ thì $|x_1| + 2|x_2| = 3 \Leftrightarrow x_1 - 2x_2 = 3$. Kết hợp với $x_1 + x_2 = 3$ ta tìm được $x_1 = 3;\ x_2 = 0$ (không thoả mãn $x_1 > 0, x_2 < 0$).
- *Trường hợp 4:* Xét $x_1 < 0; x_2 > 0$ thì $|x_1| + 2|x_2| = 3 \Leftrightarrow -x_1 + 2x_2 = 3$. Kết hợp với $x_1 + x_2 = 3$ ta tìm được $x_1 = 1;\ x_2 = 2$ (không thoả mãn $x_1 < 0, x_2 > 0$).

Vậy $m = \pm 1$ là giá trị cần tìm.

*Cách 2.* Ta có $\Delta = 4m^2 + 5 > 0$ với mọi $m$, nên phương trình đã cho luôn có hai nghiệm phân biệt với mọi $m$.

Áp dụng hệ thức Viète ta có $\begin{cases} x_1 + x_2 = 3 \\ x_1 x_2 = -m^2 + 1. \end{cases}$

Từ điều kiện bài toán $|x_1| + 2|x_2| = 3 \Leftrightarrow |x_1| + |x_2| = 3 - |x_2| \Leftrightarrow |x_1| + |3 - x_1| = 3 - |x_2|$.

Lại có $|x_1| + |3 - x_1| \ge |x_1 + 3 - x_1| = 3$, đẳng thức xảy ra khi $x_1(3 - x_1) \ge 0 \Leftrightarrow 0 \le x_1 \le 3\ (1)$, mà $3 - |x_2| \le 3$, đẳng thức xảy ra khi $x_2 = 0\ (2)$.

Từ $(1)$ và $(2)$ kết hợp với hệ thức Viète ta có:
$$\begin{cases} x_1 + x_2 = 3 \\ x_1 x_2 = -m^2 + 1 \\ 0 \le x_1 \le 3 \\ x_2 = 0 \end{cases} \Leftrightarrow \begin{cases} x_1 = 3 \\ x_2 = 0 \\ m = \pm 1. \end{cases}$$

Vậy $m = \pm 1$ là giá trị cần tìm.

**Thí dụ 9.** *Cho các đa thức $P(x) = x^2 + ax + b,\ Q(x) = x^2 + cx + d$ với $a, b, c, d$ là các số thực.*
- a) *Tìm tất cả các giá trị của $a, b$ để $1$ và $a$ là nghiệm của phương trình $P(x) = 0$.*
- b) *Giả sử phương trình $P(x) = 0$ có hai nghiệm phân biệt $x_1, x_2$ và phương trình $Q(x) = 0$ có hai nghiệm phân biệt $x_3, x_4$ sao cho $P(x_3) + P(x_4) = Q(x_1) + Q(x_2)$. Chứng minh rằng $|x_1 - x_2| = |x_3 - x_4|$.*

*(Trích Đề thi tuyển sinh vào lớp 10 chuyên Toán THPT chuyên Hưng Yên năm học 2019–2020)*

**Lời giải.**

a) Để $1$ và $a$ là nghiệm của PT $P(x) = 0$ thì ta phải có:
$$P(1) = 1 + a + b = 0,\quad P(a) = a^2 + a^2 + b = 0.$$
Rút $b = -1 - a$ từ phương trình đầu, thay vào phương trình sau, ta được $2a^2 - a - 1 = 0$.

Từ đó $a = 1$ hoặc $a = -\dfrac{1}{2}$, tương ứng $b = -2$ hoặc $b = -\dfrac{1}{2}$.

Vậy có hai cặp $(a, b)$ thỏa mãn điều kiện đề bài là $(1; -2)$ và $\left(-\dfrac{1}{2}; -\dfrac{1}{2}\right)$.

b) Do $x_1, x_2$ là hai nghiệm phân biệt của phương trình $P(x) = 0$ nên $P(x) = (x - x_1)(x - x_2)$.

Tương tự, ta cũng có $Q(x) = (x - x_3)(x - x_4)$.

Điều kiện đề bài có thể viết lại thành:
$$(x_3 - x_1)(x_3 - x_2 + x_1 - x_4) + (x_4 - x_1 + x_2 - x_3)(x_4 - x_2) = 0.$$
Hay
$$(x_3 - x_2 + x_1 - x_4)(x_3 - x_1 + x_2 - x_4) = 0 \Leftrightarrow (x_1 - x_2)^2 = (x_3 - x_4)^2$$
hay $|x_1 - x_2| = |x_3 - x_4|$. Ta có điều phải chứng minh.

**Thí dụ 10.** *Trong mặt phẳng tọa độ $Oxy$ cho parabol $(P): y = x^2$, đường thẳng $(d)$ có hệ số góc $k$ và đi qua điểm $M(0; 1)$. Chứng minh rằng với mọi giá trị của $k$, $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt $A$ và $B$ có hoành độ $x_1, x_2$ thỏa mãn điều kiện $|x_1 - x_2| \ge 2$.*

*(Trích Đề thi tuyển sinh vào lớp 10 chuyên Toán THPT chuyên Quốc học Huế năm học 2017–2018)*

**Lời giải.** Đường thẳng $(d)$ có phương trình $y = kx + 1$. Phương trình hoành độ giao điểm của $(P)$ và $(d)$ là:
$$x^2 - kx - 1 = 0 \quad (1).$$

Ta có $\Delta = k^2 + 4 > 0$ với mọi $k$ nên phương trình $(1)$ có hai nghiệm phân biệt $x_1, x_2$. Suy ra $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt.

Theo định lý Viète, ta có: $x_1 + x_2 = k,\ x_1 x_2 = -1$.

Suy ra $(x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1 x_2 = k^2 + 4 \ge 4$.

Do đó $|x_1 - x_2| \ge 2$ (dấu "$=$" xảy ra khi $k = 0$).

Vậy với mọi giá trị của $k$, $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt thỏa mãn yêu cầu bài toán.

**Thí dụ 11.** *Cho phương trình $mx^2 + x + m - 1 = 0$. Xác định $m$ để phương trình có hai nghiệm phân biệt $x_1, x_2$ thỏa mãn $\left|\dfrac{1}{x_1} - \dfrac{1}{x_2}\right| > 1$.*

*(Trích Đề thi HSG Toán 9 tỉnh Thanh Hóa năm học 2016–2017)*

**Lời giải.** PT đã cho có hai nghiệm phân biệt khi và chỉ khi
$$\begin{cases} m \ne 0 \\ \Delta > 0 \end{cases} \Leftrightarrow \begin{cases} m \ne 0 \\ 1 - 4m(m - 1) > 0 \end{cases} \Leftrightarrow \begin{cases} m \ne 0 \\ \dfrac{-\sqrt{2} + 1}{2} < m < \dfrac{\sqrt{2} + 1}{2} \end{cases} \quad (1).$$

Theo định lý Viète có:
$$\begin{cases} x_1 + x_2 = -\dfrac{1}{m} \\ x_1 x_2 = \dfrac{m - 1}{m}. \end{cases}$$

Ta có $x_1 x_2 \ne 0 \Leftrightarrow \dfrac{m - 1}{m} \ne 0 \Leftrightarrow \begin{cases} m \ne 1 \\ m \ne 0 \end{cases} \quad (2)$.

Khi đó
$$\left|\frac{1}{x_1} - \frac{1}{x_2}\right| > 1 \Leftrightarrow |x_1 - x_2| > |x_1 x_2| \Leftrightarrow (x_1 - x_2)^2 > x_1^2 x_2^2$$
$$\Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 - (x_1 x_2)^2 > 0 \Leftrightarrow \left(-\frac{1}{m}\right)^2 - 4\left(\frac{m - 1}{m}\right) - \left(\frac{m - 1}{m}\right)^2 > 0$$
$$\Leftrightarrow \frac{1 - 4m^2 + 4m - m^2 + 2m - 1}{m^2} > 0 \Leftrightarrow \frac{-5m^2 + 6m}{m^2} > 0 \Leftrightarrow m(-5m + 6) > 0 \Leftrightarrow 0 < m < \frac{6}{5} \quad (3).$$

Từ $(1), (2), (3)$ ta có hệ:
$$\begin{cases} m \ne 0 \\ \dfrac{-\sqrt{2} + 1}{2} < m < \dfrac{\sqrt{2} + 1}{2} \\ 0 < m < \dfrac{6}{5} \\ m \ne 1 \end{cases} \Leftrightarrow \begin{cases} 0 < m < \dfrac{6}{5} \\ m \ne 1. \end{cases}$$

Vậy các giá trị cần tìm của $m$ là: $0 < m < \dfrac{6}{5},\ m \ne 1$.

**Thí dụ 12.** *Cho phương trình*
$$x^2 - 2(m + 1)x + 2m^2 + 4m + 1 = 0 \quad (1) \quad (m \text{ là tham số}).$$
- a) *Tìm $m$ để phương trình $(1)$ có hai nghiệm phân biệt $x_1; x_2$. Chứng minh rằng $\left|\dfrac{x_1 + x_2}{2}\right| < 1$.*
- b) *Giả sử các nghiệm $x_1; x_2$ khác $0$. Chứng minh rằng $\dfrac{1}{\sqrt{|x_1|}} + \dfrac{1}{\sqrt{|x_2|}} \ge 2 \ge |x_1| + |x_2|$.*

*(Trích Đề thi tuyển sinh vào lớp 10 Trường PTNK ĐHQG TP. Hồ Chí Minh năm học 2017–2018)*

**Lời giải.**

a) Ta có $\Delta' = -m^2 - 2m$. Phương trình có hai nghiệm phân biệt $x_1; x_2 \Leftrightarrow \Delta' > 0 \Leftrightarrow -m^2 - 2m > 0 \Leftrightarrow -2 < m < 0$.

Khi đó theo hệ thức Viète ta có
$$x_1 + x_2 = 2(m + 1);\quad x_1 x_2 = 2m^2 + 4m + 1.$$

Ta có $-2 < m < 0 \Leftrightarrow -1 < m + 1 < 1 \Leftrightarrow |m + 1| < 1$ nên $\left|\dfrac{x_1 + x_2}{2}\right| = |m + 1| < 1$.

b) Vì $|m + 1| < 1$ nên suy ra: $-1 \le 2(m + 1)^2 - 1 \le 1 \Rightarrow -1 \le 2m^2 + 4m + 1 \le 1 \Rightarrow |x_1 x_2| \le 1$. Do đó:
$$\frac{1}{\sqrt{|x_1|}} + \frac{1}{\sqrt{|x_2|}} \ge 2\sqrt{\frac{1}{\sqrt{|x_1|}} \cdot \frac{1}{\sqrt{|x_2|}}} = \frac{2}{\sqrt[4]{|x_1 x_2|}} \ge 2.$$

Mặt khác
$$(|x_1| + |x_2|)^2 = x_1^2 + x_2^2 + 2|x_1 x_2| = (x_1 + x_2)^2 - 2x_1 x_2 + 2|x_1 x_2|$$
$$= [2(m + 1)]^2 - 2(2m^2 + 4m + 1) + 2|x_1 x_2| = 2 + 2|x_1 x_2| \le 2 + 2 \cdot 1 = 4 \Rightarrow |x_1| + |x_2| \le 2.$$

Vậy $\dfrac{1}{\sqrt{|x_1|}} + \dfrac{1}{\sqrt{|x_2|}} \ge 2 \ge |x_1| + |x_2|$.

**Thí dụ 13.** *Cho phương trình*
$$x^2 - (2m + 5)x + 2m + 1 = 0 \quad (x \text{ là ẩn}, m \text{ là tham số}).$$
*Tìm các giá trị của $m$ để phương trình $(1)$ có hai nghiệm dương phân biệt $x_1; x_2$ sao cho biểu thức $P = |\sqrt{x_1} - \sqrt{x_2}|$ đạt giá trị nhỏ nhất.*

**Lời giải.** Phương trình $x^2 - (2m + 5)x + 2m + 1 = 0\ (1)$.

Ta có: $\Delta = (2m + 5)^2 - 4(2m + 1) = 4m^2 + 12m + 21 = (2m + 3)^2 + 12 > 0,\ \forall m \Rightarrow$ phương trình $(1)$ luôn có hai nghiệm phân biệt $x_1, x_2$.

Áp dụng hệ thức Viète, ta có:
$$\begin{cases} x_1 + x_2 = 2m + 5 \\ x_1 x_2 = 2m + 1. \end{cases}$$

Điều kiện để phương trình $(1)$ có hai nghiệm dương là:
$$\begin{cases} 2m + 5 > 0 \\ 2m + 1 > 0 \end{cases} \Leftrightarrow m > -\frac{1}{2}.$$

Ta có:
$$P^2 = (\sqrt{x_1} - \sqrt{x_2})^2 = (x_1 + x_2) - 2\sqrt{x_1 x_2} = 2m + 5 - 2\sqrt{2m + 1}$$
$$= (2m + 1 - 2\sqrt{2m + 1} + 1) + 3 = (\sqrt{2m + 1} - 1)^2 + 3 \ge 3 \Rightarrow P \ge \sqrt{3} \quad (\text{do } P > 0).$$

Dấu "$=$" xảy ra $\Leftrightarrow \sqrt{2m + 1} - 1 = 0 \Leftrightarrow \sqrt{2m + 1} = 1 \Leftrightarrow m = 0$ (thỏa mãn điều kiện $m > -\dfrac{1}{2}$).

Vậy $m = 0$ là giá trị cần tìm. Khi đó giá trị nhỏ nhất của $P$ là $\sqrt{3}$ khi $m = 0$.

**Thí dụ 14.** *Cho phương trình*
$$x^2 - 2(m - 1)x + 2m^2 - 3m + 1 = 0,$$
*trong đó $m$ là tham số, $x$ là ẩn số.*
- a) *Tìm tất cả các giá trị của $m$ để phương trình có nghiệm.*
- b) *Giả sử phương trình đã cho có hai nghiệm là $x_1, x_2$. Tìm giá trị lớn nhất của biểu thức $P = |x_1 + x_2 + x_1 x_2|$.*

**Lời giải.**

a) PT có nghiệm
$$\Leftrightarrow \Delta' = (m - 1)^2 - (2m^2 - 3m + 1) \ge 0 \Leftrightarrow m^2 - m \le 0 \Leftrightarrow m(m - 1) \le 0 \Leftrightarrow 0 \le m \le 1.$$

b) *Cách 1.* Theo hệ thức Viète ta có:
$$\begin{cases} x_1 + x_2 = 2(m - 1) \\ x_1 x_2 = 2m^2 - 3m + 1 \end{cases} \Rightarrow P = |x_1 + x_2 + x_1 x_2| = |2m^2 - m - 1| = 2\left|\left(m - \frac{1}{4}\right)^2 - \frac{9}{16}\right|.$$

Có $0 \le m \le 1 \Leftrightarrow -\dfrac{1}{4} \le m - \dfrac{1}{4} \le \dfrac{3}{4} \Rightarrow \left(m - \dfrac{1}{4}\right)^2 \le \dfrac{9}{16}$.

Suy ra $P = 2\left(\dfrac{9}{16} - \left(m - \dfrac{1}{4}\right)^2\right) \le \dfrac{9}{8}$, đẳng thức xảy ra khi $m = \dfrac{1}{4}$. Vậy $\max P = \dfrac{9}{8}$ khi $m = \dfrac{1}{4}$.

*Cách 2.* Xét $P = |x_1 + x_2 + x_1 x_2| = |2m^2 - m - 1| = |(2m + 1)(m - 1)|$ với $0 \le m \le 1$.
- Với $m = 1 \Rightarrow P = 0\ (1)$.
- Với $0 \le m < 1$, $P = |(2m + 1)(m - 1)| = -(2m + 1)(m - 1) = -2m^2 + m + 1 = \dfrac{9}{8} - 2\left(m - \dfrac{1}{4}\right)^2 \le \dfrac{9}{8}\ (2)$. Đẳng thức xảy ra khi $m = \dfrac{1}{4}$ (thoả mãn $0 \le m < 1$).

Từ $(1)$ và $(2)$ ta được giá trị lớn nhất của $P$ là $\dfrac{9}{8}$ khi $m = \dfrac{1}{4}$.

**Thí dụ 15.** *Gọi $x_1; x_2$ là hai nghiệm của phương trình $2x^2 + 2mx + m^2 - 2 = 0$. Tìm giá trị lớn nhất của biểu thức*
$$P = |2x_1 x_2 + x_1 + x_2 - 4|.$$

**Lời giải.** Ta có: $\Delta' = m^2 - 2(m^2 - 2) = -m^2 + 4$.

Phương trình có hai nghiệm khi và chỉ khi: $\Delta' = 4 - m^2 \ge 0 \Leftrightarrow m^2 \le 4 \Leftrightarrow -2 \le m \le 2$.

Theo định lí Viète ta có: $\begin{cases} x_1 + x_2 = -m \\ x_1 x_2 = \dfrac{m^2 - 2}{2}. \end{cases}$

Khi đó:
$$P = |2x_1 x_2 + x_1 + x_2 - 4| = |m^2 - 2 + (-m) - 4| = |m^2 - m - 6| = |(m + 2)(m - 3)|.$$

Do $-2 \le m \le 2$ nên $m + 2 \ge 0,\ m - 3 \le 0$
$$\Rightarrow P = -(m + 2)(m - 3) = -m^2 + m + 6 = -\left(m - \frac{1}{2}\right)^2 + \frac{25}{4} \le \frac{25}{4}.$$

Đẳng thức xảy ra $\Leftrightarrow m = \dfrac{1}{2} \in [-2; 2]$.

Vậy $\max P = \dfrac{25}{4}$ khi $m = \dfrac{1}{2}$.

**Thí dụ 16.** *Cho parabol $(P): y = -x^2$ và đường thẳng $(d)$ đi qua điểm $I(0; -1)$ và có hệ số góc là $k$. Gọi $A$ và $B$ là các giao điểm của $(P)$ và $(d)$. Giả sử $A, B$ lần lượt có hoành độ là $x_1; x_2$. Tìm giá trị nhỏ nhất của biểu thức $P = |x_1^3 - x_2^3|$.*

**Lời giải.**
- Đường thẳng $(d)$ có phương trình: $y = kx - 1$.
- Phương trình hoành độ giao điểm của $(d)$ và $(P)$ là: $-x^2 = kx - 1 \Leftrightarrow x^2 + kx - 1 = 0\ (*)$.

Vì $\Delta = k^2 + 4 > 0$ với mọi $k$ nên phương trình $(*)$ luôn có $2$ nghiệm phân biệt $x_1; x_2$.

Theo hệ thức Viète ta có: $x_1 + x_2 = -k,\ x_1 x_2 = -1$.

Ta có:
$$|x_1^3 - x_2^3| = \left|(x_1 - x_2)\left[(x_1 + x_2)^2 - x_1 x_2\right]\right| = |x_1 - x_2| \cdot \left|(x_1 + x_2)^2 - x_1 x_2\right|.$$

Có $|x_1 - x_2|^2 = (x_1 + x_2)^2 - 4x_1 x_2 = k^2 + 4$
$$\Rightarrow P = |x_1^3 - x_2^3| = \sqrt{k^2 + 4}(k^2 + 1) \ge 2,\ \forall k \in \mathbb{R}.$$

Đẳng thức xảy ra khi $k = 0$. Vậy giá trị nhỏ nhất của biểu thức là $2$ khi $k = 0$.

## Bài tập tương tự

**Bài 1.** Cho phương trình $x^2 - 3(m + 1)x + 2m^2 + 5m + 2 = 0$. Tìm $m$ để phương trình có hai nghiệm phân biệt $x_1; x_2$ thỏa mãn $|x_1 + x_2| = 2|x_1 - x_2|$. *(Trích Đề thi tuyển sinh vào lớp 10 trường THPT chuyên Ngoại ngữ ĐHQG Hà Nội năm học 2014–2015)*

**Bài 2.** Trong mặt phẳng tọa độ $Oxy$, cho parabol $(P): y = -x^2$, và đường thẳng $(d): y = mx - m - 2$ ($m$ là tham số).
1) Chứng minh rằng khi $m$ thay đổi $(d)$ luôn cắt $(P)$ tại hai điểm phân biệt có hoành độ $x_1, x_2$.
2) Tìm $m$ để $|x_1 - x_2| = \sqrt{20}$. *(Trích Đề thi tuyển sinh vào lớp 10 trường chuyên ĐHSP Hà Nội năm học 2012–2013)*

**Bài 3.** Gọi $x_1; x_2$ là hai nghiệm của phương trình $x^2 + (2 - m)x - 1 - m = 0$ ($x$ là ẩn, $m$ là tham số). Tìm $m$ để $|x_1 - x_2| = 2\sqrt{2}$. *(Trích Đề thi tuyển sinh vào lớp 10 trường THPT chuyên Thái Bình năm học 2018–2019)*

**Bài 4.** Tìm $m$ để phương trình $x^2 - 2mx + m^2 - 2 = 0$ ($x$ là ẩn, $m$ là tham số) có hai nghiệm phân biệt $x_1; x_2$ thỏa mãn $|x_1^3 - x_2^3| = 10\sqrt{2}$. *(Trích Đề thi tuyển sinh vào lớp 10 tỉnh Hải Dương năm học 2018–2019)*

**Bài 5.** Cho phương trình $(x + 1)^4 - (m - 1)((x + 1)^2 - m^2 + m - 1 = 0\ (*)$ (ẩn $x$, $m$ là tham số).
1) Chứng minh phương trình $(*)$ luôn có hai nghiệm phân biệt $x_1; x_2$ với mọi $m$.
2) Tìm $m$ để cho $|x_1| + |x_2| = 2$. *(Tạp chí TH&TT tháng 11 năm 2019)*

**Bài 6.** Cho các số thực $a, b, c$ thỏa mãn $a \ne 0,\ 2a + 3b + 6c = 0$. Chứng minh rằng phương trình $ax^2 + bx + c = 0$ có hai nghiệm phân biệt $x_1; x_2$ và tìm giá trị nhỏ nhất của biểu thức $|x_1 - x_2|$.
