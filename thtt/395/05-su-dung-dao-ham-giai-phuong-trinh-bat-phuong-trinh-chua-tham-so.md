---
layout: thtt_article
title: "Sử dụng đạo hàm để giải các phương trình, bất phương trình, hệ phương trình chứa tham số"
slug: "05-su-dung-dao-ham-giai-phuong-trinh-bat-phuong-trinh-chua-tham-so"
section: "Chuẩn bị thi vào đại học"
author: "Huỳnh Duy Thủy (GV THPT Tăng Bạt Hổ, Hoài Nhơn, Bình Định)"
issue: 395
month: "05"
year: 2010
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/395/05-su-dung-dao-ham-giai-phuong-trinh-bat-phuong-trinh-chua-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán *Tìm giá trị tham số để phương trình, bất phương trình, hệ phương trình có nghiệm* là bài toán quan trọng và thường gặp trong kì thi tuyển sinh vào các trường Đại học, Cao đẳng.

Bài viết này trao đổi cách vận dụng đạo hàm để giải những bài toán thuộc dạng trên.

### I. Kiến thức cần nhớ

Trước hết chúng ta cần nắm vững các mệnh đề sau:

Cho hàm số $y = f(x)$ liên tục trên tập $D$.

1) Phương trình $f(x) = m$ có nghiệm $x \in D \Leftrightarrow \min\limits_{x \in D} f(x) \le m \le \max\limits_{x \in D} f(x)$;

2) Bất phương trình $f(x) \le m$ có nghiệm $x \in D \Leftrightarrow \min\limits_{x \in D} f(x) \le m$;

3) Bất phương trình $f(x) \le m$, nghiệm đúng với mọi $x \in D \Leftrightarrow \max\limits_{x \in D} f(x) \le m$;

4) Bất phương trình $f(x) \ge m$, có nghiệm với mọi $x \in D$ *(nghĩa là có nghiệm $x \in D$)* $\Leftrightarrow \max\limits_{x \in D} f(x) \ge m$;

5) Bất phương trình $f(x) \ge m$, nghiệm đúng với mọi $x \in D \Leftrightarrow \min\limits_{x \in D} f(x) \ge m$;

6) Cho hàm số $y = f(x)$ đơn điệu trên tập $D$. Khi đó $f(u) = f(v) \Leftrightarrow u = v$ (với mọi $u, v \in D$).

### II. Phương pháp giải

Để giải bài toán tìm giá trị tham số $m$ để phương trình (PT), bất phương trình (BPT) có nghiệm ta có thể thực hiện thứ tự như sau:

- Biến đổi PT (BPT) về dạng $f(x) = g(m)$ (hoặc $f(x) \ge g(m)$; hoặc $f(x) \le g(m)$).
- Tìm tập xác định $D$ của hàm số $f(x)$.
- Tính $f'(x)$.
- Lập bảng biến thiên của hàm số $f(x)$.
- Xác định $\max\limits_{x \in D} f(x)$, $\min\limits_{x \in D} f(x)$.
- Vận dụng một trong các mệnh đề đã nêu ở phần trên, rút ra kết luận cho bài toán.

*Lưu ý.* Trường hợp PT (BPT) chứa các biểu thức phức tạp ta làm như sau:
- Đặt ẩn số phụ $t = \varphi(x)$.
- Từ điều kiện ràng buộc của ẩn $x$, tìm điều kiện cho ẩn số $t$.
- Đưa PT (BPT) ẩn số $x$ về PT (BPT) ẩn số $t$. Ta được $f(t) = h(m)$ (hoặc $f(t) \ge h(m)$; hoặc $f(t) \le h(m)$).
- Lập bảng biến thiên của hàm số $f(t)$.
- Từ bảng biến thiên rút ra kết luận bài toán.

### III. Một số thí dụ

**Thí dụ 1.** *Tìm tất cả các giá trị của tham số $m$ để phương trình*
$$\sqrt{x} + \sqrt{9 - x} = \sqrt{-x^2 + 9x + m} \quad (1)$$
*có nghiệm.*

**Lời giải.** Điều kiện $0 \le x \le 9$.
$$\text{PT}(1) \Leftrightarrow x + 9 - x + 2\sqrt{x(9 - x)} = -x^2 + 9x + m \Leftrightarrow 9 + 2\sqrt{-x^2 + 9x} = -x^2 + 9x + m \quad (2)$$

Đặt $t = \sqrt{-x^2 + 9x}$. Ta có $t' = \dfrac{-2x + 9}{2\sqrt{-x^2 + 9x}}$; $t' = 0 \Leftrightarrow x = \dfrac{9}{2}$.

