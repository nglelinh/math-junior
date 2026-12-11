---
layout: thtt_article
title: "Phương pháp chọn phần tử lớn nhất"
slug: "05-phuong-phap-chon-phan-tu-lon-nhat"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Vũ Đức Cảnh (Hà Nội)"
issue: 244
month: "10"
year: 1997
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/244/05-phuong-phap-chon-phan-tu-lon-nhat/
---

Đối với một số bài toán về các số có vai trò bình đẳng ngang nhau hoặc gần bình đẳng và các bài toán về hàm số trên một đoạn mà nó có giá trị lớn nhất thì việc chọn phần tử lớn nhất, hiểu là số lớn nhất trong các số đó hoặc giá trị lớn nhất của hàm số, có thể làm cho giả thiết của bài toán được sáng tỏ thêm hay như được "cho thêm giả thiết". Từ đó ta có thể thu được một lời giải đơn giản, rõ ràng.

Sau đây là một số ví dụ minh họa.

## Các ví dụ minh họa

### Ví dụ 1
Cho $a, b, c$ là $3$ số thực thỏa mãn các điều kiện: $0 \le a, b, c \le 1$ và $a + b + c = 2$. Chứng minh rằng:
$$ab + bc + ca \ge 2abc + \frac{20}{27}.$$

**Giải:** Không mất tính tổng quát, ta có thể giả sử $a = \max\{a, b, c\}$. Khi đó $2 = a + b + c \le 3a$, suy ra $\dfrac{2}{3} \le a \le 1$. Do đó, ta có:
$$ab + bc + ca - 2abc = a(b + c) + bc(1 - 2a) \ge a(2 - a) + \left(\frac{b + c}{2}\right)^2(1 - 2a)$$
(vì $1 - 2a < 0$ và $bc \le \left(\dfrac{b+c}{2}\right)^2$), hay:
$$ab + bc + ca - 2abc \ge a(2 - a) + \left(\frac{2 - a}{2}\right)^2(1 - 2a) = \frac{20}{27} + \frac{(3a - 2)^2(7 - 6a)}{108} \ge \frac{20}{27}.$$
Từ đó ta có điều phải chứng minh.

### Ví dụ 2
Cho $3$ số $a, b, c$ thỏa mãn $0 \le a, b, c \le 2$ và $a + b + c = 3$. Chứng minh rằng:
$$a^3 + b^3 + c^3 \le 9.$$

**Giải:** Vai trò của $a, b, c$ là như nhau trong bài toán nên ta có thể coi $a = \max\{a, b, c\}$. Khi đó $3 = a + b + c \le 3a$, suy ra $1 \le a \le 2$. Do đó, ta có:
$$a^3 + b^3 + c^3 \le a^3 + \big[b^3 + c^3 + 3bc(b + c)\big] = a^3 + (b + c)^3 = a^3 + (3 - a)^3,$$
suy ra:
$$a^3 + b^3 + c^3 \le 9a^2 - 27a + 27 = 9 + 9(a - 1)(a - 2) \le 9.$$
Từ đó ta có điều phải chứng minh.

### Ví dụ 3
Cho $a, b, c$ là $3$ số tùy ý thuộc đoạn $[1;\; 3]$ thỏa mãn $a + b + c = 6$ *(bản in gốc in nhầm là $a + b + c = 0$)*. Chứng minh rằng:
$$a^2 + b^2 + c^2 \le 14.$$

**Giải:** Vai trò của $a, b, c$ là như nhau nên ta có thể giả sử $a = \max\{a, b, c\}$. Khi đó $6 = a + b + c \le 3a$, suy ra $2 \le a \le 3$. Do đó, ta có:
$$a^2 + b^2 + c^2 \le a^2 + b^2 + c^2 + 2(b - 1)(c - 1) = a^2 + (b + c)^2 + 2[1 - (b + c)] = a^2 + (6 - a)^2 + 2[1 - (6 - a)].$$
Suy ra:
$$a^2 + b^2 + c^2 \le 2a^2 - 10a + 26 = 14 + 2(a - 2)(a - 3) \le 14.$$
Từ đó ta có điều phải chứng minh.

### Ví dụ 4
Cho $x, y$ là $2$ số thực dương. Chứng minh rằng luôn tồn tại $1$ trong $3$ số $x,\; y,\; \dfrac{2}{x^2} + \dfrac{3}{y}$ có giá trị không nhỏ hơn $2$.

