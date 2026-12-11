---
layout: thtt_article
title: "Đề thi tuyển sinh môn toán trường Đại học Kinh tế Quốc dân năm 1997"
slug: "07-de-thi-tuyen-sinh-dh-kinh-te-quoc-dan-1997"
section: "Các kì thi toán"
author: "Trường Đại học Kinh tế Quốc dân"
issue: 250
month: "04"
year: 1998
magazine_pages: "15–17"
pages: "15–17"
lang: vi
permalink: /thtt/250/07-de-thi-tuyen-sinh-dh-kinh-te-quoc-dan-1997/
---

*Thời gian làm bài: 180 phút*

## Đề thi

### Phần A (Bắt buộc đối với tất cả các thí sinh)

#### Câu I
Cho hàm số:
$$y = (2 - x^2)^2 \qquad (1)$$

1. Khảo sát và vẽ đồ thị của hàm số $(1)$.
2. Viết phương trình tiếp tuyến của đồ thị của hàm số $(1)$ biết rằng tiếp tuyến đó đi qua điểm $A(0, 4)$.

#### Câu II
Giải hệ phương trình:
$$\begin{cases} \sqrt{x + y - 1} = 1 \\ \sqrt{x - y + 2} = 2y - 2. \end{cases}$$

#### Câu III
Tìm nghiệm của phương trình:
$$\cos 7x - \sqrt{3}\sin 7x = -\sqrt{2}$$
thỏa mãn điều kiện $\dfrac{2}{5}\pi < x < \dfrac{6}{7}\pi$.

#### Câu IV
Tìm giá trị lớn nhất của hàm số $f(x) = |x^3 + 3x^2 - 72x + 90|$ trên đoạn $[-5, 5]$.

### Phần B (Thí sinh tự chọn một trong 2 câu $\text{V}_a$ hoặc $\text{V}_b$)

#### Câu $\text{V}_a$ (Dành cho thí sinh trung học chưa phân ban)

1. Tính tích phân:
$$\int_0^1 x^5(1 - x^3)^6\,dx.$$

2. Cho hình chóp tam giác đều $SABC$ có đường cao $SO = 1$ và đáy $ABC$ có cạnh bằng $2\sqrt{6}$. Điểm $M, N$ là trung điểm của cạnh $AC, AB$ tương ứng. Tính thể tích hình chóp $SAMN$ và bán kính hình cầu nội tiếp hình chóp đó.

#### Câu $\text{V}_b$ (Dành cho thí sinh trung học phân ban)

1. Tìm số hạng không chứa $x$ trong khai triển Niutơn của $\left(x + \dfrac{1}{x}\right)^{12}$.

2. Cho hai đường thẳng có phương trình là:
$$\frac{x - 1}{-2} = \frac{y + 2}{1} = \frac{z - 4}{3} \quad \text{và} \quad x = t - 1;\; y = -t;\; z = 3t - 2.$$
Hãy chứng tỏ hai đường thẳng đã cho nằm trên cùng một mặt phẳng và hãy lập phương trình của mặt phẳng đó.

## Đáp án

### Câu I

**1. Khảo sát, vẽ đồ thị (1,5 điểm)**

- Miền xác định: $(-\infty, +\infty)$.
- Chiều biến thiên: $y' = 4x^3 - 8x$; $y' = 0 \Leftrightarrow x_1 = 0,\; x_2 = \sqrt{2},\; x_3 = -\sqrt{2}$.

| $x$ | $-\infty$ | | $-\sqrt{2}$ | | $0$ | | $\sqrt{2}$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $+\infty$ | $\searrow$ | $y_{\text{CT}} = 0$ | $\nearrow$ | $y_{\text{CĐ}} = 4$ | $\searrow$ | $y_{\text{CT}} = 0$ | $\nearrow$ | $+\infty$ |