| $x$ | $0$ | | $\dfrac{9}{2}$ | | $9$ |
|---|---|---|---|---|---|
| $t'$ | | $+$ | $0$ | $-$ | |
| $t$ | $0$ | $\nearrow$ | $\dfrac{9}{2}$ | $\searrow$ | $0$ |

Do đó $0 \le t \le \dfrac{9}{2}$. Khi đó PT(2) trở thành
$$9 + 2t = t^2 + m \Leftrightarrow -t^2 + 2t + 9 = m \quad (3)$$

Xét hàm số $f(t) = -t^2 + 2t + 9$, với $0 \le t \le \dfrac{9}{2}$. Ta có $f'(t) = -2t + 2$; $f'(t) = 0 \Leftrightarrow t = 1$.

Lập bảng biến thiên hàm $f(t)$ trên $\left[0; \dfrac{9}{2}\right]$:

| $t$ | $0$ | | $1$ | | $\dfrac{9}{2}$ |
|---|---|---|---|---|---|
| $f'(t)$ | | $+$ | $0$ | $-$ | |
| $f(t)$ | $9$ | $\nearrow$ | $10$ | $\searrow$ | $-\dfrac{9}{4}$ |

PT(1) có nghiệm $x \in [0; 9]$ khi và chỉ khi PT(3) có nghiệm $t \in \left[0; \dfrac{9}{2}\right]$. Điều này xảy ra khi và chỉ khi $-\dfrac{9}{4} \le m \le 10$. $\blacksquare$

**Thí dụ 2.** *Cho phương trình*
$$\sqrt{\log_2^2 x + \log_{\frac{1}{2}} x^2 - 3} = m(\log_2 x - 3) \quad (1)$$
*Tìm $m$ để phương trình có nghiệm $x \in [32; +\infty)$.*

**Lời giải.** Từ ĐK bài ra ta thấy $\log_2 x \ge 5$, suy ra $(\log_2 x - 3) \ge 2$ nên $m \ge 0$.
$$\text{PT}(1) \Leftrightarrow \sqrt{\log_2^2 x - 2\log_2 x - 3} = m(\log_2 x - 3) \Leftrightarrow \log_2^2 x - 2\log_2 x - 3 = m^2(\log_2 x - 3)^2 \quad (2)$$

Đặt $t = \log_2 x$ ($t \ge 5$). PT(2) trở thành
$$t^2 - 2t - 3 = m^2(t - 3)^2 \Leftrightarrow m^2 = \frac{t + 1}{t - 3} \quad (3)$$

Xét hàm số $f(t) = \dfrac{t + 1}{t - 3}$ (với $t \ge 5$). Ta có $f'(t) = \dfrac{-4}{(t - 3)^2} < 0$, với mọi $t \ge 5$. Bảng biến thiên:

| $t$ | $5$ | | $+\infty$ |
|---|---|---|---|
| $f'(t)$ | | $-$ | |
| $f(t)$ | $3$ | $\searrow$ | $1$ |

PT(1) có nghiệm $x \in [32; +\infty)$ khi và chỉ khi PT(3) có nghiệm $t \ge 5$, điều này xảy ra khi $1 < m^2 \le 3$. Kết hợp với $m \ge 0$, ta được $1 < m \le \sqrt{3}$. $\blacksquare$

**Thí dụ 3.** *Tìm $m$ để phương trình*
$$3\sqrt{\tan x + 1}(\sin x + 2\cos x) = m(\sin x + 3\cos x) \quad (1)$$
*có nghiệm duy nhất thuộc khoảng $\left(0; \dfrac{\pi}{2}\right)$.*

**Lời giải.** Xét $x \in \left(0; \dfrac{\pi}{2}\right)$, khi đó $\sin x > 0$, $\cos x > 0$, $\tan x > 0$ và $\sin x + 3\cos x > 0$.
$$\text{PT}(1) \Leftrightarrow 3\sqrt{\tan x + 1}\cdot\left(\frac{\sin x + 2\cos x}{\sin x + 3\cos x}\right) = m \Leftrightarrow 3\sqrt{\tan x + 1}\cdot\left(\frac{\tan x + 2}{\tan x + 3}\right) = m \quad (2)$$

Đặt $t = \tan x$, $t > 0$, PT(2) thành
$$3\sqrt{t + 1}\cdot\frac{t + 2}{t + 3} = m \quad (3)$$

Xét hàm số $f(t) = 3\sqrt{t + 1}\cdot\dfrac{t + 2}{t + 3}$ ($t > 0$).
$$f'(t) = \frac{3}{2\sqrt{t + 1}}\cdot\frac{t + 2}{t + 3} + \frac{3\sqrt{t + 1}}{(t + 3)^2} > 0;\; \forall t > 0.$$

