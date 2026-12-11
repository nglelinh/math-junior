---
layout: thtt_article
title: "Đề thi tuyển sinh đại học Bách khoa Hà Nội - 1997"
slug: "06-de-thi-tuyen-sinh-dai-hoc-bach-khoa-ha-noi-1997"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 247
month: "01"
year: 1998
magazine_pages: "13–15, 24"
pages: "13–15, 24"
lang: vi
permalink: /thtt/247/06-de-thi-tuyen-sinh-dai-hoc-bach-khoa-ha-noi-1997/
---

**Môn thi: TOÁN** — *Thời gian làm bài: 180 phút*

## Đề thi

### Phần I (Dành cho tất cả các thí sinh)

**Câu I.** Cho hàm số $y = f(x) = -x^3 + 3mx - 2$ với $m$ là tham số nhận mọi giá trị thực.

a. Khảo sát sự biến thiên và vẽ đồ thị $(C)$ của hàm số khi $m = 1$.  
b. Xác định các giá trị của $m$ để bất phương trình $f(x) \le -\dfrac{1}{x^3}$ được thỏa mãn với mọi $x \ge 1$.

**Câu II.** Giải các bất phương trình sau:

a. $3^{\sqrt{x^2 - 2x}} \ge \left(\dfrac{1}{3}\right)^{x - |x - 1|}$.  
b. $\dfrac{\log_2(x + 1)^2 - \log_3(x + 1)^3}{x^2 - 3x - 4} > 0$.

**Câu III.**

a. Trong mặt phẳng với hệ tọa độ Đề-các trực chuẩn $Oxy$, hãy viết phương trình đường tròn đi qua điểm $A(2, -1)$ và tiếp xúc với hai trục tọa độ $Ox$ và $Oy$.  
b. Trong không gian với hệ tọa độ Đề-các trực chuẩn $Oxyz$, cho điểm $M(1, 2, -1)$ và đường thẳng $(d)$ có phương trình:

$$\frac{x + 1}{3} = \frac{y - 2}{-2} = \frac{z - 2}{2}.$$

Gọi $N$ là điểm đối xứng của điểm $M$ qua đường thẳng $(d)$. Tính độ dài đoạn thẳng $MN$.

**Câu IV.**

a. Giải phương trình lượng giác: $(\sqrt{1 - \cos x} + \sqrt{\cos x})\cos 2x = \dfrac{1}{2}\sin 4x$.  
b. Cho $\triangle ABC$ có 3 góc thỏa mãn điều kiện $A > B > C$. Tìm giá trị nhỏ nhất của hàm số:

$$f(x) = \sqrt{\frac{x - \sin A}{x - \sin C}} + \sqrt{\frac{x - \sin B}{x - \sin C}} - 1.$$

Từ đó suy ra phương trình sau có và chỉ có một nghiệm:

$$\sqrt{x - \sin A} + \sqrt{x - \sin B} = \sqrt{x - \sin C}.$$

### Phần II

**Câu Va** *(Dành cho thí sinh chưa phân ban)*:

Cho tích phân $I_n = \displaystyle\int_0^{\frac{\pi}{4}} x\operatorname{tg}^n x\,dx$ ($n$ là số nguyên dương bất kì).

a. Tính $I_n$ khi $n = 2$.  
b. Chứng minh rằng $I_n > \dfrac{1}{n + 2}\left(\dfrac{\pi}{4}\right)^{n + 2}$.

**Câu Vb** *(Dành cho thí sinh chuyên ban)*:

Gọi $n$ là số nguyên dương bất kì.

a. Tính tích phân $J = \displaystyle\int_0^1 x(1 - x^2)^n\,dx$.  
b. Chứng minh rằng:

$$\frac{1}{2}C_n^0 - \frac{1}{4}C_n^1 + \frac{1}{6}C_n^2 - \frac{1}{8}C_n^3 + \dots + \frac{(-1)^n}{2n + 2}C_n^n = \frac{1}{2(n + 1)}$$

($C_n^k$ là số tổ hợp chập $k$ của $n$ phần tử).

---

## Đáp án và thang điểm

### Câu I

