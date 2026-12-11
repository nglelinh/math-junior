---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán trường Đại học Xây dựng năm 1997"
slug: "11-de-thi-tuyen-sinh-dai-hoc-xay-dung-1997"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 249
month: "03"
year: 1998
magazine_pages: "20–21"
pages: "20–21"
lang: vi
permalink: /thtt/249/11-de-thi-tuyen-sinh-dai-hoc-xay-dung-1997/
---

*(Thời gian làm bài 180 phút)*

## Đề thi

**Câu I.** Cho hàm số:
$$y = \frac{mx^2 + (2 - m^2)x - 2m - 1}{x - m} \qquad (1)$$
với $m$ là tham số.
1) Khảo sát sự biến thiên và vẽ đồ thị hàm số (1) khi $m = -1$. Từ đó hãy suy ra đồ thị hàm số:
$$y_1 = \left|\frac{-x^2 - x + 1}{-x + 1}\right|.$$
2) Tìm giá trị của $m$ để hàm số (1) có cực trị. Chứng minh rằng với $m$ tìm được, trên đồ thị hàm số (1) luôn tìm được hai điểm mà tiếp tuyến với đồ thị tại hai điểm đó vuông góc với nhau.

**Câu II.**
1) Giải bất phương trình:
$$\frac{\sqrt{-3x^2 + x + 4} + 2}{x} < 2.$$
2) Giải hệ phương trình:
$$\begin{cases}
(2x + y)^2 - 5(4x^2 - y^2) + 6(2x - y)^2 = 0 \\
2x + y + \dfrac{1}{2x - y} = 3.
\end{cases}$$

**Câu III.**
1) Giải phương trình:
$$\frac{\sin^4 2x + \cos^4 2x}{\operatorname{tg}\left(\frac{\pi}{4} - x\right)\operatorname{tg}\left(\frac{\pi}{4} + x\right)} = \cos^4 4x.$$
2) Cho $\sin x + \sin y + \sin z = 0$. Tìm giá trị lớn nhất, bé nhất của biểu thức:
$$P = \sin^2 x + \sin^4 y + \sin^6 z.$$

**Câu IV.** Hãy tính thể tích vật thể tròn xoay tạo nên khi ta quay quanh trục $Ox$ hình phẳng giới hạn bởi các đường:
$$y = x\ln x,\quad y = 0,\quad x = 1,\quad x = e \quad (1 \le x \le e).$$

**Câu V.** Cho hai đường thẳng $(d)$ và $(\Delta)$, biết phương trình của chúng như sau:
$$(d):\; \begin{cases} 2x - y - 11 = 0 \\ x - y - z + 5 = 0 \end{cases}, \qquad (\Delta):\; \frac{x - 5}{2} = \frac{y - 2}{1} = \frac{z - 6}{3}.$$
1) Xác định véctơ chỉ phương của đường thẳng $(d)$.
2) Chứng minh rằng hai đường thẳng $(d)$ và $(\Delta)$ cùng thuộc một mặt phẳng, viết phương trình mặt phẳng đó.
3) Viết phương trình chính tắc hình chiếu song song của $(d)$ theo phương $(\Delta)$ lên mặt phẳng $3x - 2y - 2z - 1 = 0$. *(Bản in gốc đề bài in thiếu $-2z$, đáp án dùng đúng mặt phẳng $3x - 2y - 2z - 1 = 0$.)*

## Đáp án

### Câu I (2,5 điểm)

**1) a)** Với $m = -1$:
$$y = \frac{-x^2 + x + 1}{x + 1} = -x + 2 - \frac{1}{x + 1}.$$
- **MXĐ:** $\forall x \ne -1$.
- **Chiều biến thiên:** $y' = \dfrac{-x^2 - 2x}{(x + 1)^2}$.
Vậy $y' = 0$ và đổi dấu qua các giá trị $x_1 = -2$ và $x_2 = 0$; $y_{\text{CT}} = y(-2) = 5$, $y_{\text{CĐ}} = y(0) = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-11-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên của hàm số y = (-x^2 + x + 1)/(x + 1)">
  <figcaption>Bảng biến thiên (Câu I.1)</figcaption>
</figure>

- Tiệm cận đứng $x = -1$ và tiệm cận xiên $y = -x + 2$.
- Đồ thị bạn đọc tự vẽ.

**b)** Gọi hàm số vừa khảo sát là $y = f(x)$ thì $y_1 = |f(-x)|$. Trước hết vẽ đồ thị $y_2 = f(-x)$ bằng cách đối xứng đồ thị $y = f(x)$ qua trục $Oy$. Ta có:
$$y_1 = |y_2| = \begin{cases} y_2 & \text{nếu } y_2 \ge 0 \\ -y_2 & \text{nếu } y_2 < 0. \end{cases}$$
Do đó đồ thị $y_1 = \left|\dfrac{-x^2 - x + 1}{-x + 1}\right|$ gồm hai phần:
- *Phần 1:* Phần đồ thị $y_2 = f(-x)$ từ trục $Ox$ trở lên.
- *Phần 2:* Đối xứng phần đồ thị $y_2 = f(-x)$ ở phía dưới trục $Ox$ qua $Ox$. *(Bạn đọc tự thực hiện phép vẽ đồ thị).*