- Điểm uốn: $y'' = 12x^2 - 8$; $y'' = 0 \Leftrightarrow x = \pm\dfrac{\sqrt{6}}{3}$. Với $x < -\dfrac{\sqrt{6}}{3}$ hoặc $x > \dfrac{\sqrt{6}}{3}$ có $y'' > 0 \Rightarrow$ đường cong lõm. Với $-\dfrac{\sqrt{6}}{3} < x < \dfrac{\sqrt{6}}{3}$ có $y'' < 0 \Rightarrow$ đường cong lồi. Đồ thị có $2$ điểm uốn: $\left(-\dfrac{\sqrt{6}}{3}; \dfrac{16}{9}\right)$ và $\left(\dfrac{\sqrt{6}}{3}; \dfrac{16}{9}\right)$.
- Đồ thị: Cho $x = \pm\sqrt{2} \Rightarrow y = 0$; $x = \pm 2 \Rightarrow y = 4$ *(bản gốc in nhầm $y = 2$)*; $x = \pm 1 \Rightarrow y = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-07-do-thi-cau-1.svg' | relative_url }}" alt="Đồ thị hàm số y = (2 - x^2)^2">
  <figcaption>Đồ thị hàm số $y = (2 - x^2)^2$</figcaption>
</figure>

**2. Tiếp tuyến qua $A(0, 4)$ (1 điểm)**

Phương trình đường thẳng đi qua $A(0, 4)$ có hệ số góc bằng $k$ là $y = kx + 4$. Hoành độ tiếp điểm của đường thẳng này và đồ thị hàm số $(1)$ là nghiệm của hệ phương trình:
$$\begin{cases} x^4 - 4x^2 + 4 = kx + 4 & (a) \\ 4x^3 - 8x = k & (b). \end{cases}$$

