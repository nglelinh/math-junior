---
layout: thtt_article
title: "Tiếp tuyến của đồ thị hàm số"
slug: "05-tiep-tuyen-cua-do-thi-ham-so"
section: "Chuẩn bị thi vào đại học"
author: "Lê Hồ Quý (GV THPT Duy Tân, Kon Tum), Phạm Lê Thành Đạt (GV THPT Lê Lợi, Kon Tum)"
issue: 420
month: "06"
year: 2012
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/420/05-tiep-tuyen-cua-do-thi-ham-so/
---

## I. Kiến thức cần nhớ

### 1. Ý nghĩa hình học của đạo hàm

Cho hàm số $y = f(x)$ có đồ thị $(C)$, một điểm $M_0$ cố định thuộc $(C)$ có hoành độ $x_0$. Khi đó $f'(x_0)$ bằng hệ số góc của tiếp tuyến của $(C)$ tại điểm $M_0(x_0; f(x_0))$.

### 2. Phương trình tiếp tuyến

Phương trình tiếp tuyến với đồ thị $(C)$ của hàm số $y = f(x)$ tại điểm $M_0(x_0; y_0)$ là

$$y = f'(x_0)(x - x_0) + y_0, \quad (\text{với } y_0 = f(x_0)). \quad (*)$$

### 3. Điều kiện tiếp xúc

Đường thẳng $y = kx + b$ tiếp xúc với đường cong $y = f(x)$ khi và chỉ khi hệ PT

$$\begin{cases} f(x) = kx + b \\ f'(x) = k \end{cases}$$

có nghiệm. Khi đó nghiệm của hệ là hoành độ tiếp điểm của hai đường trên.

---

## II. Một số dạng toán

### Dạng 1. Viết phương trình tiếp tuyến với đồ thị hàm số

**Bài toán 1.** *Viết phương trình tiếp tuyến với đồ thị hàm số $y = f(x)$ tại điểm $M$ thuộc đồ thị.*

**Cách giải.** Để giải các bài toán loại này ta cần tìm tọa độ tiếp điểm $M(x_0; y_0)$ và hệ số góc $f'(x_0)$, sau đó sử dụng công thức $(*)$.

**Thí dụ 1.** *Viết phương trình tiếp tuyến với đồ thị $(C)$ của hàm số $y = x^3 - 6x^2 + 9x - 2$ tại điểm $M$ thuộc $(C)$, biết rằng $M$ cùng với hai điểm cực trị của $(C)$ tạo thành một tam giác có diện tích bằng $6$.*

**Lời giải.** Ta có $y' = 3x^2 - 12x + 9$. Đồ thị $(C)$ có điểm cực tiểu là $A(3; -2)$, điểm cực đại là $B(1; 2)$. Giả sử $M(x_0; x_0^3 - 6x_0^2 + 9x_0 - 2) \in (C)$ (với $x_0 \ne 3$, $x_0 \ne 1$).

PT đường thẳng $AB$: $2x + y - 4 = 0$. Ta có

$$S_{ABM} = \frac{1}{2}AB \cdot d(M, AB) = 6$$

$$\Leftrightarrow \frac{1}{2}\sqrt{2^2 + (-4)^2}\cdot\frac{|2x_0 + x_0^3 - 6x_0^2 + 9x_0 - 2 - 4|}{\sqrt{2^2 + 1^2}} = 6$$

$$\Leftrightarrow |x_0^3 - 6x_0^2 + 11x_0 - 6| = 6 \Leftrightarrow x_0 = 0 \text{ hoặc } x_0 = 4.$$

Suy ra $M(0; -2)$ hoặc $M(4; 2)$.

- PT tiếp tuyến với $(C)$ tại $M(0; -2)$ là $y = y'(0)(x - 0) - 2 \Leftrightarrow y = 9x - 2$.
- PT tiếp tuyến với $(C)$ tại $M(4; 2)$ là $y = y'(4)(x - 4) + 2 \Leftrightarrow y = 9x - 34. \quad \blacksquare$

---