**2)** Với $m = 0$, $y = \dfrac{2x - 1}{x}$ hàm số không có cực trị.
Xét $m \ne 0$:
$$y' = \frac{mx^2 - 2m^2 x + m^3 + 1}{(x - m)^2}.$$
Hàm $y$ có cực trị khi và chỉ khi $mx^2 - 2m^2 x + m^3 + 1 = 0$ có 2 nghiệm phân biệt (khi đó $y'$ đổi dấu nếu $x$ biến thiên qua các nghiệm):
$$\Delta' = -m > 0 \Leftrightarrow m < 0.$$

Khi $m < 0$, phương trình $y' = 0$ có 2 nghiệm phân biệt $x_1 < x_2$. Xét tiếp tuyến bất kì với đồ thị hàm số (1) tại tiếp điểm có hoành độ $x_0$ nằm ngoài khoảng $(x_1, x_2)$. Khi đó bài toán dẫn đến phải chứng minh tồn tại $x$ sao cho $y'(x_0) y'(x) = -1$:
$$y'(x_0)\frac{mx^2 - 2m^2 x + m^3 + 1}{(x - m)^2} = -1 \Leftrightarrow y'(x_0)\left(m + \frac{1}{(x - m)^2}\right) = -1.$$
Do $m < 0$ và $x_0$ nằm ngoài khoảng $(x_1, x_2)$ nên $y'(x_0) < 0$ (cùng dấu với $m$), suy ra:
$$\frac{1}{(x - m)^2} = -\frac{1}{y'(x_0)} - m$$
có nghiệm $x$ vì vế phải dương: $-\dfrac{1}{y'(x_0)} - m > 0$.

### Câu II (2,0 điểm)

**1)** Điều kiện để bất phương trình có nghĩa:
$$\begin{cases} -3x^2 + x + 4 \ge 0 \\ x \ne 0 \end{cases} \Leftrightarrow -1 \le x < 0 \;\text{ hoặc }\; 0 < x \le \frac{4}{3}.$$
- Xét $-1 \le x < 0$: Do tử $> 0$ nên bất phương trình đúng với mọi $-1 \le x < 0$.
- Xét $0 < x \le \frac{4}{3}$: Bất phương trình tương đương với:
$$\sqrt{-3x^2 + x + 4} + 2 < 2x \Leftrightarrow \sqrt{-3x^2 + x + 4} < 2(x - 1).$$
Vế phải $2(x - 1) > 0$, vậy ta chỉ cần tìm nghiệm bất phương trình trong khoảng $1 < x \le \frac{4}{3}$. Do 2 vế đều không âm, bình phương 2 vế ta được:
$$-3x^2 + x + 4 < 4(x - 1)^2 \Leftrightarrow 7x^2 - 9x > 0 \Leftrightarrow x < 0 \text{ hoặc } x > \frac{9}{7}.$$
Kết hợp với $1 < x \le \frac{4}{3} \Rightarrow \frac{9}{7} < x \le \frac{4}{3}$.

Vậy nghiệm bất phương trình đã cho là $-1 \le x < 0$ và $\frac{9}{7} < x \le \frac{4}{3}$.

**2)** Điều kiện để hệ phương trình có nghĩa: $2x - y \ne 0$. Chia cả 2 vế phương trình thứ nhất cho $(2x - y)^2$ và đặt $u = 2x + y,\; v = \dfrac{1}{2x - y}$ ta được:
$$\begin{cases} (uv)^2 - 5uv + 6 = 0 \\ u + v = 3 \end{cases} \Leftrightarrow \begin{cases} uv = 3 \\ u + v = 3 \end{cases} \text{ (vô nghiệm) hoặc } \begin{cases} uv = 2 \\ u + v = 3. \end{cases}$$
Vậy $u = 1, v = 2$ hoặc $u = 2, v = 1$. Nghiệm của các hệ sau là nghiệm của hệ phương trình đã cho:
$$\begin{cases} 2x + y = 1 \\ \dfrac{1}{2x - y} = 2 \end{cases} \Leftrightarrow x = \frac{3}{8},\; y = \frac{1}{4}, \qquad \begin{cases} 2x + y = 2 \\ \dfrac{1}{2x - y} = 1 \end{cases} \Leftrightarrow x = \frac{3}{4},\; y = \frac{1}{2}.$$

### Câu III (2,0 điểm)

**1)** Điều kiện để phương trình có nghĩa: $x \ne \dfrac{\pi}{4} + k\dfrac{\pi}{2}$ $(*)$.
Khi đó $\operatorname{tg}\left(\frac{\pi}{4} - x\right)\operatorname{tg}\left(\frac{\pi}{4} + x\right) = 1$, nên phương trình đã cho tương đương với điều kiện $(*)$ và:
$$\sin^4 2x + \cos^4 2x = \cos^4 4x \Leftrightarrow 2\cos^4 4x - \cos^2 4x - 1 = 0$$
$$\Leftrightarrow (\cos^2 4x - 1)(2\cos^2 4x + 1) = 0 \Leftrightarrow \cos 4x = \pm 1.$$
Kết hợp với điều kiện $(*)$, nghiệm của $\cos 4x = -1$ bị loại $\Rightarrow$ nghiệm cần tìm là nghiệm của $\cos 4x = 1 \Leftrightarrow x = k\dfrac{\pi}{2}$ ($k$ là số nguyên).

