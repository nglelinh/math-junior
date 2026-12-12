---
layout: thtt_article
title: "Bài toán tương giao giữa đồ thị hàm số và đường thẳng"
slug: "04-bai-toan-tuong-giao-giua-do-thi-ham-so-va-duong-thang"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Phạm Bắc Phú (GV Trường THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 526
month: 4
year: 2021
magazine_pages: "14–18, 22"
pages: "14–18, 22"
lang: vi
permalink: /thtt/526/04-bai-toan-tuong-giao-giua-do-thi-ham-so-va-duong-thang/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Bài toán tương giao giữa đồ thị hàm số và đường thẳng là một trong những dạng toán trọng tâm, thường xuyên xuất hiện trong các đề thi THPT Quốc gia và tuyển sinh Đại học. Dưới đây là hệ thống hai dạng bài cơ bản cùng các thí dụ minh họa và bài tập vận dụng.

## Dạng 1. Dùng đồ thị để biện luận số nghiệm của phương trình

### 1) Kiến thức chuẩn bị

Cho hàm số $y = f(x)$ có đồ thị $(C)$:

- Đồ thị $(C_3)$ của hàm số $y = f(|x|)$ được suy ra từ $(C)$ bằng cách: giữ nguyên phần đồ thị $(C)$ nằm bên phải trục tung $Oy$ (ứng với $x \ge 0$), bỏ phần bên trái trục tung, rồi lấy đối xứng phần giữ nguyên qua trục $Oy$.
- Đồ thị $(C_4)$ của hàm số $y = |f(x)|$ được suy ra từ $(C)$ bằng cách: giữ nguyên phần đồ thị $(C)$ nằm phía trên trục hoành $Ox$ (ứng với $f(x) \ge 0$), lấy đối xứng phần nằm dưới trục hoành qua trục $Ox$, rồi bỏ phần nằm dưới trục hoành.

### 2) Các bước thực hiện

1. Khảo sát và vẽ đồ thị $(C)$ của hàm số $y = f(x)$ (từ đó suy ra đồ thị của hàm số chứa dấu giá trị tuyệt đối nếu cần).
2. Biến đổi phương trình đã cho về dạng $g(x) = h(m)$ sao cho vế trái là hàm số đã có đồ thị và vế phải là đường thẳng $\Delta$ cùng phương với trục hoành $Ox$.
3. Dựa vào đồ thị, di chuyển đường thẳng $\Delta$ song song với trục $Ox$ để xác định số giao điểm theo giá trị của $h(m)$.
4. Giải điều kiện cho $h(m)$ để tìm tham số $m$ và kết luận.

### 3) Thí dụ minh họa

**Thí dụ 1.** Cho hàm số $y = x^3 - 3x^2 + 1$.

1) Khảo sát sự biến thiên và vẽ đồ thị $(C)$ của hàm số đã cho.

2) Biện luận theo $a$ số nghiệm thực của phương trình $x^2(3 - x) = a$.

3) Tìm $m$ để phương trình $|x|^3 - 3x^2 = m^3 + 3m^2 - 4$ có đúng $4$ nghiệm thực phân biệt.

4) Tìm $b$ để phương trình $|x^3 - 3x^2 + 1| = \log_2 b$ có đúng $6$ nghiệm thực phân biệt.

*Lời giải.*

1) Tập xác định $D = \mathbb{R}$. Đạo hàm $y' = 3x^2 - 6x = 0 \Leftrightarrow x = 0$ hoặc $x = 2$.
- Hàm số đạt cực đại tại $x = 0$, $y_{\text{CĐ}} = 1$; đạt cực tiểu tại $x = 2$, $y_{\text{CT}} = -3$.
- Điểm uốn $I(1; -1)$. Từ đó vẽ được đồ thị $(C)$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-04-1.svg' | relative_url }}" alt="Đồ thị hàm số y = x^3 - 3x^2 + 1 và đường thẳng y = 1 - a">
  <figcaption>Hình 1. Đồ thị $(C): y = x^3 - 3x^2 + 1$ và đường thẳng $\Delta_2: y = 1 - a$.</figcaption>
</figure>