**Bài toán 2.** *Viết phương trình tiếp tuyến với đồ thị hàm số $y = f(x)$ biết hệ số góc $k$ cho trước.*

**Cách giải.** Giả sử hoành độ tiếp điểm là $x_0$. Giải PT $f'(x_0) = k$ (với ẩn $x_0$) tìm được $x_0$. Khi đó PT tiếp tuyến cần tìm có dạng $y = k(x - x_0) + f(x_0)$.

**Thí dụ 2.** *Viết phương trình tiếp tuyến với đồ thị hàm số $y = \dfrac{x + 1}{x + 2}$, biết rằng tiếp tuyến đó cắt tiệm cận đứng, tiệm cận ngang lần lượt tại $A, B$ sao cho tam giác $IAB$ cân, với $I$ là giao điểm của hai đường tiệm cận.*

**Lời giải.** Vì tam giác $IAB$ cân tại $I$ nên tiếp tuyến phải song song với một trong hai đường thẳng có PT $y = x$ hoặc $y = -x$.

Ta có $y' = \dfrac{1}{(x + 2)^2} > 0$, $\forall x \ne -2$. Nếu $M(x_0; y_0)$ là tiếp điểm thì

$$y'(x_0) = 1 \Leftrightarrow \frac{1}{(x_0 + 2)^2} = 1 \Leftrightarrow x_0 = -1 \text{ hoặc } x_0 = -3.$$

Có hai tiếp tuyến thỏa mãn đề bài là $y = x + 1$; $y = x + 5. \quad \blacksquare$

---

**Bài toán 3.** *Viết phương trình tiếp tuyến với đồ thị hàm số $y = f(x)$, biết rằng tiếp tuyến đó đi qua điểm $M(x_0; y_0)$.*

**Cách giải.** Lược đồ chung để giải bài toán này như sau:

- Sử dụng mệnh đề về điều kiện tiếp xúc của hai đường đã trình bày trong phần kiến thức cần nhớ.
- Quy về Bài toán 1 (tức là quy về tìm tọa độ tiếp điểm của tiếp tuyến với đồ thị).

**Thí dụ 3.** *Viết phương trình tiếp tuyến với đồ thị $(C)$ của hàm số $y = x^4 - 4x^2 + 4$, biết rằng tiếp tuyến đó đi qua điểm $M(0; 4)$.*

**Lời giải.** Đường thẳng $d$ đi qua $M$ với hệ số góc $k$ có PT $y = k(x - 0) + 4 \Leftrightarrow y = kx + 4$.

Đường thẳng $d$ tiếp xúc với đồ thị $(C)$ khi và chỉ khi hệ sau có nghiệm

$$\begin{cases} x^4 - 4x^2 + 4 = kx + 4 \\ 4x^3 - 8x = k. \end{cases}$$

Thay $k$ từ PT thứ hai vào PT đầu của hệ và thu gọn, ta được

$$3x^4 - 4x^2 = 0 \Leftrightarrow x = 0 \text{ hoặc } x = \frac{-2}{\sqrt{3}} \text{ hoặc } x = \frac{2}{\sqrt{3}}.$$

Có ba tiếp tuyến thỏa mãn với PT là

$$y = 4; \quad y = -\frac{16\sqrt{3}}{9}x + 4; \quad y = \frac{16\sqrt{3}}{9}x + 4. \quad \blacksquare$$

---

### Dạng 2. Tìm các điểm trên đồ thị sao cho tiếp tuyến tại đó thỏa mãn tính chất cho trước

**Thí dụ 4.** *Cho hàm số $y = \dfrac{2x - 3}{x - 2}$ có đồ thị $(C)$. Gọi $I$ là giao điểm hai đường tiệm cận của $(C)$. Tìm các điểm $M$ trên $(C)$ để tiếp tuyến với $(C)$ tại $M$ cắt tiệm cận đứng, tiệm cận ngang của $(C)$ lần lượt tại $A$ và $B$ sao cho đường tròn ngoại tiếp tam giác $IAB$ có diện tích nhỏ nhất.*

**Lời giải.** Ta có $y' = \dfrac{-1}{(x - 2)^2}$, $\forall x \ne 2$. Giả sử $M\left(x_0; \dfrac{2x_0 - 3}{x_0 - 2}\right) \in (C)$.