**a)** Khi $m = 1$, hàm số là $y = -x^3 + 3x - 2$.

- **Tập xác định:** $\forall x \in \mathbb{R}$.
- **Chiều biến thiên và điểm uốn:**
  - $y' = -3x^2 + 3 = 0 \Rightarrow \left[\begin{array}{l} x_1 = -1 \\ x_2 = 1. \end{array}\right.$
  - $y'' = -6x = 0 \Rightarrow x = 0$.

| $x$ | $-\infty$ | | $-1$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $y'$ | | $-$ | $0$ | $+$ | | $+$ | $0$ | $-$ | |
| $y''$ | | $+$ | | $+$ | $0$ | $-$ | | $-$ | |
| $y$ | $+\infty$ | $\searrow$ | $\text{CT } (-4)$ (lõm) | $\nearrow$ | Uốn $(-2)$ | $\nearrow$ | $\text{CĐ } (0)$ (lồi) | $\searrow$ | $-\infty$ |

- **Giao điểm của đồ thị với trục tọa độ:**
  - Đồ thị tiếp xúc $Ox$ tại $x = 1$; cắt $Ox$ tại $x = -2$.
  - Đồ thị cắt $Oy$ tại $I(0, -2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-06-cau-1-do-thi.svg' | relative_url }}" alt="Đồ thị hàm số y = -x^3 + 3x - 2">
  <figcaption>Đồ thị hàm số $y = -x^3 + 3x - 2$</figcaption>
</figure>

**b)** Bất phương trình:

$$f(x) \le -\frac{1}{x^3}\ (\forall x \ge 1) \Leftrightarrow -x^3 + 3mx - 2 \le -\frac{1}{x^3}\ (\forall x \ge 1)$$

$$\Leftrightarrow x^6 - 3mx^4 + 2x^3 \ge 1\ (\forall x \ge 1) \Leftrightarrow \frac{x^6 + 2x^3 - 1}{x^4} \ge 3m\ (\forall x \ge 1).$$

*Cách 1 (Dùng bất đẳng thức):* Xét hàm số $F(x) = \dfrac{x^6 + 2x^3 - 1}{x^4} = x^2 + \dfrac{2}{x} - \dfrac{1}{x^4}$ ($x \ge 1$). Vì $x \ge 1$ nên $x^2 \ge x$ và $x^4 \ge x$, suy ra:

$$F(x) \ge x + \frac{2}{x} - \frac{1}{x} = x + \frac{1}{x} \ge 2 \quad \text{(BĐT Côsi)},$$

dấu "=" xảy ra khi $x = 1$.

Để $F(x) \ge 3m\ (\forall x \ge 1)$, điều kiện cần và đủ là $\min_{x \ge 1} F(x) = 2 \ge 3m \Rightarrow m \le \dfrac{2}{3}$.

*Cách 2 (Dùng đạo hàm):* Ta có $F'(x) = 2x - \dfrac{2}{x^2} + \dfrac{4}{x^5} > 0\ (\forall x \ge 1) \Rightarrow F(x)$ đồng biến trên $[1, +\infty)$. Vậy $F_{\min} = F(1) = 2 \ge 3m \Rightarrow m \le \dfrac{2}{3}$.

*Ghi chú:* Nếu thí sinh thay $x = 1$ vào bất phương trình tìm được điều kiện cần $m \le \dfrac{2}{3}$ sau đó chứng minh $m \le \dfrac{2}{3}$ cũng là điều kiện đủ thì vẫn cho điểm tối đa.

### Câu II

**a)** Giải bất phương trình $3^{\sqrt{x^2 - 2x}} \ge \left(\dfrac{1}{3}\right)^{x - |x - 1|}$ $(1)$.

