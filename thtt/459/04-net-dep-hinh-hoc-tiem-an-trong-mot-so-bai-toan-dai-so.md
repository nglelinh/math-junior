---
layout: thtt_article
title: "Nét đẹp hình học tiềm ẩn trong một số bài toán đại số"
slug: "04-net-dep-hinh-hoc-tiem-an-trong-mot-so-bai-toan-dai-so"
section: "Diễn đàn dạy học toán"
author: "Lê Hồ Quý"
issue: 459
month: "09"
year: 2015
magazine_pages: "6–8, tiếp tr. 9"
pages: "6–9"
lang: vi
permalink: /thtt/459/04-net-dep-hinh-hoc-tiem-an-trong-mot-so-bai-toan-dai-so/
---

*LÊ HỒ QUÝ (GV THPT Lê Lợi, Kon Tum)*

Trong Đề thi minh họa – Kỳ thi THPT Quốc gia của Bộ GD&amp;ĐT có một câu tìm giá trị nhỏ nhất của biểu thức khá hay và khó mà cách giải đề xuất là sử dụng phương pháp tọa độ. Bài viết này được xây dựng theo lối tiếp cận trực diện với từng dạng toán, bài toán cụ thể với phân tích định hướng giải và lời giải tường minh. Hy vọng rằng sẽ giúp các bạn thí sinh sẽ tự tin hơn trong Kỳ thi THPT Quốc gia.

## I. GIẢI PT, BPT VÀ HỆ PT

### Thí dụ 1. Giải phương trình:

$$x\sqrt{x + 1} + \sqrt{3 - x} = 2\sqrt{x^2 + 1}.$$

**Phân tích.** Ý tưởng khai thác yếu tố hình học bộc lộ từ vế trái PT được cho dưới dạng: $x \cdot \sqrt{x + 1} + 1 \cdot \sqrt{3 - x}$, từ đó ta liên tưởng đến biểu thức tọa độ của tích vô hướng của hai vectơ trong mặt phẳng tọa độ $Oxy$.

**Lời giải.** ĐK: $-1 \le x \le 3$.

Đặt $\begin{cases} \vec{u} = (x; 1) \\ \vec{v} = (\sqrt{x + 1}; \sqrt{3 - x}). \end{cases}$

PT đã cho có dạng $\vec{u} \cdot \vec{v} = |\vec{u}| |\vec{v}| \Leftrightarrow \vec{u}$ và $\vec{v}$ cùng hướng, hay