2) Biến đổi phương trình:
$$x^2(3 - x) = a \Leftrightarrow x^3 - 3x^2 + 1 = 1 - a.$$
Số nghiệm của phương trình bằng số giao điểm của đồ thị $(C)$ với đường thẳng $\Delta_2: y = 1 - a$. Dựa vào Hình 1:
- Phương trình có $1$ nghiệm $\Leftrightarrow \left[\begin{array}{l}1 - a > 1 \\ 1 - a < -3\end{array}\right. \Leftrightarrow \left[\begin{array}{l}a < 0 \\ a > 4.\end{array}\right.$
- Phương trình có $2$ nghiệm $\Leftrightarrow \left[\begin{array}{l}1 - a = 1 \\ 1 - a = -3\end{array}\right. \Leftrightarrow \left[\begin{array}{l}a = 0 \\ a = 4.\end{array}\right.$
- Phương trình có $3$ nghiệm $\Leftrightarrow -3 < 1 - a < 1 \Leftrightarrow 0 < a < 4$.

3) Biến đổi phương trình:
$$|x|^3 - 3x^2 = m^3 + 3m^2 - 4 \Leftrightarrow |x|^3 - 3|x|^2 + 1 = m^3 + 3m^2 - 3.$$
Đây là phương trình hoành độ giao điểm của đồ thị $(C_3): y = |x|^3 - 3x^2 + 1$ và đường thẳng $\Delta_3: y = m^3 + 3m^2 - 3$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-04-2.svg' | relative_url }}" alt="Đồ thị hàm số y = |x|^3 - 3x^2 + 1">
  <figcaption>Hình 2. Đồ thị $(C_3): y = |x|^3 - 3x^2 + 1$ và đường thẳng $\Delta_3$.</figcaption>
</figure>

Dựa vào đồ thị $(C_3)$, phương trình có $4$ nghiệm phân biệt khi và chỉ khi:
$$-3 < m^3 + 3m^2 - 3 < 1 \Leftrightarrow \begin{cases} m^3 + 3m^2 > 0 \\ m^3 + 3m^2 - 4 < 0 \end{cases} \Leftrightarrow \begin{cases} m^2(m + 3) > 0 \\ (m - 1)(m + 2)^2 < 0 \end{cases}$$
$$\Leftrightarrow m \in (-3; 1) \setminus \{-2; 0\}.$$

4) Phương trình $|x^3 - 3x^2 + 1| = \log_2 b$ (điều kiện $b > 0$) là phương trình hoành độ giao điểm của đồ thị $(C_4): y = |x^3 - 3x^2 + 1|$ và đường thẳng $\Delta_4: y = \log_2 b$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-04-3.svg' | relative_url }}" alt="Đồ thị hàm số y = |x^3 - 3x^2 + 1|">
  <figcaption>Hình 3. Đồ thị $(C_4): y = |x^3 - 3x^2 + 1|$ và đường thẳng $\Delta_4$.</figcaption>
</figure>

Dựa vào đồ thị $(C_4)$, phương trình có $6$ nghiệm thực phân biệt khi và chỉ khi:
$$0 < \log_2 b < 1 \Leftrightarrow 1 < b < 2.$$

---

**Thí dụ 2.** Cho hàm số $y = \dfrac{2x - 1}{x - 1}$.

1) Khảo sát sự biến thiên và vẽ đồ thị $(H)$ của hàm số.

2) Tìm $m$ để phương trình $\dfrac{2x - 1}{|1 - x|} = 2m + 1$ có nghiệm duy nhất.

*Lời giải.*

1) Tập xác định $D = \mathbb{R} \setminus \{1\}$, $y' = \dfrac{-1}{(x - 1)^2} < 0\ \forall x \ne 1$. Tiệm cận đứng $x = 1$, tiệm cận ngang $y = 2$. Đồ thị $(H)$ được vẽ ở Hình 4.

2) Xét hàm số $y = \dfrac{2x - 1}{|1 - x|} = \begin{cases} \dfrac{2x - 1}{x - 1} & \text{khi } x > 1 \\ -\dfrac{2x - 1}{x - 1} & \text{khi } x < 1. \end{cases}$