- Tập xác định: $x^2 - 2x \ge 0 \Leftrightarrow \left[\begin{array}{l} x \ge 2 \\ x \le 0. \end{array}\right.$
- $(1) \Leftrightarrow 3^{\sqrt{x^2 - 2x}} \ge 3^{|x - 1| - x} \Leftrightarrow \sqrt{x^2 - 2x} \ge |x - 1| - x$ $(2)$.
  1) Nếu $x \ge 2$: $(2) \Leftrightarrow \sqrt{x^2 - 2x} \ge x - 1 - x = -1$ luôn đúng.
  2) Nếu $x \le 0$: $(2) \Leftrightarrow \sqrt{x^2 - 2x} \ge -x + 1 - x = 1 - 2x \Leftrightarrow x^2 - 2x \ge (1 - 2x)^2 \Leftrightarrow 3x^2 - 2x + 1 \le 0$: vô nghiệm.

Vậy nghiệm của $(1)$ là $x \ge 2$.

**b)** Giải bất phương trình $\dfrac{\log_2(x + 1)^2 - \log_3(x + 1)^3}{x^2 - 3x - 4} > 0$ $(3)$.

- Tập xác định: $\begin{cases} x + 1 > 0 \\ x^2 - 3x - 4 \ne 0 \end{cases} \Leftrightarrow \begin{cases} x > -1 \\ x \ne 4. \end{cases}$
- $(3) \Leftrightarrow \dfrac{2\log_2(x + 1) - 3\log_3(x + 1)}{x^2 - 3x - 4} > 0 \Leftrightarrow \dfrac{2\log_2(x + 1) - 3\log_3 2 \cdot \log_2(x + 1)}{x^2 - 3x - 4} > 0$
  $\Leftrightarrow (\log_3 9 - \log_3 8)\dfrac{\log_2(x + 1)}{x^2 - 3x - 4} > 0 \Leftrightarrow \dfrac{\log_2(x + 1)}{x^2 - 3x - 4} > 0$
  $\Leftrightarrow \begin{cases} \log_2(x + 1) > 0 \\ x^2 - 3x - 4 > 0 \end{cases} \text{ hoặc } \begin{cases} \log_2(x + 1) < 0 \\ x^2 - 3x - 4 < 0 \end{cases}$
  $\Leftrightarrow \begin{cases} x + 1 > 1 \\ x^2 - 3x - 4 > 0 \end{cases} \text{ hoặc } \begin{cases} 0 < x + 1 < 1 \\ x^2 - 3x - 4 < 0 \end{cases}$
  $\Leftrightarrow x > 4 \text{ hoặc } -1 < x < 0$.

### Câu III

**a)** Viết phương trình đường tròn đi qua $A(2, -1)$ và tiếp xúc với $Ox, Oy$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-06-cau-3a-duong-tron.svg' | relative_url }}" alt="Đường tròn tiếp xúc hai trục tọa độ Ox, Oy và đi qua A(2,-1)">
  <figcaption>Minh họa Câu IIIa</figcaption>
</figure>

Gọi $I(x_0, y_0)$ là tâm đường tròn. Giả sử đường tròn tiếp xúc với $Ox$ tại $B(x_0, 0)$ và tiếp xúc với $Oy$ tại $C(0, y_0)$. Ta có $IA = IB = IC$:

$$\Leftrightarrow \begin{cases} (x_0 - 2)^2 + (y_0 + 1)^2 = x_0^2 \\ |x_0| = |y_0|. \end{cases} \quad (4)$$

1) Nếu $x_0 = y_0$: $(4) \Leftrightarrow (x_0 - 2)^2 + (x_0 + 1)^2 = x_0^2 \Leftrightarrow x_0^2 - 2x_0 + 5 = 0 \Rightarrow$ vô nghiệm.
2) Nếu $x_0 = -y_0$: $(4) \Leftrightarrow (x_0 - 2)^2 + (-x_0 + 1)^2 = x_0^2 \Leftrightarrow x_0^2 - 6x_0 + 5 = 0 \Rightarrow$:
   - $x_0 = 1 = -y_0 \Rightarrow$ Phương trình đường tròn là $(x - 1)^2 + (y + 1)^2 = 1$.
   - $x_0 = 5 = -y_0 \Rightarrow$ Phương trình đường tròn là $(x - 5)^2 + (y + 5)^2 = 25$.

Vậy có 2 đường tròn thỏa mãn điều kiện bài toán: $(x - 1)^2 + (y + 1)^2 = 1$ và $(x - 5)^2 + (y + 5)^2 = 25$.