$$\frac{x}{1} = \frac{\sqrt{x + 1}}{\sqrt{3 - x}} > 0 \Leftrightarrow \begin{cases} 0 < x < 3 \\ x^2(3 - x) = x + 1 \end{cases} \Leftrightarrow \begin{cases} 0 < x < 3 \\ (x - 1)(x^2 - 2x - 1) = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} 0 < x < 3 \\ \left[\begin{aligned} x &= 1 \\ x &= 1 \pm \sqrt{2} \end{aligned}\right. \end{cases} \Leftrightarrow \left[\begin{aligned} x &= 1 \\ x &= 1 + \sqrt{2}. \end{aligned}\right.$$

Vậy PT đã cho có hai nghiệm là $x = 1;\; x = 1 + \sqrt{2}$. $\blacksquare$

### Thí dụ 2. Giải phương trình:

$$x + \sqrt{2 - x^2} + x\sqrt{2 - x^2} = 3.$$

**Phân tích.** Ý tưởng khai thác yếu tố hình học bộc lộ từ vế trái PT được cho dưới dạng: $1 \cdot x + \sqrt{2 - x^2} \cdot 1 + x \cdot \sqrt{2 - x^2}$, từ đó ta nhớ ngay đến biểu thức tọa độ của tích vô hướng của hai vectơ trong không gian với hệ tọa độ $Oxyz$.

**Lời giải.** ĐK: $-\sqrt{2} \le x \le \sqrt{2}$.

Đặt $\begin{cases} \vec{u} = (x; 1; \sqrt{2 - x^2}) \\ \vec{v} = (1; \sqrt{2 - x^2}; x) \end{cases} \Rightarrow |\vec{u}| = |\vec{v}| = \sqrt{3}$.

PT đã cho tương đương với

$$2(x + \sqrt{2 - x^2} + x\sqrt{2 - x^2}) = 2 \cdot 3 \Leftrightarrow 2\vec{u} \cdot \vec{v} = \vec{u}^2 + \vec{v}^2 \Leftrightarrow (\vec{u} - \vec{v})^2 = 0 \Leftrightarrow \vec{u} = \vec{v}$$

$$\Leftrightarrow \begin{cases} x = 1 \\ 1 = \sqrt{2 - x^2} \\ \sqrt{2 - x^2} = x \end{cases} \Leftrightarrow x = 1 \text{ (thỏa mãn ĐK)}.$$

Vậy PT đã cho có nghiệm là $x = 1$. $\blacksquare$

### Thí dụ 3. Giải bất phương trình:

$$\sqrt{x - 1} + x - 3 \ge \sqrt{2(x - 3)^2 + 2x - 2}. \tag{1}$$

**Phân tích.** Ý tưởng khai thác yếu tố hình học ẩn chứa trong bài toán ở chỗ: vế trái BPT được cho dưới dạng $\sqrt{x - 1} \cdot 1 + (x - 3) \cdot 1$, từ đó giúp ta nhớ đến biểu thức tọa độ của tích vô hướng của hai vectơ trong mặt phẳng với hệ tọa độ $Oxy$.

**Lời giải.** ĐK: $x \ge 1$.

Đặt $\begin{cases} \vec{u} = (x - 3; \sqrt{x - 1}) \\ \vec{v} = (1; 1) \end{cases} \Rightarrow \begin{cases} |\vec{u}| = \sqrt{(x - 3)^2 + x - 1} \\ |\vec{v}| = \sqrt{2}. \end{cases}$

Theo BĐT $\vec{u} \cdot \vec{v} \le |\vec{u}| |\vec{v}|$, ta có

$$\sqrt{x - 1} + x - 3 \le \sqrt{2(x - 3)^2 + 2x - 2}. \tag{2}$$

Từ (1) và (2), suy ra BPT (1) có nghiệm khi và chỉ khi:

$$\sqrt{x - 1} + x - 3 = \sqrt{2(x - 3)^2 + 2x - 2} \Leftrightarrow \vec{u} \cdot \vec{v} = |\vec{u}| |\vec{v}|.$$

Điều này xảy ra khi và chỉ khi $\vec{u}$ và $\vec{v}$ cùng hướng, hay $\vec{u} = k\vec{v}\; (k > 0)$

$$\Leftrightarrow \begin{cases} \sqrt{x - 1} = k \\ x - 3 = k \\ k > 0 \end{cases} \Leftrightarrow \sqrt{x - 1} = x - 3 > 0 \Leftrightarrow \begin{cases} x > 3 \\ x^2 - 7x + 10 = 0 \end{cases} \Leftrightarrow x = 5.$$

Vậy BPT đã cho có nghiệm duy nhất $x = 5$. $\blacksquare$

### Thí dụ 4. Giải bất phương trình:

$$\sqrt{x + 1} + \sqrt{2x - 3} + \sqrt{50 - 3x} \le 12. \tag{1}$$

**Phân tích.** Để ý rằng vế trái của BPT (1) là: $1 \cdot \sqrt{x + 1} + 1 \cdot \sqrt{2x - 3} + 1 \cdot \sqrt{50 - 3x}$, nên ta nghĩ ngay tới biểu thức tọa độ của tích vô hướng của hai vectơ trong không gian với hệ tọa độ $Oxyz$.

**Lời giải.** ĐK: $\dfrac{3}{2} \le x \le \dfrac{50}{3}$.

Đặt $\begin{cases} \vec{u} = (1; 1; 1) \\ \vec{v} = (\sqrt{x + 1}; \sqrt{2x - 3}; \sqrt{50 - 3x}) \end{cases} \Rightarrow \begin{cases} |\vec{u}| = \sqrt{3} \\ |\vec{v}| = 4\sqrt{3}. \end{cases}$

BPT (1) $\Leftrightarrow \vec{u} \cdot \vec{v} \le |\vec{u}| |\vec{v}|$ (2).

Rõ ràng (2) luôn đúng, tức là (1) luôn đúng với mọi $x \in \left[\dfrac{3}{2}; \dfrac{50}{3}\right]$.

Vậy tập nghiệm của BPT đã cho là $\left[\dfrac{3}{2}; \dfrac{50}{3}\right]$. $\blacksquare$

### Thí dụ 5 (Khối A – 2014). Giải hệ phương trình:

$$\begin{cases} x\sqrt{12 - y} + \sqrt{y(12 - x^2)} = 12 & (1) \\ x^3 - 8x - 1 = 2\sqrt{y - 2}. & (2) \end{cases}$$

**Phân tích.** Ý tưởng khai thác yếu tố hình học bộc lộ từ PT đầu của hệ. Vế trái của PT thứ nhất được cho dưới dạng: $x \cdot \sqrt{12 - y} + \sqrt{12 - x^2} \cdot \sqrt{y}$, từ đó ta liên tưởng đến biểu thức tọa độ của tích vô hướng của hai vectơ trong mặt phẳng với hệ tọa độ $Oxy$.

**Lời giải.** ĐK: $-2\sqrt{3} \le x \le 2\sqrt{3};\; 2 \le y \le 12$.

Đặt $\begin{cases} \vec{u} = (x; \sqrt{12 - x^2}) \\ \vec{v} = (\sqrt{12 - y}; \sqrt{y}) \end{cases} \Rightarrow |\vec{u}| = |\vec{v}| = \sqrt{12}$.

PT (1) $\Leftrightarrow 2\left[x\sqrt{12 - y} + \sqrt{y(12 - x^2)}\right] = 2 \cdot 12 \Leftrightarrow 2\vec{u} \cdot \vec{v} = \vec{u}^2 + \vec{v}^2 \Leftrightarrow (\vec{u} - \vec{v})^2 = 0 \Leftrightarrow \vec{u} = \vec{v}$

$$\Rightarrow x = \sqrt{12 - y} \Leftrightarrow \begin{cases} x \ge 0 \\ y = 12 - x^2. \end{cases}$$

Thay $y = 12 - x^2$ vào PT (2), ta được

$$x^3 - 8x - 1 = 2\sqrt{10 - x^2} \Leftrightarrow x^3 - 8x - 3 + 2\left(1 - \sqrt{10 - x^2}\right) = 0$$

$$\Leftrightarrow (x - 3)\left(x^2 + 3x + 1 + \frac{2(x + 3)}{1 + \sqrt{10 - x^2}}\right) = 0$$

$$\Leftrightarrow x = 3 \quad \left(\text{do } x^2 + 3x + 1 + \frac{2(x + 3)}{1 + \sqrt{10 - x^2}} > 0,\; \forall x \ge 0\right).$$

Suy ra $y = 12 - x^2 = 3$ (thỏa mãn điều kiện). Vậy nghiệm của hệ đã cho là $(x; y) = (3; 3)$. $\blacksquare$

### Thí dụ 5b. Giải hệ phương trình:

$$\begin{cases} 4x^2 + 4y^2 + 4z^2 + 17 = 8x + 4y + 16z \\ 3x - 4y + 12z = 12. \end{cases}$$

**Phân tích.**
- Với PT thứ nhất của hệ, ta liên tưởng đến PT một mặt cầu $(S)$ trong không gian với hệ tọa độ $Oxyz$.
- Với PT thứ hai của hệ, ta nghĩ ngay đến PT một mặt phẳng $(P)$ trong không gian với hệ tọa độ $Oxyz$.
- Việc giải hệ PT được quy về bài toán tương đương: Xét sự tương giao của $(S)$ và $(P)$.
- Do khoảng cách từ tâm $I$ của $(S)$ đến $(P)$ bằng bán kính của $(S)$ nên $(P)$ tiếp xúc với $(S)$. Do đó, hệ PT đã cho có nghiệm duy nhất.
- Công việc còn lại là tìm tọa độ tiếp điểm của $(S)$ và $(P)$.

**Lời giải.** Hệ PT đã cho tương đương với

$$\begin{cases} (x - 1)^2 + \left(y - \dfrac{1}{2}\right)^2 + (z - 2)^2 = 1 \\ 3x - 4y + 12z - 12 = 0. \end{cases}$$

Trong không gian với hệ tọa độ $Oxyz$, ta có:
- PT thứ nhất của hệ xác định mặt cầu $(S)$ có tâm $I\left(1; \dfrac{1}{2}; 2\right)$, bán kính $R = 1$.
- PT thứ hai của hệ xác định một mặt phẳng, kí hiệu là $(P)$.

Ta có $d(I, (P)) = \dfrac{|3 - 2 + 24 - 12|}{\sqrt{9 + 16 + 144}} = 1 = R$. Suy ra mặt phẳng $(P)$ tiếp xúc với mặt cầu $(S)$. Do đó hệ PT đã cho có nghiệm duy nhất. Nghiệm của hệ PT là tọa độ của tiếp điểm $A$ giữa mặt phẳng $(P)$ và mặt cầu $(S)$.

Gọi $\Delta$ là đường thẳng đi qua tâm $I$ và vuông góc với $(P)$ thì $\Delta$ có phương trình:

$$\begin{cases} x = 1 + 3t \\ y = \dfrac{1}{2} - 4t \\ z = 2 + 12t. \end{cases}$$

Ta có $A \in \Delta$ nên $A\left(1 + 3t; \dfrac{1}{2} - 4t; 2 + 12t\right)$, $A \in (P)$

$$\Leftrightarrow 3(1 + 3t) - 4\left(\frac{1}{2} - 4t\right) + 12(2 + 12t) - 12 = 0 \Leftrightarrow t = -\frac{1}{13}.$$

Suy ra $A\left(\dfrac{10}{13}; \dfrac{21}{26}; \dfrac{14}{13}\right)$. Vậy hệ PT đã cho có nghiệm duy nhất $(x; y; z) = \left(\dfrac{10}{13}; \dfrac{21}{26}; \dfrac{14}{13}\right)$. $\blacksquare$

## II. CHỨNG MINH BẤT ĐẲNG THỨC, TÌM GIÁ TRỊ LỚN NHẤT VÀ GIÁ TRỊ NHỎ NHẤT CỦA BIỂU THỨC

### Thí dụ 6 (ĐH Khối A – 2003).

Cho $x, y, z$ là ba số dương và $x + y + z \le 1$. Chứng minh rằng

$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.$$

**Phân tích.** Bằng sự "va chạm" và khoanh vùng các dạng toán BĐT, ta phát hiện các biểu thức dạng $\alpha^2 + \beta^2$ ẩn chứa dưới các dấu căn bậc hai, với dấu hiệu này yếu tố hình học dần lộ diện. Điều cần quan tâm là việc lựa chọn tọa độ các vectơ $\vec{u}, \vec{v}$ và $\vec{w}$ thích hợp, khi đó với việc sử dụng BĐT Cauchy cho từng bộ ba số dương $(x; y; z)$, $\left(\dfrac{1}{x}; \dfrac{1}{y}; \dfrac{1}{z}\right)$ thì giả thiết $x + y + z \le 1$ mới có tác dụng.

**Lời giải.** Gọi $P$ là vế trái của BĐT. Đặt $\vec{u} = \left(x; \dfrac{1}{x}\right)$, $\vec{v} = \left(y; \dfrac{1}{y}\right)$, $\vec{w} = \left(z; \dfrac{1}{z}\right)$ thì $P = |\vec{u}| + |\vec{v}| + |\vec{w}| \ge |\vec{u} + \vec{v} + \vec{w}|$, hay

$$P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}.$$

Áp dụng BĐT Cauchy, ta có $x + y + z \ge 3\sqrt[3]{xyz}$; $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge 3\sqrt[3]{\dfrac{1}{xyz}}$.

Do đó $P \ge \sqrt{9t + \dfrac{9}{t}}$, với $t = (\sqrt[3]{xyz})^2$, trong đó $0 < t \le \left(\dfrac{x + y + z}{3}\right)^2 \le \dfrac{1}{9}$.

Xét hàm số $g(t) = 9t + \dfrac{9}{t}$ trên $\left(0; \dfrac{1}{9}\right]$, ta có $g'(t) = 9 - \dfrac{9}{t^2} < 0,\; \forall t \in \left(0; \dfrac{1}{9}\right] \Rightarrow g(t)$ nghịch biến trên $\left(0; \dfrac{1}{9}\right]$. Vậy với $t \in \left(0; \dfrac{1}{9}\right]$ thì

$$g(t) \ge g\left(\frac{1}{9}\right) = 82, \quad \text{hay } P \ge \sqrt{g(t)} \ge \sqrt{82}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{3}$. $\blacksquare$

### Thí dụ 7.

Cho hai số thực $x$ và $y$ không âm thỏa mãn điều kiện $x + y = 1$. Tìm giá trị nhỏ nhất của biểu thức $P = 3\sqrt{1 + 2x^2} + 2\sqrt{40 + 9y^2}$.

**Phân tích.** Nhận thấy biểu thức đã cho là tổng của hai biểu thức. Bằng phép biến đổi đơn giản, ta viết được các biểu thức này dưới dạng $\sqrt{\alpha^2 + \beta^2 + \gamma^2}$, điều này giúp ta liên tưởng đến độ dài của một vectơ trong không gian với hệ tọa độ $Oxyz$.

**Lời giải.** Ta có

$$P = \sqrt{3^2 + (3x)^2 + (3x)^2} + \sqrt{12^2 + 4^2 + (6y)^2}.$$

Đặt $\vec{u} = (3; 3x; 3x)$, $\vec{v} = (12; 4; 6y)$. Ta có:
- $|\vec{u}| = \sqrt{9 + 9x^2 + 9x^2} = 3\sqrt{1 + 2x^2}$;
- $|\vec{v}| = \sqrt{12^2 + 4^2 + 36y^2} = 2\sqrt{40 + 9y^2}$;
- $|\vec{u} + \vec{v}| = \sqrt{15^2 + (3x + 4)^2 + (3x + 6y)^2} = \sqrt{15^2 + 9x^2 + 24x + 16 + (6 - 3x)^2}$ (do $x + y = 1$)
  $= \sqrt{18x^2 - 12x + 277} = \sqrt{2(3x - 1)^2 + 275} \ge 5\sqrt{11}$.

Mặt khác $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}| \Leftrightarrow 3\sqrt{1 + 2x^2} + 2\sqrt{40 + 9y^2} \ge \sqrt{2(3x - 1)^2 + 275} \ge 5\sqrt{11}$.