**2)** Hiển nhiên $P \ge 0$ và đạt được giá trị $0$ khi $\sin x = \sin y = \sin z = 0 \Rightarrow \min P = 0$.

Ta có $P = \sin^2 x + \sin^4 y + \sin^6 z \le |\sin x| + |\sin y| + |\sin z| = T$. Ta ước lượng $T$ như sau: trong 3 số hạng $\sin x, \sin y, \sin z$ của biểu thức $\sin x + \sin y + \sin z = 0$ luôn luôn tồn tại ít nhất 2 số hạng không trái dấu, thí dụ $\sin x, \sin y$. Khi đó $\sin x + \sin y = -\sin z$ và:
$$P \le T = |\sin x| + |\sin y| + |\sin z| = |\sin x + \sin y| + |\sin z| = |-\sin z| + |\sin z| \le 2.$$
$P$ đạt giá trị $2$ khi, thí dụ, $\sin x = -1,\; \sin y = 0,\; \sin z = 1$. Vậy $\max P = 2$.

### Câu IV (1,0 điểm)

$$V = \pi \int_1^e (x\ln x)^2\, dx = \pi \left(\left.\frac{x^3}{3}\ln^2 x\right|_1^e - \int_1^e \frac{2}{3} x^2 \ln x\, dx\right)$$
$$= \pi \left(\frac{e^3}{3} - \left.\frac{2x^3}{9}\ln x\right|_1^e + \int_1^e \frac{2}{9} x^2\, dx\right) = \pi\left(\frac{e^3}{3} - 2\frac{e^3}{9} + 2\frac{e^3}{27} - \frac{2}{27}\right) = \pi\left(\frac{5e^3 - 2}{27}\right).$$
*(Lưu ý: bản in gốc cộng nhầm $\frac{1}{3} - \frac{2}{9} + \frac{2}{27}$ thành $\frac{1}{27}$; kết quả chính xác là $\frac{5e^3 - 2}{27}\pi$.)*

### Câu V (2,5 điểm)

**1)** Dễ dàng tính được véctơ chỉ phương của $(d)$ là $\vec{v} = (1, 2, -1)$.

**2)** Ta sẽ chứng minh $(d)$ và $(\Delta)$ cắt nhau. Thật vậy, phương trình tham số của $(d)$ là:
$$\begin{cases} x = 5 + t \\ y = -1 + 2t \\ z = 11 - t. \end{cases}$$
Giải hệ phương trình sau để tìm giao điểm của $(d)$ và $(\Delta)$:
$$\begin{cases} 5 + t = 5 + 2s \\ -1 + 2t = 2 + s \\ 11 - t = 6 + 3s \end{cases} \Rightarrow t = 2,\; s = 1 \Rightarrow \text{giao điểm } A(7, 3, 9).$$
Vậy $(d)$ và $(\Delta)$ cùng thuộc một mặt phẳng. Dễ dàng tính được véctơ pháp tuyến của mặt phẳng chứa $(d)$ và $(\Delta)$ là $\vec{n} = (7, -5, -3) \Rightarrow$ phương trình mặt phẳng đó:
$$7x - 5y - 3z - 7 = 0.$$

**3)** Hình chiếu song song của $(d)$ theo phương $(\Delta)$ lên mặt phẳng $(P): 3x - 2y - 2z - 1 = 0$ chính là giao tuyến của hai mặt phẳng $(P)$ và mặt phẳng chứa $(d)$ và $(\Delta)$ nói trên $\Rightarrow$ phương trình tổng quát của hình chiếu:
$$\begin{cases} 7x - 5y - 3z - 7 = 0 \\ 3x - 2y - 2z - 1 = 0. \end{cases}$$
Dễ dàng tính được phương trình chính tắc của hình chiếu:
$$\frac{x - 11}{4} = \frac{y - 11}{5} = \frac{z - 5}{1}.$$