*Ghi chú:* Nếu thí sinh nhận xét tâm đường tròn nằm trên đường thẳng $y = -x$ do đó $I(x_0, -x_0)\ (x_0 > 0)$ và giải phương trình $R^2 = x_0^2 = (x_0 - 2)^2 + (-x_0 + 1)^2$ mà kết quả đúng vẫn cho điểm tối đa.

**b)** Tính độ dài đoạn thẳng $MN$.

*Cách 1:* Phương trình tham số của $(d)$ có dạng: $x = 3t - 1;\ y = -2t + 2;\ z = 2t + 2\ (t \in \mathbb{R})$.

Gọi $H$ là hình chiếu vuông góc của điểm $M$ trên $(d) \Rightarrow H(3t - 1;\ -2t + 2;\ 2t + 2)$, $\overrightarrow{MH} = (3t - 2;\ -2t;\ 2t + 3)$.

Véctơ chỉ phương $\vec{u}$ của $(d)$ có dạng $\vec{u} = (3;\ -2;\ 2)$.

$$\overrightarrow{MH} \perp \vec{u} \Leftrightarrow \overrightarrow{MH} \cdot \vec{u} = 0 \Leftrightarrow 3(3t - 2) + (-2)(-2t) + 2(2t + 3) = 0 \Leftrightarrow 17t = 0 \Rightarrow t = 0.$$

Vậy $H(-1, 2, 2)$, $MH = \sqrt{13} \Rightarrow MN = 2MH = 2\sqrt{13}$.

*Cách 2:* Phương trình mặt phẳng $(P)$ qua $M(1, 2, -1)$ và vuông góc với $(d)$ có dạng:

$$3(x - 1) - 2(y - 2) + 2(z + 1) = 0 \Leftrightarrow 3x - 2y + 2z + 3 = 0. \quad (5)$$

Tìm giao điểm của $(d)$ với mặt phẳng $(P)$: thay $x = 3t - 1,\ y = -2t + 2,\ z = 2t + 2$ vào $(5) \Rightarrow 3(3t - 1) - 2(-2t + 2) + 2(2t + 2) + 3 = 0 \Leftrightarrow 17t = 0 \Rightarrow t = 0 \Rightarrow H(-1, 2, 2) \Rightarrow MH = \sqrt{13} \Rightarrow MN = 2MH = 2\sqrt{13}$.

### Câu IV

**a)** Giải phương trình $(\sqrt{1 - \cos x} + \sqrt{\cos x})\cos 2x = \dfrac{1}{2}\sin 4x$ $(6)$.

- Tập xác định: $\cos x \ge 0$.
- $(6) \Leftrightarrow (\sqrt{1 - \cos x} + \sqrt{\cos x})\cos 2x = \sin 2x \cos 2x$.
  1) $\cos 2x = 0 \Rightarrow 2x = \pm\dfrac{\pi}{2} + 2k\pi \Rightarrow x = \pm\dfrac{\pi}{4} + k\pi$. Vì $\cos x \ge 0$ nên $k$ phải là số chẵn $k = 2n$, vậy $x = \pm\dfrac{\pi}{4} + 2n\pi\ (n \in \mathbb{Z})$.
  2) $\sqrt{1 - \cos x} + \sqrt{\cos x} = \sin 2x$ $(7) \Leftrightarrow \begin{cases} \sin 2x \ge 0 \\ 1 + 2\sqrt{(1 - \cos x)\cos x} = \sin^2 2x. \end{cases}$  
     Vì $\text{VT} \ge 1$; $\text{VP} \le 1$, dấu "=" xảy ra $\Leftrightarrow \text{VT} = \text{VP} = 1$. $\text{VT} = 1 \Leftrightarrow \cos x = 0$ (khi đó $\sin 2x = 2\sin x\cos x = 0$) hoặc $\cos x = 1$ (khi đó $\sin 2x = 0$) $\Rightarrow (7)$ vô nghiệm.

Vậy nghiệm của phương trình là $x = \pm\dfrac{\pi}{4} + 2n\pi\ (n \in \mathbb{Z})$.