PT tiếp tuyến với $(C)$ tại $M$ có dạng

$$y = \frac{-1}{(x_0 - 2)^2}(x - x_0) + \frac{2x_0 - 3}{x_0 - 2}.$$

Khi đó $A\left(2; \dfrac{2x_0 - 2}{x_0 - 2}\right)$, $B(2x_0 - 2; 2)$.

Nhận thấy $\dfrac{x_A + x_B}{2} = \dfrac{2 + 2x_0 - 2}{2} = x_0$, nên $M$ là trung điểm của $AB$.

Ta có $I(2; 2)$ và tam giác $IAB$ vuông tại $I$ nên đường tròn ngoại tiếp tam giác $IAB$ có diện tích là

$$S = \pi \cdot IM^2 = \pi\left((x_0 - 2)^2 + \left(\frac{2x_0 - 3}{x_0 - 2} - 2\right)^2\right) = \pi\left((x_0 - 2)^2 + \frac{1}{(x_0 - 2)^2}\right) \ge 2\pi \quad (\text{BĐT Cauchy}).$$

Đẳng thức xảy ra khi và chỉ khi $(x_0 - 2)^2 = \dfrac{1}{(x_0 - 2)^2} \Leftrightarrow x_0 = 1$ hoặc $x_0 = 3$.

Vậy có hai điểm cần tìm là $M_1(1; 1)$ và $M_2(3; 3). \quad \blacksquare$

---

**Thí dụ 5.** *Cho hàm số $y = \dfrac{2x - 1}{x - 1}$ có đồ thị $(C)$. Gọi $I$ là giao điểm hai đường tiệm cận của $(C)$. Tìm trên $(C)$ điểm $M$ sao cho tiếp tuyến của $(C)$ tại đó vuông góc với đường thẳng $IM$.*

**Lời giải.** Ta có $y' = \dfrac{-1}{(x - 1)^2}$, $\forall x \ne 1$. Giao điểm hai đường tiệm cận là $I(1; 2)$. Giả sử $M\left(x_0; 2 + \dfrac{1}{x_0 - 1}\right) \in (C)$. Khi đó, hệ số góc của tiếp tuyến $\Delta$ với $(C)$ tại $M$ là $k_1 = \dfrac{-1}{(x_0 - 1)^2}$. Ta có $\overrightarrow{IM} = \left(x_0 - 1; \dfrac{1}{x_0 - 1}\right)$ nên đường thẳng $IM$ có hệ số góc $k_2 = \dfrac{1}{(x_0 - 1)^2}$.

$$IM \perp \Delta \Leftrightarrow k_1 \cdot k_2 = -1 \Leftrightarrow (x_0 - 1)^4 = 1 \Leftrightarrow x_0 = 0 \text{ hoặc } x_0 = 2.$$

Vậy có hai điểm cần tìm là $M_1(0; 1)$ và $M_2(2; 3). \quad \blacksquare$

---

### Dạng 3. Bài toán liên quan đến số tiếp tuyến của đồ thị hàm số

**Thí dụ 6.** *Cho hàm số $y = x^3 - 3x$ có đồ thị $(C)$. Tìm những điểm trên đường thẳng $y = 2$ mà từ đó kẻ đúng ba tiếp tuyến đến $(C)$.*

**Lời giải.** Ta có $y' = 3x^2 - 3$. Giả sử $M(x_0; 2)$ thuộc đường thẳng $y = 2$. Đường thẳng $d$ đi qua $M$ với hệ số góc $k$ có PT $y = k(x - x_0) + 2$.

$d$ tiếp xúc với $(C)$ khi và chỉ khi hệ sau có nghiệm

$$\begin{cases} x^3 - 3x = k(x - x_0) + 2 \\ 3x^2 - 3 = k. \end{cases}$$

Thay $k$ từ PT thứ hai vào PT đầu của hệ và thu gọn, ta được

$$(x + 1)\big(2x^2 - (3x_0 + 2)x + 3x_0 + 2\big) = 0 \quad (1)$$

