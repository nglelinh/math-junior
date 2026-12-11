---
layout: thtt_article
title: "Một số lưu ý khi giải đề thi tuyển sinh Đại học khối A năm 2002"
slug: "04-mot-so-luu-y-khi-giai-de-thi-tuyen-sinh-dh-khoi-a-2002"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng – Đặng Thanh Hải"
issue: 301
month: "07"
year: 2002
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/301/04-mot-so-luu-y-khi-giai-de-thi-tuyen-sinh-dh-khoi-a-2002/
---

Qua việc giải đề thi tuyển sinh đại học khối A năm nay, chúng tôi trình bày một số lưu ý về phương pháp giải các loại toán có trong đề thi. Ngoài ra, xin nêu thêm một số bài dành cho các bạn có nhu cầu luyện tập thêm.

## Câu I

Cho hàm số
$$y = -x^3 + 3mx^2 + 3(1 - m^2)x + m^3 - m^2 \qquad (1)$$
($m$ là tham số).

1. Khảo sát sự biến thiên và vẽ đồ thị hàm số (1) khi $m = 1$.
2. Tìm $k$ để phương trình $-x^3 + 3x^2 + k^3 - 3k^2 = 0$ (2) có ba nghiệm phân biệt.
3. Viết phương trình đường thẳng đi qua hai điểm cực trị của đồ thị hàm số (1).

### Hướng dẫn giải

1. Với $m = 1$, ta được hàm số $y = -x^3 + 3x^2$. (Các bạn tự giải). Đồ thị như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/cau-1-do-thi-ham-bac-3.svg' | relative_url }}" alt="Đồ thị hàm số y = -x^3 + 3x^2">
  <figcaption>Đồ thị hàm số $y = -x^3 + 3x^2$</figcaption>
</figure>

2. Có các cách giải sau:

*Cách 1: Sử dụng đồ thị.* Đặt $m = -k^3 + 3k^2$, ta được phương trình (2) trở thành $-x^3 + 3x^2 = m$ (3). Phương trình (3) có 3 nghiệm phân biệt khi và chỉ khi đường thẳng $y = m$ cắt đồ thị hàm số $y = -x^3 + 3x^2$ tại 3 điểm phân biệt. Từ đồ thị ta được $0 < m < 4$. Giải $0 < -k^3 + 3k^2 < 4$:
$$\begin{cases} k^2(3 - k) > 0 \\ (k + 1)(k - 2)^2 > 0 \end{cases} \iff \begin{cases} -1 < k < 3 \\ k \ne 0,\; k \ne 2. \end{cases}$$

*Cách 2: Biện luận số nghiệm phương trình.*
$$-x^3 + 3x^2 + k^3 - 3k^2 = 0 \iff (k - x)\left[x^2 - (3 - k)x + k^2 - 3k\right] = 0.$$
PT này có nghiệm $x = k$ nên $f(x) = x^2 - (3 - k)x + k^2 - 3k = 0$ phải có 2 nghiệm phân biệt khác $k$. Điều kiện:
$$\begin{cases} \Delta > 0 \\ f(k) \ne 0. \end{cases}$$
Ta có $\Delta = -3k^2 + 6k + 9 > 0 \iff -1 < k < 3$; $f(k) = 3k^2 - 6k \ne 0 \iff k \ne 0,\; k \ne 2$. Kết hợp lại cũng được kết quả trên.

*Cách 3.* PT (2) có 3 nghiệm phân biệt nghĩa là đồ thị hàm số $y(x) = -x^3 + 3x^2 + k^3 - 3k^2$ cắt trục hoành tại 3 điểm phân biệt, hay là:
$$\begin{cases} y'(x) = 0 \text{ có 2 nghiệm phân biệt và } y'(x) \text{ đổi dấu qua các nghiệm đó} & (4) \\ y_{\text{CĐ}} \cdot y_{\text{CT}} < 0. & (5) \end{cases}$$
Từ (4) có $y'(x) = -3x^2 + 6x = -3x(x - 2) = 0$ có 2 nghiệm phân biệt là $x_1 = 0,\; x_2 = 2$ và $y'$ đổi dấu qua chúng. Từ (5) có:
$$y(0) \cdot y(2) < 0 \iff (k^3 - 3k^2)(k^3 - 3k^2 + 4) < 0 \iff k^2(k - 2)^2(k + 1)(k - 3) < 0.$$
Từ đó cũng suy ra kết quả trên.