Ta có bảng biến thiên:

| $t$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(t)$ | | $+$ | |
| $f(t)$ | $2$ | $\nearrow$ | $+\infty$ |

Ứng với mỗi $t > 0$ thỏa mãn PT(3), ta được đúng một nghiệm $x \in \left(0; \dfrac{\pi}{2}\right)$ của PT(1). Do đó PT(1) có nghiệm duy nhất $x \in \left(0; \dfrac{\pi}{2}\right)$ khi và chỉ khi PT(3) có duy nhất nghiệm $t > 0$. Căn cứ vào bảng biến thiên ta suy ra $m > 2$. $\blacksquare$

**Thí dụ 4.** *Tìm $m$ để bất phương trình*
$$m(\sqrt{x^2 - 2x + 2} + 1) + x(2 - x) \le 0 \quad (1)$$
*có nghiệm $x \in [0; 1 + \sqrt{3}]$.*

**Lời giải.** Đặt $t = \sqrt{x^2 - 2x + 2}$. Ta có $t' = \dfrac{2x - 2}{2\sqrt{x^2 - 2x + 2}}$; $t' = 0 \Leftrightarrow x = 1$.

Ta có bảng biến thiên:

| $x$ | $0$ | | $1$ | | $1 + \sqrt{3}$ |
|---|---|---|---|---|---|
| $t'$ | | $-$ | $0$ | $+$ | |
| $t$ | $\sqrt{2}$ | $\searrow$ | $1$ | $\nearrow$ | $2$ |

Từ đó $1 \le t \le 2$. Với $1 \le t \le 2$, ta biến đổi $t = \sqrt{x^2 - 2x + 2} \Leftrightarrow t^2 = x^2 - 2x + 2 \Leftrightarrow t^2 - 2 = -x(2 - x)$. BPT(1) trở thành
$$m(t + 1) \le t^2 - 2 \Leftrightarrow m \le \frac{t^2 - 2}{t + 1} \quad (2)$$

Xét hàm số $f(t) = \dfrac{t^2 - 2}{t + 1}$ ($1 \le t \le 2$).
$$f'(t) = \frac{t^2 + 2t + 2}{(t + 1)^2} > 0, \quad \forall t \in [1; 2].$$

Suy ra hàm số $f(t)$ đồng biến trên $[1; 2]$. Bảng biến thiên:

| $t$ | $1$ | | $2$ |
|---|---|---|---|
| $f'(t)$ | | $+$ | |
| $f(t)$ | $-\dfrac{1}{2}$ | $\nearrow$ | $\dfrac{2}{3}$ |

*(Lưu ý: Bản in gốc trang 8 ghi $\frac{1}{2}$ tại $t=1$, giá trị đúng là $f(1) = -\frac{1}{2}$.)*

Từ bảng biến thiên, BPT(1) có nghiệm $x \in [0; 1 + \sqrt{3}]$ khi và chỉ khi BPT(2) có nghiệm $t \in [1; 2]$. Điều này xảy ra khi $m \le \max\limits_{t \in [1; 2]} f(t) = f(2) = \dfrac{2}{3}$. $\blacksquare$

### Bài tập tự luyện

Để kết thúc bài báo xin mời bạn hãy sử dụng phương pháp trên để giải một số bài tập cùng loại sau đây:

1. Tìm $m$ để phương trình $\sqrt{x + 1} + \sqrt{8 - x} + \sqrt{(x + 1)(8 - x)} = m$ có nghiệm.
2. Tìm $a$ để phương trình $\dfrac{3x^2 - 1}{\sqrt{2x - 1}} = \sqrt{2x - 1} + ax$ có nghiệm duy nhất.
3. Tìm giá trị lớn nhất của $a$ để bất phương trình $\sqrt{a^3}(x - 1)^2 + \dfrac{\sqrt{a}}{(x - 1)^2} \le \sqrt[4]{a^3}\left|\sin\dfrac{\pi x}{2}\right|$ có ít nhất một nghiệm.
4. Tìm $m$ để mọi $x \in [0; 2]$ đều thỏa mãn bất phương trình $\log_2\sqrt{x^2 - 2x + m} + 4\sqrt{\log_4(x^2 - 2x + m)} \le 5$.
5. Tìm $m$ để bất phương trình $\log_5(x^2 + 4x + m) - \log_5(x^2 + 1) < 1$ nghiệm đúng với mọi $x \in (2; 3)$.
6. Tìm tất cả các giá trị của tham số $a$ để bất phương trình $a\cdot 2^{x+1} + (2a + 1)(3 - \sqrt{5})^x + (3 + \sqrt{5})^x < 0$ nghiệm đúng với mọi $x \le 0$.