Đẳng thức xảy ra khi và chỉ khi $\vec{u}$ và $\vec{v}$ cùng hướng. Điều kiện cần để $\vec{u}$ và $\vec{v}$ cùng hướng là

$$\frac{3}{12} = \frac{3x}{4} = \frac{3x}{6y} > 0 \Leftrightarrow x = \frac{1}{3} \text{ và } y = \frac{2}{3}.$$

Kiểm tra trực tiếp ta thấy $P = 5\sqrt{11}$ khi $x = \dfrac{1}{3}$ và $y = \dfrac{2}{3}$. Vậy $\min P = 5\sqrt{11}$. $\blacksquare$

*Nhận xét.* Hình thành được tọa độ các vectơ là chìa khóa của cách giải. Việc tách hai số hạng của tổng chứa trong các dấu căn thành ba số hạng giúp việc xác định tọa độ các vectơ được dễ dàng.

*Bình luận.* Thông qua một số thí dụ ở trên, ta thấy rằng với mỗi bài toán có thể có nhiều cách tiếp cận khác nhau, chẳng hạn như: khai thác tính chất hình học, phương pháp hàm số, vận dụng BĐT trung gian,... Tuy nhiên, với các bài toán này, cách giải khai thác tính chất hình học cho những lời giải gọn gàng và trong sáng.