$$\Leftrightarrow \left[\begin{array}{ll} x = -1 \\ f(x) = 2x^2 - (3x_0 + 2)x + 3x_0 + 2 = 0. & (2) \end{array}\right.$$

Yêu cầu bài toán tương đương với PT (1) có ba nghiệm phân biệt, tức là PT (2) có hai nghiệm phân biệt khác $-1$. Điều này xảy ra khi và chỉ khi

$$\begin{cases} \Delta = 9x_0^2 - 12x_0 - 12 > 0 \\ f(-1) = 6(x_0 + 1) \ne 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x_0 > 2 \\ x_0 < -\dfrac{2}{3}. \end{array}\right. \quad (3)$$

Vậy $M(x_0; 2)$ (với $x_0$ thỏa mãn (3)) là các điểm cần tìm trên đường thẳng $y = 2. \quad \blacksquare$

---

### Dạng 4. Tìm điều kiện của tham số để hai đường tiếp xúc nhau

**Thí dụ 7.** *Gọi $(C_m)$ là đồ thị của hàm số $y = 2x^3 - 3(m + 3)x^2 + 18mx - 8$ ($m$ là tham số). Tìm $m$ để đồ thị $(C_m)$ tiếp xúc với trục hoành.*

**Lời giải.** Ta có $y' = 6x^2 - 6(m + 3)x + 18m$. $(C_m)$ tiếp xúc với trục hoành khi và chỉ khi hệ sau có nghiệm

$$\begin{cases} 2x^3 - 3(m + 3)x^2 + 18mx - 8 = 0 \\ 6x^2 - 6(m + 3)x + 18m = 0. \end{cases}$$

Nhận thấy PT thứ hai của hệ có hai nghiệm $x = 3$; $x = m$.

- Với $x = 3$, thay vào PT đầu của hệ, ta được $54 - 27(m + 3) + 54m - 8 = 0 \Leftrightarrow m = \dfrac{35}{27}$.
- Với $x = m$, thay vào PT đầu của hệ và thu gọn, ta được
  $$(m - 1)(m^2 - 8m - 8) = 0 \Leftrightarrow m = 1 \text{ hoặc } m = 4 + 2\sqrt{6} \text{ hoặc } m = 4 - 2\sqrt{6}.$$

Vậy có bốn giá trị cần tìm của $m$ là $\dfrac{35}{27}$; $1$; $4 + 2\sqrt{6}$; $4 - 2\sqrt{6}. \quad \blacksquare$

---

## Bài tập

1. Viết phương trình tiếp tuyến với đồ thị hàm số $y = \dfrac{x}{x - 1}$, sao cho khoảng cách từ tâm đối xứng của đồ thị hàm số đến tiếp tuyến đó là lớn nhất.
2. Viết phương trình tiếp tuyến với đồ thị hàm số $y = \dfrac{x + 2}{2x + 3}$. Biết rằng tiếp tuyến đó cắt trục $Ox, Oy$ lần lượt tại $A, B$ phân biệt sao cho tam giác $OAB$ cân tại $O$.
3. Viết phương trình tiếp tuyến với đồ thị hàm số $y = -4x^3 + 3x$, biết rằng tiếp tuyến đó đi qua điểm $M(1; 3)$.
4. Cho hàm số $y = \dfrac{x + 1}{x - 1}$ có đồ thị $(C)$. Tìm điểm $M$ trên $(C)$ sao cho tiếp tuyến của đồ thị tại $M$ tạo với hai đường tiệm cận một tam giác có chu vi nhỏ nhất.
5. Cho hàm số $y = x^3 - 3x$ có đồ thị $(C)$. Tìm trên đường thẳng $x = 2$ các điểm mà từ đó kẻ đúng ba tiếp tuyến đến $(C)$.
6. Gọi $(C_m)$ là đồ thị của hàm số $y = \dfrac{(m - 1)x + m}{x - m}$ ($m$ là tham số). Chứng minh rằng với mọi $m \ne 0$, họ đồ thị $(C_m)$ luôn tiếp xúc với một đường thẳng cố định.