**Giải:** Gọi $M$ là giá trị lớn nhất trong $3$ số $x,\; y,\; \dfrac{2}{x^2} + \dfrac{3}{y}$.

Giả sử $M < 2$, thì $0 < x \le M < 2$ và $0 < y \le M < 2$. Từ đó suy ra:
$$M \ge \frac{2}{x^2} + \frac{3}{y} > \frac{2}{4} + \frac{3}{2} = 2, \quad \text{nên } M > 2.$$
Điều mâu thuẫn trên chứng tỏ điều mà ta vừa giả sử là sai. Vậy $M \ge 2$ và ta có điều phải chứng minh.

### Ví dụ 5 *(đề số 100)*
Cho $0 \le a, b, c \le 1$. Chứng minh rằng có ít nhất một trong số các bất đẳng thức sau đây là sai:
$$a(1 - b) > \frac{1}{4};\qquad b(1 - c) > \frac{1}{4};\qquad c(1 - a) > \frac{1}{4}.$$

**Giải:** Giả sử $a = \max\{a, b, c\}$, suy ra $0 \le c \le a$ nên:
$$c(1 - a) \le c(1 - c) = \frac{1}{4} - \left(c - \frac{1}{2}\right)^2 \le \frac{1}{4},$$
điều này có nghĩa là bất đẳng thức $c(1 - a) > \dfrac{1}{4}$ là sai. Vậy ta có điều phải chứng minh.

### Ví dụ 6 *(đề số 137)*
Tìm $a, b, c$ để $|4x^3 + ax^2 + bx + c| \le 1$ với mọi $x \in [-1;\; 1]$.

**Giải:** Giả sử tồn tại $a, b, c$ thỏa mãn điều kiện bài toán.

Đặt $f(x) = 4x^3 + ax^2 + bx + c$ và $M = \max\limits_{x \in [-1;\; 1]} |f(x)|$. Khi đó, ta có:
$$6M \ge |f(1)| + |f(-1)| + 2\left|f\left(\frac{1}{2}\right)\right| + 2\left|f\left(-\frac{1}{2}\right)\right| \ge \left|f(1) - f(-1) - 2f\left(\frac{1}{2}\right) + 2f\left(-\frac{1}{2}\right)\right| = 6.$$