---

### BÀI TẬP

**1.** Giải các phương trình sau:

a) $\sqrt{x - 2} - \sqrt{4 - x} = x^2 - 6x - 11$;

b) $\sqrt{x^2 - 2x + 5} - \sqrt{x^2 + 2x + 10} = \sqrt{29}$.

**2.** Giải các bất phương trình sau:

a) $\sqrt{x^2 + 2x} + \sqrt{2x - 1} \ge \sqrt{3x^2 + 4x + 1}$;

b) $(3 - x)\sqrt{x - 1} \ge \sqrt{40 - 34x + 10x^2 - x^3}$.

**3.** Giải các hệ phương trình sau:

a) $\begin{cases} \sqrt{x + 1} + \sqrt{y - 1} = 4 \\ \sqrt{x + 6} + \sqrt{y + 4} = 6; \end{cases}$

b) $\begin{cases} x^2 + y^2 + xy + yz = 0 \\ x^2 + x + y + 2yz = 0 \\ 3x^2 + 8y^2 + 8xy + 8yz - 2x - 4z = 2. \end{cases}$

**4.** Cho $x, y, z$ là ba số thực đôi một khác nhau. Chứng minh rằng

$$\frac{|x - y|}{\sqrt{1 + x^2}\sqrt{1 + y^2}} + \frac{|y - z|}{\sqrt{1 + y^2}\sqrt{1 + z^2}} > \frac{|x - z|}{\sqrt{1 + x^2}\sqrt{1 + z^2}}.$$

**5.** Xét số thực $x$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \sqrt{2x^2 - 2x + 1} + \sqrt{2x^2 + (\sqrt{3} + 1)x + 1} + \sqrt{2x^2 - (\sqrt{3} - 1)x + 1}.$$