Đồ thị $(H')$ của hàm số này gồm: nhánh phải của $(H)$ (ứng với $x > 1$) và ảnh đối xứng qua trục $Ox$ của nhánh trái $(H)$ (ứng với $x < 1$), như ở Hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-04-4.svg' | relative_url }}" alt="Đồ thị hàm số (H): y = (2x-1)/(x-1)">
  <figcaption>Hình 4. Đồ thị $(H): y = \dfrac{2x - 1}{x - 1}$.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-04-5.svg' | relative_url }}" alt="Đồ thị hàm số (H'): y = (2x-1)/|1-x|">
  <figcaption>Hình 5. Đồ thị $(H'): y = \dfrac{2x - 1}{|1 - x|}$ và đường thẳng $(d): y = 2m + 1$.</figcaption>
</figure>

Số nghiệm của phương trình là số giao điểm của $(H')$ với đường thẳng $(d): y = 2m + 1$. Dựa vào đồ thị $(H')$, phương trình có nghiệm duy nhất khi và chỉ khi:
$$-2 < 2m + 1 \le 2 \Leftrightarrow -\frac{3}{2} < m \le \frac{1}{2}.$$

### 4) Bài tập vận dụng (Dạng 1)

**Bài 1 (A-2006).** 1) Khảo sát sự biến thiên và vẽ đồ thị hàm số $y = 2x^3 - 9x^2 + 12x - 4$. 2) Tìm $m$ để phương trình $2|x|^3 - 9x^2 + 12|x| = m$ có $6$ nghiệm phân biệt.

**Bài 2 (B-2009).** 1) Khảo sát và vẽ đồ thị hàm số $y = 2x^4 - 4x^2$. 2) Tìm $m$ để phương trình $x^2|x^2 - 2| = m$ có $6$ nghiệm.

**Bài 3 (A-2002).** Cho hàm số $y = -x^3 + 3mx^2 + 3(1 - m^2)x + m^3 - m^2$ ($m$ là tham số). 1) Khảo sát chiều biến thiên và vẽ đồ thị của hàm số cho khi $m = 1$. 2) Tìm $k$ để phương trình $-x^3 + 3x^2 + k^3 - 3k^2 = 0$ có ba nghiệm phân biệt. 3) Viết phương trình đường thẳng đi qua ba điểm cực trị của đồ thị hàm số đã cho.

**Bài 4 (Dự bị 1-D2005).** 1) Khảo sát chiều biến thiên và vẽ đồ thị của hàm số $y = x^4 - 6x^2 + 5$. 2) Tìm $m$ để phương trình có bốn nghiệm phân biệt: $x^4 - 6x^2 - \log_2 m = 0$.

**Bài 5.** 1) Khảo sát chiều biến thiên và vẽ đồ thị của hàm số $y = -x^4 + 4x^2 - 3$. 2) Tìm $m$ để phương trình $|-x^4 + 4x^2 - 3| = 7m^2 - m$ có nghiệm $x \in [-2; \sqrt{5}]$.

**Bài 6.** 1) Khảo sát chiều biến thiên và vẽ đồ thị của hàm số $y = x^3 + 3x^2 - 4$. 2) Tìm $m$ để phương trình sau có hai nghiệm phân biệt: $(x + 2)^2|x - 1| = m$.

---

## Dạng 2. Biện luận số lượng và tính chất giao điểm của hai đồ thị qua việc biện luận phương trình

### 1) Kiến thức chuẩn bị

- Tọa độ giao điểm của đồ thị $(C): y = F_1(x)$ và $(d): y = F_2(x)$ là nghiệm của hệ phương trình $\begin{cases} F_1(x) = F_2(x) & (1) \\ y = F_2(x). \end{cases}$ Số lượng điểm chung của hai đồ thị chính là số nghiệm của $(1)$.
- Các kiến thức khảo sát hàm số; tam thức bậc hai và định lí Viète; một số kiến thức về hình học giải tích.

### 2) Hai cách thường dùng để xử lí bài toán tương giao chứa tham số

- **Cách 1:** Lập phương trình hoành độ $\to$ Cô lập biến, tham số về $m = f(x)$ $\to$ Khảo sát $f(x)$, quan sát bảng biến thiên hoặc sử dụng tính chất hàm số liên tục suy ra điều kiện tồn tại giao điểm và biện luận số lượng giao điểm; kết luận.
- **Cách 2:** Lập phương trình hoành độ giao điểm và quy về phương trình bậc hai $\to$ Tìm điều kiện để có đủ số giao điểm theo yêu cầu $\to$ Viết tường minh hoặc hình thức các tọa độ giao điểm (và nêu hệ thức Viète), tính toán các yếu tố liên quan tới yêu cầu $\to$ Giải quyết yêu cầu và đối chiếu điều kiện, kết luận.

