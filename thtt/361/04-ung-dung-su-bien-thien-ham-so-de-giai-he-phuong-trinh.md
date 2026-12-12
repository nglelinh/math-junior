---
layout: thtt_article
title: "Ứng dụng sự biến thiên hàm số để giải một số bài toán về hệ phương trình"
slug: "04-ung-dung-su-bien-thien-ham-so-de-giai-he-phuong-trinh"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 361
month: "07"
year: 2007
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/361/04-ung-dung-su-bien-thien-ham-so-de-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

### Một số lưu ý chung

1) Phương trình $f(x) = m$ có nghiệm khi và chỉ khi $m$ thuộc tập giá trị của hàm số $y = f(x)$ và số nghiệm của phương trình (PT) là số giao điểm của đồ thị hàm số (HS) $y = f(x)$ với đường thẳng $y = m$.

2) Khi gặp hệ PT dạng

$$\begin{cases} f(x) = f(y) & (1) \\ g(x, y) = 0 & (2) \end{cases}$$

Ta có thể tìm lời giải theo một trong hai hướng sau:

- **Hướng 1.** $\text{PT}(1) \iff f(x) - f(y) = 0 \quad (3)$. Tìm cách đưa (3) về một PT tích.
- **Hướng 2.** Xét HS $y = f(t)$. Ta thường gặp trường hợp HS liên tục trong tập xác định của nó.
  - Nếu HS $y = f(t)$ đơn điệu, thì từ (1) suy ra $x = y$. Khi đó bài toán đưa về giải hoặc biện luận PT (2) theo ẩn $x$.
  - Nếu HS $y = f(t)$ có một cực trị tại $t = a$ thì nó thay đổi chiều biến thiên một lần khi qua $a$. Từ (1) suy ra $x = y$ hoặc $x, y$ nằm về hai phía của $a$ (xem thí dụ 2).

3) Nếu hệ PT ba ẩn $x, y, z$ không thay đổi khi hoán vị vòng quanh đối với $x, y, z$ thì không mất tính tổng quát có thể giả thiết $x = \max(x, y, z)$. Nghĩa là $x \ge y, x \ge z$ (xem thí dụ 3).

Việc sử dụng khảo sát biến thiên của HS để giải hoặc biện luận một số hệ PT tạo nên sự phong phú về thể loại và phương pháp giải toán, phù hợp với các kì thi tuyển sinh vào Đại học. Sau đây là một số thí dụ minh họa.

### Giải hệ phương trình

#### Thí dụ 1

*Giải hệ phương trình*

$$\begin{cases} e^x - e^y = x - y & (1) \\ \log_2 \dfrac{x}{2} + \log_{\sqrt{2}} 4y^3 = 10 & (2) \end{cases}$$

**Lời giải.** ĐK: $x > 0, y > 0$. PT (1) được viết lại dưới dạng

$$e^x - x = e^y - y \qquad (3)$$

Xét HS $f(t) = e^t - t$, có $f'(t) = e^t - 1 > 0, \, \forall t > 0$. Do đó HS $f(t)$ đồng biến khi $t > 0$.

Từ (3) suy ra

$$\begin{cases} f(x) = f(y) \\ x > 0, y > 0 \end{cases} \implies x = y.$$

Thay vào (2) được $\log_2 \dfrac{x}{2} + \log_{\sqrt{2}} 4x^3 = 10 \iff \log_2 x - 1 + 2(2 + 3\log_2 x) = 10$, hay $\log_2 x = 1$.

Hệ có nghiệm duy nhất $(x; y) = (2; 2)$.

#### Thí dụ 2

*Giải hệ phương trình*

$$\begin{cases} \ln(1+x) - \ln(1+y) = x - y & (1) \\ 2x^2 - 5xy + y^2 = 0 & (2) \end{cases}$$

**Lời giải.** ĐK: $x > -1, y > -1$. PT (1) của hệ được viết lại dưới dạng

$$\ln(1+x) - x = \ln(1+y) - y \qquad (3)$$

Xét HS $f(t) = \ln(1+t) - t$, với $t \in (-1; +\infty)$ có $f'(t) = \dfrac{1}{1+t} - 1 = \dfrac{-t}{1+t}$. Ta thấy $f'(t) = 0 \iff t = 0$.

HS $f(t)$ đồng biến trong $(-1; 0)$ và nghịch biến trong $(0; +\infty)$. Ta có $(3) \iff f(x) = f(y)$. Lúc đó $x = y$ hoặc $xy < 0$ (nếu $x, y$ thuộc cùng một khoảng đơn điệu thì $x = y$, trong trường hợp ngược lại thì $xy < 0$).

Nếu $xy < 0$ thì vế trái của (2) luôn dương, PT không thỏa mãn.

Nếu $x = y$, thay vào PT (2), ta được nghiệm của hệ là $x = y = 0$.

#### Thí dụ 3

*Giải hệ phương trình*

$$\begin{cases} x^3 - 3x^2 + 5x + 1 = 4y \\ y^3 - 3y^2 + 5y + 1 = 4z \\ z^3 - 3z^2 + 5z + 1 = 4x \end{cases}$$

**Lời giải.** Xét HS $f(t) = t^3 - 3t^2 + 5t + 1$, có $f'(t) = 3t^2 - 6t + 5 > 0, \, \forall t$. Do đó HS $f(t)$ luôn đồng biến.

Hệ PT có dạng

$$\begin{cases} f(x) = 4y \\ f(y) = 4z \\ f(z) = 4x \end{cases}$$