**b)** Tìm giá trị nhỏ nhất của $f(x) = \sqrt{\dfrac{x - \sin A}{x - \sin C}} + \sqrt{\dfrac{x - \sin B}{x - \sin C}} - 1$.

Vì $A, B, C$ là 3 góc của $\triangle ABC$ nên $A > B > C \Leftrightarrow a > b > c \Leftrightarrow 2R\sin A > 2R\sin B > 2R\sin C \Leftrightarrow \sin A > \sin B > \sin C$ $(8)$.

- Tập xác định của $f(x)$ là $\mathbb{R} \setminus [\sin C; \sin A)$ (tức $x < \sin C$ hoặc $x \ge \sin A$).
- Đạo hàm:

$$f'(x) = \frac{\left(\frac{x - \sin A}{x - \sin C}\right)'}{2\sqrt{\frac{x - \sin A}{x - \sin C}}} + \frac{\left(\frac{x - \sin B}{x - \sin C}\right)'}{2\sqrt{\frac{x - \sin B}{x - \sin C}}} = \frac{\sin A - \sin C}{2(x - \sin C)^2}\sqrt{\frac{x - \sin C}{x - \sin A}} + \frac{\sin B - \sin C}{2(x - \sin C)^2}\sqrt{\frac{x - \sin C}{x - \sin B}} > 0 \quad \text{do } (8).$$

Ta có bảng biến thiên:
- Trên $(-\infty, \sin C)$: $f'(x) > 0$, $f(x)$ tăng từ $1$ đến $+\infty$.
- Trên $[\sin A, +\infty)$: $f'(x) > 0$, $f(x)$ tăng từ $\sqrt{\dfrac{\sin A - \sin B}{\sin A - \sin C}} - 1$ đến $1$.

Vậy $f_{\min} = \sqrt{\dfrac{\sin A - \sin B}{\sin A - \sin C}} - 1$, đạt được khi $x = \sin A$.

- **Phương trình** $\sqrt{x - \sin A} + \sqrt{x - \sin B} = \sqrt{x - \sin C}$ (có tập xác định $x \ge \sin A$):

$$\Leftrightarrow f(x) = \sqrt{\frac{x - \sin A}{x - \sin C}} + \sqrt{\frac{x - \sin B}{x - \sin C}} - 1 = 0 \quad \text{với điều kiện } x \ge \sin A.$$

Trong $[\sin A, +\infty)$, hàm $f(x)$ có giá trị nhỏ nhất bằng $\sqrt{\dfrac{\sin A - \sin B}{\sin A - \sin C}} - 1 < 0$ (vì $0 < \sin A - \sin B < \sin A - \sin C$); $\lim_{x \to +\infty} f(x) = 1 > 0$; $f(x)$ liên tục và $f'(x) > 0$. Vậy trong khoảng $[\sin A, +\infty)$ phương trình ấy có và chỉ có 1 nghiệm.

*Ghi chú:* Nếu thí sinh dùng phương pháp bất đẳng thức để tìm GTNN của $f(x)$ như sau vẫn cho điểm tối đa:
1) Nếu $x < \sin C \Rightarrow f(x) = \sqrt{\dfrac{\sin A - x}{\sin C - x}} + \sqrt{\dfrac{\sin B - x}{\sin C - x}} - 1 > 1 + 1 - 1 = 1$.
2) Nếu $x \ge \sin A$: áp dụng bất đẳng thức $\dfrac{p}{q} \ge \dfrac{p - k}{q - k}$ (với $0 < p < q,\ 0 \le k < q$), đặt $p = x - \sin B,\ q = x - \sin C,\ k = x - \sin A$, ta được $\dfrac{x - \sin B}{x - \sin C} \ge \dfrac{\sin A - \sin B}{\sin A - \sin C}$ (dấu "=" xảy ra khi $x = \sin A$). Từ đó $f_{\min} = \sqrt{\dfrac{\sin A - \sin B}{\sin A - \sin C}} - 1$ đạt được khi $x = \sin A$.

### Câu Va

**a)**