Suy ra $M \ge 1$. Dấu đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} |f(1)| = |f(-1)| = \left|f\left(\dfrac{1}{2}\right)\right| = \left|f\left(-\dfrac{1}{2}\right)\right| = M = 1, \\[6pt] f(1),\; -f(-1),\; -f\left(\dfrac{1}{2}\right),\; f\left(-\dfrac{1}{2}\right) \text{ từng đôi một có tích không âm} \end{cases}$$
$$\Leftrightarrow \left[\begin{aligned} &f(1) = -f(-1) = -f\left(\frac{1}{2}\right) = f\left(-\frac{1}{2}\right) = 1 \\ &f(1) = -f(-1) = -f\left(\frac{1}{2}\right) = f\left(-\frac{1}{2}\right) = -1 \end{aligned}\right. \Leftrightarrow \begin{cases} a = c = 0, \\ b = -3. \end{cases}$$

Mặt khác, từ giả thiết suy ra $M \le 1$. Do đó, phải có $M = 1$ và phải xảy ra dấu đẳng thức trong dãy bất đẳng thức trên, tức là $a = c = 0$ và $b = -3$. Với $a = c = 0$ và $b = -3$ thì với mọi $x \in [-1;\; 1]$ ta có thể đặt $x = \cos\alpha$. Khi đó:
$$|4x^3 + ax^2 + bx + c| = |4x^3 - 3x| = |4\cos^3\alpha - 3\cos\alpha| = |\cos 3\alpha| \le 1.$$

Vậy các giá trị cần tìm là $a = c = 0$ và $b = -3$.

### Ví dụ 7 *(đề số 141)*
Xác định tham số $a$ để giá trị lớn nhất của hàm số $y = |3x^2 - 6x + 2a - 1|$ với $-2 \le x \le 3$ đạt giá trị nhỏ nhất.

**Giải:** Đặt $f(x) = 3x^2 - 6x + 2a - 1$. Gọi $M$ là giá trị lớn nhất của hàm số $y = |f(x)|$ với $-2 \le x \le 3$. Ta có:
$$2M \ge |f(-2)| + |f(1)| \ge |f(-2) - f(1)| = 27.$$

Suy ra $M \ge \dfrac{27}{2}$ và dấu bằng xảy ra khi và chỉ khi:
$$\begin{cases} |f(-2)| = |f(1)| = M = \dfrac{27}{2} \\ f(-2)\cdot[-f(1)] \ge 0 \end{cases} \Leftrightarrow \left[\begin{aligned} f(-2) &= -f(1) = \frac{27}{2} \\ f(-2) &= -f(1) = -\frac{27}{2} \end{aligned}\right. \Leftrightarrow a = -\frac{19}{4}.$$

Khi $a = -\dfrac{19}{4}$ thì $M = \max\{|f(-2)|,\; |f(1)|,\; |f(3)|\} = \dfrac{27}{2}$. Vậy giá trị của $a$ cần tìm là $a = -\dfrac{19}{4}$.

### Ví dụ 8 *(Đại học Ngoại thương Hà Nội – 1996)*
Tìm $a, b$ sao cho $|8x^4 + ax^2 + b| \le 1$ với mọi $x \in [-1;\; 1]$.

**Giải:** Xét hàm số $f(x) = 8x^4 + ax^2 + b$. Dễ thấy rằng tồn tại $\max\limits_{x \in [-1;\; 1]} |f(x)| = M$ và theo giả thiết thì $M \le 1$. Do $M = \max\limits_{x \in [-1;\; 1]} |f(x)|$ nên:
$$M \ge |f(0)|,\qquad M \ge |f(1)|, \qquad M \ge \left|f\left(\frac{\sqrt{2}}{2}\right)\right|.$$

Do đó, ta có:
$$4 \ge 4M \ge |f(1)| + |f(0)| + \left|-2f\left(\frac{\sqrt{2}}{2}\right)\right| \ge \left|f(1) + f(0) - 2f\left(\frac{\sqrt{2}}{2}\right)\right| = 4.$$

Suy ra phải xảy ra dấu đẳng thức trong dãy bất đẳng thức trên:
$$\Leftrightarrow \begin{cases} |f(1)| = |f(0)| = \left|f\left(\dfrac{\sqrt{2}}{2}\right)\right| = 1 \\ f(1),\; f(0) \text{ và } -f\left(\dfrac{\sqrt{2}}{2}\right) \text{ cùng dấu} \end{cases}$$
(quy ước số $0$ có thể mang dấu $+$ hoặc dấu $-$),
$$\Leftrightarrow \left[\begin{aligned} &f(1) = f(0) = -f\left(\frac{\sqrt{2}}{2}\right) = 1 \\ &f(1) = f(0) = -f\left(\frac{\sqrt{2}}{2}\right) = -1 \end{aligned}\right. \Leftrightarrow \begin{cases} a = -8, \\ b = 1. \end{cases}$$

Với $a = -8,\; b = 1$ thì $f(x) = 8x^4 - 8x^2 + 1$. Với mỗi $x \in [-1;\; 1]$, đặt $\alpha = \arccos x$, ta có $x = \cos\alpha$ và:
$$|f(x)| = |8\cos^4\alpha - 8\cos^2\alpha + 1| = |\cos 4\alpha| \le 1.$$

Vậy giá trị cần tìm là $a = -8,\; b = 1$.

## Bài tập luyện tập

Cuối cùng, xin gửi các bạn một số bài toán để luyện tập phương pháp đã nêu:

1. **Bài 1.** Cho $3$ số $a, b, c$ thỏa mãn điều kiện $1 \le a, b, c \le 3$ và $a + b + c = 6$. Chứng minh rằng $a^3 + b^3 + c^3 \le 36$.
2. **Bài 2.** Cho $0 \le a, b, c \le 1$. Chứng minh rằng ít nhất một trong số các bất đẳng thức sau đây là sai:
   $$a(1 - b)^2 > \frac{4}{27};\qquad b(1 - c)^2 > \frac{4}{27};\qquad c(1 - a)^2 > \frac{4}{27}.$$
3. **Bài 3.** Chứng minh rằng với mọi $a, b$ luôn tồn tại $c \in [-1;\; 1]$ sao cho $|2c^2 + ac + b| \ge 1$.
4. **Bài 4.** Tìm $m$ để giá trị lớn nhất của hàm số $y = |x^2 - 4x + m|$ với $x \in [1;\; 4]$ đạt giá trị nhỏ nhất.