Vì hệ không thay đổi khi hoán vị vòng quanh đối với $x, y, z$ nên có thể giả thiết $x \ge y, x \ge z$.

Nếu $x > y$ thì $f(x) > f(y) \implies y > z \implies f(y) > f(z) \implies z > x$. Mâu thuẫn.

Tương tự nếu $x > z$ ta cũng đi đến mâu thuẫn, suy ra $x = y = z$.

Từ một PT trong hệ, ta có $x^3 - 3x^2 + x + 1 = 0 \iff (x-1)(x^2 - 2x - 1) = 0$.

Ta được nghiệm của hệ: $x = y = z = 1$; $x = y = z = 1 \pm \sqrt{2}$.

*Nhận xét.* Xét hệ PT có dạng $\begin{cases} f(x) = g(y) \\ f(y) = g(z) \\ f(z) = g(x). \end{cases}$ Nếu các HS $f(t), g(t)$ cùng đồng biến (hoặc cùng nghịch biến) thì lí luận như trên, ta suy ra $x = y = z$.

### Biện luận hệ phương trình

#### Thí dụ 4

*Tìm $m$ để hệ phương trình sau có nghiệm*

$$\begin{cases} \sqrt{x+1} + \sqrt{3-y} = m & (1) \\ \sqrt{y+1} + \sqrt{3-x} = m & (2) \end{cases}$$

**Lời giải.** ĐK: $-1 \le x, y \le 3$. Trừ theo vế của (1) cho (2) và chuyển vế, ta được:

$$\sqrt{x+1} - \sqrt{3-x} = \sqrt{y+1} - \sqrt{3-y} \qquad (3)$$

Dễ thấy HS $f(t) = \sqrt{t+1} - \sqrt{3-t}$ đồng biến trên $(-1; 3)$ nên từ (3) suy ra $x = y$. Khi đó từ (1) có $\sqrt{x+1} + \sqrt{3-x} = m$.

Xét HS $g(x) = \sqrt{x+1} + \sqrt{3-x}$, ta có $g(x)$ liên tục trên $[-1; 3]$ và

$$g'(x) = \frac{1}{2\sqrt{x+1}} - \frac{1}{2\sqrt{3-x}}, \quad g'(x) = 0 \iff x = 1.$$

Ta có $g(-1) = 2$, $g(1) = 2\sqrt{2}$, $g(3) = 2$. Từ đó $2 \le g(x) \le 2\sqrt{2}$.

Vậy hệ có nghiệm khi $2 \le m \le 2\sqrt{2}$.

#### Thí dụ 5

*Chứng minh rằng với mọi $m > 0$, hệ phương trình sau có nghiệm duy nhất*

$$\begin{cases} 3x^2 y - 2y^2 - m = 0 & (1) \\ 3y^2 x - 2x^2 - m = 0 & (2) \end{cases}$$

**Lời giải.** Nếu $y \le 0$ thì vế trái của (1) âm, PT không thỏa mãn, suy ra $y > 0$. Tương tự có $x > 0$.

Trừ theo vế của (1) cho (2), ta được

$$3x^2 y - 3y^2 x + 2x^2 - 2y^2 = 0 \iff (x-y)(3xy + 2x + 2y) = 0.$$

Vì $x, y > 0$ nên $3xy + 2x + 2y > 0$. Ta được $x - y = 0$ hay $x = y$. Khi đó, từ PT (1) có $3x^3 - 2x^2 = m$.

Xét HS $f(x) = 3x^3 - 2x^2$, có $f'(x) = 9x^2 - 4x$. Ta thấy $f'(x) = 0 \iff x = 0$ hoặc $x = \dfrac{4}{9}$.

HS đồng biến trong $(-\infty; 0)$ và $\left(\dfrac{4}{9}; +\infty\right)$, nghịch biến trong $\left(0; \dfrac{4}{9}\right)$, $f_{\text{CĐ}} = f(0) = 0$, $f_{\text{CT}} = f\left(\dfrac{4}{9}\right) < 0$.

Vậy với mọi $m > 0$, PT $f(x) = m$ có một nghiệm $x > 0$. Do đó với $m > 0$, hệ có nghiệm duy nhất $x = y > 0$ (bạn đọc tự vẽ đồ thị hoặc lập bảng biến thiên của HS để kiểm tra kết quả trên).

### Bài luyện tập

**1. Giải các hệ phương trình:**

a) $\begin{cases} \cos x = 1 - \dfrac{y^2}{2} \\[6pt] \cos y = 1 - \dfrac{x^2}{2} \end{cases}$

b) $\begin{cases} x = \sin y \\ y = \sin z \\ z = \sin x \end{cases}$

c) $\begin{cases} \ln x - \ln y = x - y \\[4pt] 2^{x+y} \cdot 3^{\frac{x+1}{y}} = 36 \end{cases}$

**2. Tìm $m$ để các hệ PT sau có nghiệm:**

a) $\begin{cases} x - y = \cos x - \cos y \\ 2\sin x - 3\cos y = m \end{cases}$

b) $\begin{cases} \cos x + \cos y = -1 \\ \cos 3x + \cos 3y = m. \end{cases}$

**3.** Giả sử $x, y$ là nghiệm của hệ phương trình $\begin{cases} x + y = m \\ x^2 + y^2 = m. \end{cases}$ Hãy tìm giá trị lớn nhất và nhỏ nhất của $x^3 + y^3$.