3. Ta có $y' = -3x^2 + 6mx + 3(1 - m^2)$. Biệt thức $\Delta' = 9$ nên PT $y' = 0$ luôn có 2 nghiệm phân biệt $x_1, x_2$ và đổi dấu qua 2 nghiệm đó. Đồ thị hàm số (1) có 2 điểm cực trị $M_1(x_1, y_1)$ và $M_2(x_2, y_2)$.

*Cách 1.* Từ $y' = 0$ có $x_1 = m - 1,\; x_2 = m + 1$. Thay vào (1) ta tính được $y_1, y_2$ rồi thay vào PT $\dfrac{y - y_1}{x - x_1} = \dfrac{y_2 - y_1}{x_2 - x_1}$ được PT $y = 2x - m^2 + m$ phải tìm.

*Cách 2.* Thực hiện chia đa thức:
$$y = y'\left(\frac{x}{3} - \frac{m}{3}\right) + 2x - m^2 + m.$$
Vì tại các điểm cực trị $M_1, M_2$ có $y'(x_1) = y'(x_2) = 0$ nghĩa là có $y_1 = 2x_1 - m^2 + m$ và $y_2 = 2x_2 - m^2 + m$. Qua hai điểm $M_1, M_2$ xác định duy nhất đường thẳng có PT $y = 2x - m^2 + m$.

**Lưu ý:** Câu hỏi tương tự với hàm số $y = \dfrac{ax^2 + bx + c}{a'x + b'} = \dfrac{u(x)}{v(x)}$ cũng giải được bằng cách 2. Giả sử đồ thị hàm số này có 2 điểm cực trị thì $y' = 0 \implies vu' - uv' = 0 \implies \dfrac{u}{v} = \dfrac{u'}{v'}$. Lúc đó $y = \dfrac{u}{v} = \dfrac{u'}{v'} = \dfrac{2ax + b}{a'}$. Đó là PT đường thẳng đi qua hai điểm cực trị.

**Bài tập 1.** Cho hàm số $y = \dfrac{x^2 - (3m + 1)x + 4m}{2x - 1}$. Tìm $m$ để hàm số có cực trị và hai điểm cực đại, cực tiểu của đồ thị đối xứng với nhau qua đường thẳng $x + y + 1 = 0$. *(Đ/s: $m = 1$).*

## Câu II

Cho phương trình:
$$\log_3^2 x + \sqrt{\log_3^2 x + 1} - 2m - 1 = 0 \qquad (1)$$
($m$ là tham số).

1. Giải phương trình (1) khi $m = 2$.
2. Tìm $m$ để phương trình (1) có ít nhất một nghiệm thuộc đoạn $\left[1;\; 3^{\sqrt{3}}\right]$.

### Hướng dẫn giải

Điều kiện: $x > 0$. Đặt $t = \sqrt{\log_3^2 x + 1}$ với $t \ge 1$. Ta được PT:
$$t^2 + t - 2m - 2 = 0. \qquad (2)$$