Thay $k$ từ $(b)$ vào $(a)$ ta có:
$$x^4 - 4x^2 = x(4x^3 - 8x) \Leftrightarrow x^2(4 - 3x^2) = 0 \Leftrightarrow \left[\begin{aligned} x_1 &= 0 \Leftrightarrow k_1 = 0 \\ x_2 &= \frac{2\sqrt{3}}{3} \Leftrightarrow k_2 = -\frac{16\sqrt{3}}{9} \\ x_3 &= -\frac{2\sqrt{3}}{3} \Leftrightarrow k_3 = \frac{16\sqrt{3}}{9}. \end{aligned}\right.$$

Vậy ta có $3$ tiếp tuyến của đồ thị hàm số $(1)$ đi qua $A$ là:
$$(T_1): y = 4;\qquad (T_2): y = -\frac{16\sqrt{3}}{9}x + 4;\qquad (T_3): y = \frac{16\sqrt{3}}{9}x + 4.$$

### Câu II (1,5 điểm)

Từ hệ đã cho suy ra (với điều kiện $y \ge 1$):
$$\begin{cases} x + y - 1 = 1 \\ x - y + 2 = 4y^2 - 8y + 4. \end{cases}$$

Từ phương trình đầu có $x = 2 - y$ thay vào phương trình thứ $2$ có:
$$2y^2 - 3y = 0 \Leftrightarrow \left[\begin{aligned} y_1 &= 0 \Leftrightarrow x_1 = 2 \\ y_2 &= \frac{3}{2} \Leftrightarrow x_2 = \frac{1}{2}. \end{aligned}\right.$$

Thử lại ta thấy $x = 2,\; y = 0$ không thỏa mãn hệ đã cho. Vậy nghiệm của hệ đã cho là $x = \dfrac{1}{2},\; y = \dfrac{3}{2}$.

### Câu III (1,5 điểm)

Phương trình $\cos 7x - \sqrt{3}\sin 7x = -\sqrt{2} \Leftrightarrow \sin\dfrac{\pi}{6}\cos 7x - \cos\dfrac{\pi}{6}\sin 7x = -\dfrac{\sqrt{2}}{2} \Leftrightarrow \sin\left(\dfrac{\pi}{6} - 7x\right) = \sin\left(-\dfrac{\pi}{4}\right)$:
$$\Leftrightarrow \left[\begin{aligned} \frac{\pi}{6} - 7x &= -\frac{\pi}{4} - 2k\pi \\ \frac{\pi}{6} - 7x &= -\frac{3\pi}{4} - 2n\pi \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= \frac{5\pi}{84} + \frac{2k\pi}{7} \\ x &= \frac{11\pi}{84} + \frac{2n\pi}{7} \end{aligned}\right. \quad (k, n \in \mathbb{Z}).$$

Ta có:
- $\dfrac{4}{10}\pi < x < \dfrac{6}{7}\pi \Leftrightarrow \dfrac{4}{10}\pi < \dfrac{5\pi}{84} + \dfrac{2k\pi}{7} < \dfrac{6}{7}\pi \Leftrightarrow \dfrac{7}{5} - \dfrac{5}{24} < k < 3 - \dfrac{5}{24}$, mà $k \in \mathbb{Z}$ nên $k = 2$. Do đó nghiệm $x_1 = \dfrac{5\pi}{84} + \dfrac{4\pi}{7} = \dfrac{53\pi}{84}$.
- $\dfrac{4}{10}\pi < \dfrac{11\pi}{84} + \dfrac{2n\pi}{7} < \dfrac{6}{7}\pi \Leftrightarrow \dfrac{7}{5} - \dfrac{11}{24} < n < 3 - \dfrac{11}{24}$, mà $n \in \mathbb{Z}$ nên $n = 1$ hoặc $n = 2$. Với $n = 1$ có $x_2 = \dfrac{11\pi}{84} + \dfrac{2\pi}{7} = \dfrac{35\pi}{84}$; với $n = 2$ có $x_3 = \dfrac{11\pi}{84} + \dfrac{4\pi}{7} = \dfrac{59\pi}{84}$.

Vậy bài toán có $3$ nghiệm: $x_1 = \dfrac{53\pi}{84};\; x_2 = \dfrac{35\pi}{84};\; x_3 = \dfrac{59\pi}{84}$.

### Câu IV (1,5 điểm)

Xét hàm số $g(x) = x^3 + 3x^2 - 72x + 90$ liên tục trên $[-5, 5]$ và $g'(x) = 3x^2 + 6x - 72$.

$g'(x) = 0 \Leftrightarrow x_1 = 4,\; x_2 = -6$. Ta thấy $x_2 = -6$ không thuộc $[-5, 5]$. Tính $g(-5) = 400;\; g(5) = -70;\; g(4) = -86$.

Do đó $\max\limits_{x \in [-5, 5]} g(x) = 400$; $\min\limits_{x \in [-5, 5]} g(x) = -86$.

Như vậy giá trị lớn nhất của $f(x) = |g(x)|$ trên $[-5, 5]$ là:
$$\max_{x \in [-5, 5]} f(x) = \max\left(\max_{x \in [-5, 5]} g(x),\; \left|\min_{x \in [-5, 5]} g(x)\right|\right) = 400.$$

### Câu $\text{V}_a$

**1. (1,5 điểm)** Tính $I = \int_0^1 x^5(1 - x^3)^6\,dx$:
$$I = \int_0^1 x^2\bigl[1 - (1 - x^3)\bigr](1 - x^3)^6\,dx = \int_0^1 x^2(1 - x^3)^6\,dx - \int_0^1 x^2(1 - x^3)^7\,dx$$
$$= -\frac{1}{3}\int_0^1 (1 - x^3)^6\,d(1 - x^3) + \frac{1}{3}\int_0^1 (1 - x^3)^7\,d(1 - x^3)$$
$$= \left.-\frac{1}{3}\cdot\frac{1}{7}(1 - x^3)^7\right|_0^1 + \left.\frac{1}{3}\cdot\frac{1}{8}(1 - x^3)^8\right|_0^1 = \frac{1}{21} - \frac{1}{24} = \frac{3}{504} = \frac{1}{168}.$$

**2. (1,5 điểm)** Do $\triangle ABC$ đều, $M$ và $N$ là trung điểm của $AC$ và $AB$ nên $AM = AN = \dfrac{AB}{2} = \sqrt{6}$.

$$\operatorname{dt}(AMN) = \frac{1}{2}AM\cdot AN\cdot\sin 60^\circ = \frac{3\sqrt{3}}{2}.$$
Vậy $V_{SAMN} = \dfrac{1}{3}\operatorname{dt}(AMN)\cdot SO = \dfrac{1}{3}\cdot\dfrac{3\sqrt{3}}{2}\cdot 1 = \dfrac{\sqrt{3}}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-07-hinh-chop-samn.svg' | relative_url }}" alt="Hình chóp tam giác đều SABC và tứ diện SAMN">
  <figcaption>Hình chóp $SABC$ và tứ diện $SAMN$</figcaption>
</figure>

Giả sử $O_1$ là tâm hình cầu nội tiếp hình chóp $SAMN$ và $r$ là bán kính hình cầu thì $r$ chính là độ dài đường cao các hình chóp đỉnh $O_1$ và đáy là các mặt của tứ diện $SAMN$. Ta có:
$$V_{SAMN} = \frac{1}{3}r\bigl[\operatorname{dt}(AMN) + \operatorname{dt}(ASM) + \operatorname{dt}(ASN) + \operatorname{dt}(SMN)\bigr] \qquad (*)$$

Do hình chóp $SABC$ đều nên chân đường cao $O$ trùng với tâm đường tròn nội tiếp $\triangle ABC$, suy ra $OM \perp AC,\; ON \perp AB$ và $OS \perp (ABC) \Rightarrow SM \perp AC,\; SN \perp AB \Rightarrow SM = SN$.

Xét $\triangle$ vuông $AOM$ có $OM = AM\cdot\tan 30^\circ = \sqrt{2} \Rightarrow OM = ON = \sqrt{2}$.

Xét $\triangle$ vuông $SOM$ có $SM = \sqrt{OM^2 + SO^2} = \sqrt{2 + 1} = \sqrt{3} \Rightarrow \operatorname{dt}(ASM) = \dfrac{1}{2}AM\cdot SM = \dfrac{1}{2}\sqrt{6}\cdot\sqrt{3} = \dfrac{3}{2}\sqrt{2}$. Tương tự $\operatorname{dt}(ASN) = \dfrac{3}{2}\sqrt{2}$.

Giả sử $K$ là điểm giữa $MN$ thì $SK \perp MN$ (do $\triangle SMN$ cân). Xét $\triangle$ vuông $SKM$ có:
$$SK = \sqrt{SM^2 - KM^2} = \sqrt{3 - \frac{3}{2}} = \frac{\sqrt{6}}{2}.$$

Do đó $\operatorname{dt}(SMN) = \dfrac{1}{2}MN\cdot SK = \dfrac{1}{2}\sqrt{6}\cdot\dfrac{\sqrt{6}}{2} = \dfrac{3}{2}$.

Thay vào đẳng thức $(*)$ ta có:
$$\frac{\sqrt{3}}{2} = \frac{1}{3}r\left(\frac{3}{2}\sqrt{3} + \frac{3}{2}\sqrt{2} + \frac{3}{2}\sqrt{2} + \frac{3}{2}\right) \Rightarrow r = \frac{\sqrt{3}}{1 + 2\sqrt{2} + \sqrt{3}}.$$

### Câu $\text{V}_b$

**1. (1,5 điểm)** Khai triển:
$$\left(x + \frac{1}{x}\right)^{12} = C_{12}^0 x^{12} + C_{12}^1 x^{11}\frac{1}{x} + \dots + C_{12}^k x^{12-k}\frac{1}{x^k} + \dots + C_{12}^{12}\frac{1}{x^{12}}.$$

Số hạng thứ $(k + 1)$ trong khai triển là $C_{12}^k x^{12-k}\cdot\dfrac{1}{x^k} = C_{12}^k x^{12-2k}$.

Số hạng này không phụ thuộc $x$ khi $12 - 2k = 0 \Leftrightarrow k = 6$. Vậy số hạng thứ $7$ của khai triển không phụ thuộc $x$ và có giá trị bằng:
$$C_{12}^6 = \frac{12!}{6!6!} = \frac{7\cdot 8\cdot 9\cdot 10\cdot 11\cdot 12}{1\cdot 2\cdot 3\cdot 4\cdot 5\cdot 6} = 924.$$

**2. (1,5 điểm)** Rõ ràng hai đường thẳng không song song. Để tìm giao điểm ta giải hệ:
$$\begin{cases} -2a + 1 = t - 1 \\ a - 2 = -t \\ 3a + 4 = 3t - 2 \end{cases} \Rightarrow a = 0,\; t = 2 \Rightarrow x = 1,\; y = -2,\; z = 4.$$

Vậy giao điểm của hai đường thẳng là $A(1, -2, 4)$, nghĩa là hai đường thẳng nằm trên một mặt phẳng.

Giả sử $\vec{n} = (A, B, C)$ là véctơ pháp tuyến của mặt phẳng vuông góc với cả $2$ đường thẳng đã cho thì ta có hệ:
$$\begin{cases} -2A + B + 3C = 0 \\ A - B + 3C = 0. \end{cases}$$

Chọn $A = 1 \Rightarrow C = \dfrac{1}{6},\; B = \dfrac{3}{2}$. Vậy phương trình mặt phẳng chứa $2$ đường thẳng đã cho là:
$$1(x - 1) + \frac{3}{2}(y + 2) + \frac{1}{6}(z - 4) = 0 \quad \text{hay} \quad 6x + 9y + z + 8 = 0.$$