$$\begin{aligned}
I_2 &= \int_0^{\frac{\pi}{4}} x\operatorname{tg}^2 x\,dx = \int_0^{\frac{\pi}{4}} x\left(\frac{1}{\cos^2 x} - 1\right)dx = \int_0^{\frac{\pi}{4}} x\,d(\operatorname{tg} x) - \int_0^{\frac{\pi}{4}} x\,dx \\
&= \left.(x\operatorname{tg} x)\right|_0^{\frac{\pi}{4}} - \int_0^{\frac{\pi}{4}} \operatorname{tg} x\,dx - \left.\frac{1}{2}x^2\right|_0^{\frac{\pi}{4}} = \frac{\pi}{4} - \frac{\pi^2}{32} + \int_0^{\frac{\pi}{4}} \frac{d(\cos x)}{\cos x} \\
&= \frac{\pi}{4} - \frac{\pi^2}{32} + \left.\ln(\cos x)\right|_0^{\frac{\pi}{4}} = \frac{\pi}{4} - \frac{\pi^2}{32} - \frac{1}{2}\ln 2.
\end{aligned}$$

**b)** Xét hàm số $f(x) = \operatorname{tg} x - x$ ($0 \le x \le \dfrac{\pi}{4}$). Ta có $f'(x) = \dfrac{1}{\cos^2 x} - 1 \ge 0 \Rightarrow f(x)$ đồng biến trong $\left[0, \dfrac{\pi}{4}\right] \Rightarrow f(x) \ge f(0) = 0 \Rightarrow \operatorname{tg} x \ge x$ (với $x \in \left(0, \dfrac{\pi}{4}\right]$ thì $\operatorname{tg} x > x$).

Suy ra:

$$I_n = \int_0^{\frac{\pi}{4}} x\operatorname{tg}^n x\,dx > \int_0^{\frac{\pi}{4}} x \cdot x^n\,dx = \left.\frac{1}{n + 2}x^{n + 2}\right|_0^{\frac{\pi}{4}} = \frac{1}{n + 2}\left(\frac{\pi}{4}\right)^{n + 2} \quad (\text{đpcm}).$$

### Câu Vb

**a)**

$$J = \int_0^1 x(1 - x^2)^n\,dx = -\frac{1}{2}\int_0^1 (1 - x^2)^n\,d(1 - x^2) = \left.-\frac{1}{2}\frac{(1 - x^2)^{n + 1}}{n + 1}\right|_0^1 = \frac{1}{2(n + 1)}.$$

*Ghi chú:* Nếu thí sinh đổi biến $x = \sin t$ hoặc $x = \cos t$ mà có kết quả đúng cho điểm tối đa.

**b)** Ta có khai triển Niutơn:

$$(1 + x)^n = C_n^0 + C_n^1 x + C_n^2 x^2 + C_n^3 x^3 + \dots + C_n^n x^n$$

$$\Rightarrow (1 - x^2)^n = C_n^0 + C_n^1(-x^2) + C_n^2(-x^2)^2 + C_n^3(-x^2)^3 + \dots + C_n^n(-x^2)^n$$

$$\Rightarrow x(1 - x^2)^n = xC_n^0 - x^3 C_n^1 + x^5 C_n^2 - x^7 C_n^3 + \dots + (-1)^n x^{2n + 1} C_n^n.$$

Lấy tích phân hai vế từ $0$ đến $1$:

$$\int_0^1 x(1 - x^2)^n\,dx = \left.\frac{1}{2}x^2\right|_0^1 C_n^0 - \left.\frac{x^4}{4}\right|_0^1 C_n^1 + \left.\frac{x^6}{6}\right|_0^1 C_n^2 - \left.\frac{x^8}{8}\right|_0^1 C_n^3 + \dots + (-1)^n \left.\frac{x^{2n + 2}}{2n + 2}\right|_0^1 C_n^n.$$

Vậy:

$$\frac{1}{2(n + 1)} = \frac{1}{2}C_n^0 - \frac{1}{4}C_n^1 + \frac{1}{6}C_n^2 - \frac{1}{8}C_n^3 + \dots + \frac{(-1)^n}{2n + 2}C_n^n \quad (\text{đpcm}).$$