1. Với $m = 2$, PT (2) trở thành $t^2 + t - 6 = 0 \iff \left[\begin{array}{l} t = 2 \\ t = -3 \text{ (loại)}. \end{array}\right.$
Với $t = 2$, ta có $\log_3^2 x = 3$, từ đó $\log_3 x = \pm \sqrt{3}$, $x = 3^{\pm\sqrt{3}}$.

2. Ta có $1 \le x \le 3^{\sqrt{3}} \iff 0 \le \log_3 x \le \sqrt{3} \iff 1 \le t \le 2$.
Do đó PT (1) có ít nhất một nghiệm $x \in \left[1;\; 3^{\sqrt{3}}\right] \iff$ PT (2) có nghiệm $t \in [1; 2]$.
Đặt $f(t) = t^2 + t - 2$ thì PT (2) trở thành $f(t) = 2m$.
Với $1 \le t \le 2$ ta có $f'(t) = 2t + 1 > 0$ nên hàm số $f(t)$ đồng biến, do đó $f(1) \le f(t) \le f(2) \implies 0 \le 2m \le 4$. Ta được $0 \le m \le 2$ thỏa mãn yêu cầu của đề bài.

**Lưu ý:** Phương trình $f(x) = k$ ($k$ là tham số) có ít nhất một nghiệm $x \in (\alpha; \beta)$ khi và chỉ khi $k$ thuộc tập giá trị của hàm số với $x \in (\alpha; \beta)$. Do đó ta có thể sử dụng đạo hàm để xét sự biến thiên của hàm số, từ đó suy ra tập giá trị của $k$.

**Bài tập 2.** Tìm $m$ để hệ phương trình sau có nghiệm:
$$\begin{cases} \sqrt{2x} + \sqrt{3 - y} = m \\ \sqrt{2y} + \sqrt{3 - x} = m. \end{cases}$$
*Hướng dẫn:* Trừ từng vế của các phương trình rồi chứng minh $x = y$. Hệ có nghiệm khi phương trình $f(x) = \sqrt{2x} + \sqrt{3 - x} = m$ có nghiệm. Sử dụng đạo hàm, tìm tập giá trị của hàm số $f(x)$ từ đó suy ra giá trị $m$. *(Đ/s: $\sqrt{3} \le m \le 3$).*

## Câu III

1. Tìm nghiệm thuộc khoảng $(0, 2\pi)$ của phương trình:
$$5\left(\sin x + \frac{\cos 3x + \sin 3x}{1 + 2\sin 2x}\right) = \cos 2x + 3. \qquad (1)$$
2. Tính diện tích hình phẳng giới hạn bởi các đường: $y = |x^2 - 4x + 3|,\; y = x + 3$.

### Hướng dẫn giải

1. Điều kiện $\sin 2x \ne -\dfrac{1}{2}$.
$$(1) \iff \frac{5(\sin x + 2\sin x \sin 2x + \cos 3x + \sin 3x)}{1 + 2\sin 2x} = \cos 2x + 3. \qquad (2)$$
Biến đổi tử thức vế trái (2) được:
$$\sin x + \cos x - \cos 3x + \cos 3x + \sin 3x = \cos x + 2\sin 2x \cos x.$$
Thay vào (2) và biến đổi vế phải (2) có:
$$(2) \iff \frac{5(\cos x + 2\sin 2x \cos x)}{1 + 2\sin 2x} = 2\cos^2 x + 2 \iff 2\cos^2 x - 5\cos x + 2 = 0.$$
Giải hệ PT bậc 2 đối với $\cos x$ và chú ý $\cos x \le 1$, ta được $\cos x = \dfrac{1}{2}$.
Trong $(0, 2\pi)$ có các nghiệm $x = \dfrac{\pi}{3},\; x = \dfrac{5\pi}{3}$ thỏa mãn điều kiện $1 + 2\sin 2x \ne 0$.

2. Xét phương trình hoành độ giao điểm $|x^2 - 4x + 3| = x + 3$ (3).
- Nếu $x \le 1$ hoặc $x \ge 3$: PT (3) $\iff x^2 - 5x = 0 \iff x = 0,\; x = 5$.
- Nếu $1 < x < 3$: PT (3) $\iff x^2 - 3x + 6 = 0$, vô nghiệm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/cau-3-dien-tich-hinh-phang.svg' | relative_url }}" alt="Hình phẳng giới hạn bởi y = |x^2 - 4x + 3| và y = x + 3">
  <figcaption>Hình phẳng giới hạn bởi $y = |x^2 - 4x + 3|$ và $y = x + 3$</figcaption>
</figure>

Ta cần tính:
$$\begin{aligned}
S &= \int_0^1 \left[x + 3 - (x^2 - 4x + 3)\right]\,dx + \int_1^3 (x + 3 + x^2 - 4x + 3)\,dx + \int_3^5 \left[x + 3 - (x^2 - 4x + 3)\right]\,dx \\
&= \int_0^1 (5x - x^2)\,dx + \int_1^3 (x^2 - 3x + 6)\,dx + \int_3^5 (5x - x^2)\,dx \\
&= \left.\left(\frac{5x^2}{2} - \frac{x^3}{3}\right)\right|_0^1 + \left.\left(\frac{x^3}{3} - \frac{3x^2}{2} + 6x\right)\right|_1^3 + \left.\left(\frac{5x^2}{2} - \frac{x^3}{3}\right)\right|_3^5 = \frac{109}{6} \text{ (đvdt)}.
\end{aligned}$$