### 3) Thí dụ minh họa

#### A. Phương pháp sử dụng tính liên tục, chiều biến thiên của hàm số

**Thí dụ 1.** Cho hàm số $y = x^4 + 2m^2x^2 + 1$ ($m$ là tham số). Chứng minh rằng đường thẳng $y = x + 1$ luôn cắt đồ thị của hàm số đã cho tại đúng hai điểm phân biệt với mọi giá trị của $m$.

*Lời giải.* Số giao điểm của hai đồ thị là số nghiệm của phương trình:
$$x^4 + 2m^2x^2 + 1 = x + 1 \quad (1) \Leftrightarrow \left[\begin{array}{l}x = 0 \\ x^3 + 2m^2x - 1 = 0 \quad (2).\end{array}\right.$$
$(1)$ luôn có nghiệm $x = 0$. Ta cần chứng minh $(2)$ có đúng một nghiệm khác $0$ với mọi $m$:
- Nếu $m = 0$ thì $(2)$ có nghiệm duy nhất $x = 1 \ne 0$.
- Nếu $m \ne 0$, xét $f(x) = x^3 + 2m^2x - 1$ trên $\mathbb{R}$; có $f'(x) = 3x^2 + 2m^2 > 0,\ \forall x \in \mathbb{R} \Rightarrow f(x)$ đồng biến trên $\mathbb{R}$ nên có tối đa một nghiệm thực. Mặt khác $f(0) = -1 < 0$ và $f(1) = 2m^2 > 0$, nên theo tính liên tục $f(x) = 0$ có đúng một nghiệm thuộc $(0; 1)$.

Vậy với mọi $m$, phương trình $(1)$ luôn có đúng hai nghiệm phân biệt (đpcm).

**Thí dụ 2.** Tìm $m$ để đồ thị hàm số $y = x^3 + mx + 2$ cắt trục hoành tại đúng một điểm.

*Lời giải.* Phương trình hoành độ giao điểm: $x^3 + mx + 2 = 0\ (1)$. Dễ thấy $x = 0$ không là nghiệm, nên $(1)$ tương đương:
$$m = g(x) = -x^2 - \frac{2}{x} \quad (x \ne 0).$$
Ta có $g'(x) = -2x + \dfrac{2}{x^2} = \dfrac{2(1 - x^3)}{x^2} = 0 \Leftrightarrow x = 1$, tại đó $g(1) = -3$. Lập bảng biến thiên của $g(x)$ trên $(-\infty; 0)$ và $(0; +\infty)$, ta thấy đường thẳng $y = m$ cắt đồ thị $y = g(x)$ tại đúng một điểm khi và chỉ khi $m > -3$.

#### B. Phương pháp quy về phương trình bậc hai và dùng định lí Viète

**Thí dụ 3.** Cho hàm số $y = \dfrac{2x - 1}{x - 1}$ có đồ thị $(H)$ và đường thẳng $\Delta$ đi qua $A(0; 4)$ có hệ số góc $k = \dfrac{1}{3}$. Tính độ dài đoạn thẳng $MN$, trong đó $M, N$ là hai giao điểm của $\Delta$ và $(H)$.

*Lời giải.* Phương trình $\Delta: y = \dfrac{1}{3}x + 4$. Phương trình hoành độ giao điểm ($x \ne 1$):
$$\frac{2x - 1}{x - 1} = \frac{1}{3}x + 4 \Leftrightarrow x^2 + 5x - 9 = 0 \quad (1).$$
Phương trình $(1)$ có $\Delta_x = 61 > 0$ và $1^2 + 5\cdot 1 - 9 \ne 0$ nên có hai nghiệm phân biệt $x_M, x_N$ với $x_M + x_N = -5,\ x_Mx_N = -9$. Do $M, N \in \Delta$ nên $y_N - y_M = \dfrac{1}{3}(x_N - x_M)$, suy ra:
$$MN = \sqrt{(x_N - x_M)^2 + (y_N - y_M)^2} = \sqrt{\left(1 + \frac{1}{9}\right)\left[(x_M + x_N)^2 - 4x_Mx_N\right]} = \sqrt{\frac{10}{9}\cdot 61} = \frac{\sqrt{610}}{3}.$$

*Tổng quát:* Nếu đường thẳng $\Delta: y = kx + n$ cắt $(C)$ tại $M, N$ có hoành độ là hai nghiệm của phương trình bậc hai $ax^2 + bx + c = 0$ ($\Delta > 0$), thì:
$$MN = \frac{\sqrt{(k^2 + 1)\Delta}}{|a|}.$$

**Thí dụ 4.** Tìm $m$ để đường thẳng $d: y = mx + m$ cắt đồ thị $(C): y = x^3 - 3x^2 + 4$ tại ba điểm phân biệt $A(-1; 0), M, N$ sao cho diện tích tam giác $OMN$ bằng $1$ ($O$ là gốc tọa độ).

*Lời giải.* Phương trình hoành độ giao điểm:
$$x^3 - 3x^2 + 4 = mx + m \Leftrightarrow (x + 1)(x^2 - 4x + 4 - m) = 0.$$
Đường thẳng $d$ cắt $(C)$ tại ba điểm phân biệt $A(-1; 0), M, N$ khi và chỉ khi phương trình $x^2 - 4x + 4 - m = 0\ (*)$ có hai nghiệm phân biệt khác $-1$, tức là $\Delta' = m > 0$ và $1 + 4 + 4 - m \ne 0 \Leftrightarrow m > 0,\ m \ne 9$.
Khi đó $MN = \sqrt{(m^2 + 1)\cdot 4m} = 2\sqrt{m(m^2 + 1)}$ và $d(O, d) = \dfrac{|m|}{\sqrt{m^2 + 1}}$. Do đó:
$$S_{OMN} = \frac{1}{2} d(O, d) \cdot MN = m\sqrt{m} = 1 \Leftrightarrow m = 1 \quad (\text{thỏa mãn}).$$

*Tổng quát:* Với điểm $A(x_A; y_A)$ bất kì không thuộc $\Delta: y = kx + n$, diện tích tam giác $AMN$ là:
$$S_{AMN} = \frac{|kx_A - y_A + n|\sqrt{\Delta}}{2|a|}.$$

**Thí dụ 5 (D-2009).** Tìm $m$ để đường thẳng $y = -1$ cắt đồ thị hàm số $y = x^4 - (3m + 2)x^2 + 3m$ tại bốn điểm phân biệt đều có hoành độ nhỏ hơn $2$.

*Lời giải.* Phương trình hoành độ giao điểm:
$$x^4 - (3m + 2)x^2 + 3m + 1 = 0 \Leftrightarrow (x^2 - 1)\left[x^2 - (3m + 1)\right] = 0.$$
Phương trình có bốn nghiệm phân biệt nhỏ hơn $2$ khi và chỉ khi $3m + 1 > 0$, $3m + 1 \ne 1$ và $\sqrt{3m + 1} < 2$, hay:
$$-\frac{1}{3} < m < 1 \quad \text{và} \quad m \ne 0 \quad \text{tức } m \in \left(-\frac{1}{3}; 1\right) \setminus \{0\}.$$

**Thí dụ 6.** Tìm $m$ để đường thẳng $d: y = x + m$ cắt đồ thị $(C): y = \dfrac{x + 3}{x - 1}$ tại hai điểm phân biệt $M, N$ sao cho tam giác $AMN$ có góc $A$ tù, với $A(2; 0)$.

*Lời giải.* Phương trình hoành độ giao điểm ($x \ne 1$):
$$\frac{x + 3}{x - 1} = x + m \Leftrightarrow x^2 + (m - 2)x - m - 3 = 0 \quad (1).$$
Do $\Delta = (m - 2)^2 + 4(m + 3) = m^2 + 16 > 0\ \forall m$ và $x = 1$ không là nghiệm của $(1)$, nên $d$ luôn cắt $(C)$ tại hai điểm phân biệt $M(x_1; x_1 + m)$, $N(x_2; x_2 + m)$ với $x_1 + x_2 = 2 - m$ và $x_1x_2 = -m - 3$.
Tam giác $AMN$ có góc $A$ tù khi và chỉ khi $A \notin d$ (tức $m \ne -2$) và $\overrightarrow{AM}\cdot\overrightarrow{AN} < 0$. Tính toán:
$$\overrightarrow{AM}\cdot\overrightarrow{AN} = (x_1 - 2)(x_2 - 2) + (x_1 + m)(x_2 + m) = 2x_1x_2 + (m - 2)(x_1 + x_2) + m^2 + 4$$
$$= 2(-m - 3) + (m - 2)(2 - m) + m^2 + 4 = 2m - 6.$$
Điều kiện $\overrightarrow{AM}\cdot\overrightarrow{AN} < 0 \Leftrightarrow 2m - 6 < 0 \Leftrightarrow m < 3$. Kết hợp $m \ne -2$ ta được $m \in (-\infty; 3) \setminus \{-2\}$.

### 4) Bài tập vận dụng (Dạng 2)

**Bài 1 (Dự bị 2, khối D-2002).** Tìm $m$ để đồ thị hàm số $y = x^4 - mx^2 + m - 1$ cắt trục hoành tại bốn điểm phân biệt.

**Bài 2 (Dự bị 1, khối B-2003).** Tìm $m$ để đồ thị hàm số $y = (x - 1)(x^2 + mx + m)$ cắt trục hoành tại ba điểm phân biệt.

**Bài 3 (Khối A-2004).** Tìm $m$ để đường thẳng $y = m$ cắt đồ thị hàm số $y = \dfrac{-x^2 + 3x - 3}{2(x - 1)}$ tại hai điểm phân biệt $A, B$ sao cho $AB = 1$.

**Bài 4 (Khối D-2006).** Gọi $(d)$ là đường thẳng đi qua $A(3; 20)$ và có hệ số góc là $m$. Tìm $m$ để đường thẳng $(d)$ cắt đồ thị $(C): y = x^3 - 3x + 2$ tại ba điểm phân biệt.

**Bài 5 (Khối A-2010).** Tìm $m$ để đồ thị hàm số $y = x^3 - 2x^2 + (1 - m)x + m$ cắt trục hoành tại ba điểm phân biệt có hoành độ lần lượt là $x_1, x_2, x_3$ thỏa mãn $x_1^2 + x_2^2 + x_3^2 < 4$.

**Bài 6 (Khối B-2010).** Tìm $m$ để đường thẳng $y = -2x + m$ cắt $(C): y = \dfrac{2x + 1}{x + 1}$ tại hai điểm phân biệt $A, B$ sao cho diện tích tam giác $OAB$ bằng $\sqrt{3}$ (với $O$ là gốc tọa độ).

**Bài 7 (Dự bị, khối D-2010).** Tìm $m$ để đường thẳng $y = m(x + 1)$ cắt $(C): y = -x^3 + 3x^2 - 4$ tại ba điểm phân biệt $M(-1; 0), A, B$ sao cho $MA = 2MB$.

**Bài 8 (Khối A-2011).** Chứng minh rằng với mọi $m$, đường thẳng $y = x + m$ luôn cắt $(C): y = \dfrac{-x + 1}{2x - 1}$ tại hai điểm phân biệt $A$ và $B$. Gọi $k_1, k_2$ là hệ số góc của các tiếp tuyến với $(C)$ tại $A$ và $B$. Tìm $m$ để $k_1 + k_2$ đạt giá trị lớn nhất.

**Bài 9 (Khối D-2011).** Tìm $k$ để đường thẳng $y = kx + 2k + 1$ cắt $(C): y = \dfrac{2x + 1}{x + 1}$ tại hai điểm phân biệt $A, B$ sao cho khoảng cách từ $A, B$ đến trục hoành bằng nhau.

**Bài 10 (Dự bị khối A, A1-2012).** Gọi $(d)$ là đường thẳng đi qua $M(-2; 3)$ và có hệ số góc là $k$. Tìm $k$ để $(d)$ cắt $(C): y = x^3 + 3x^2 - 1$ tại ba điểm phân biệt sao cho các tiếp tuyến của $(C)$ tại ba điểm đó tạo thành một tam giác vuông.
