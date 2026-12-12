---
layout: thtt_article
title: "Một số dạng toán về phương trình, bất phương trình, hệ phương trình có chứa tham số thường gặp giải bằng phương pháp đạo hàm"
slug: "05-mot-so-dang-toan-phuong-trinh-bat-phuong-trinh-he-phuong-trinh-chua-tham-so"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Phạm Trọng Thư (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 443
month: "05"
year: 2014
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/443/05-mot-so-dang-toan-phuong-trinh-bat-phuong-trinh-he-phuong-trinh-chua-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Những năm gần đây trong đề thi tuyển sinh vào các trường Đại học và Cao đẳng thường có câu giải phương trình (PT), bất phương trình (BPT), hệ phương trình (HPT) liên quan đến tham số. Có lẽ đây là dạng toán mà nhiều học sinh lúng túng nhất. Trong bài viết này tác giả chỉ trình bày một số dạng toán mà chúng ta thường hay gặp (như xác định tham số để PT, BPT và HPT có nghiệm, có $k$ nghiệm, nghiệm đúng với mọi $x$ thuộc tập $D$ nào đó,...) và phương pháp giải các dạng toán đó là khảo sát hàm số bằng đạo hàm hay còn gọi là phương pháp đạo hàm. Chúng tôi muốn nêu ra điều đó qua các thí dụ điển hình để giúp các bạn tìm hiểu thêm các dạng toán trên.

**Thí dụ 1.** *Tìm các giá trị của tham số $m$ để phương trình sau có nghiệm*

$$2\sqrt{-x^2 - 2x + 3} - (m - 1)(\sqrt{x + 3} + \sqrt{1 - x}) + m + 1 = 0 \tag{1}$$

**Lời giải.** Đặt $t = \sqrt{x + 3} + \sqrt{1 - x}$, $x \in [-3; 1]$. Ta có:

$$t^2 = 4 + 2\sqrt{(x + 3)(1 - x)} \Rightarrow 2\sqrt{-x^2 - 2x + 3} = t^2 - 4.$$

Mà $2\sqrt{(x + 3)(1 - x)} \le (x + 3) + (1 - x) = 4$ nên $2 \le t \le 2\sqrt{2}$.

Với điều kiện $t$ trên, PT (1) trở thành:

$$t^2 - (m - 1)t + m - 3 = 0 \Leftrightarrow m = \frac{t^2 + t - 3}{t - 1}.$$

Xét hàm số $f(t) = \dfrac{t^2 + t - 3}{t - 1}$ trên đoạn $[2; 2\sqrt{2}]$ có $f'(t) = \dfrac{t^2 - 2t + 2}{(t - 1)^2} > 0, \forall t \in [2; 2\sqrt{2}]$ nên hàm số đồng biến trên $[2; 2\sqrt{2}]$.

Vậy PT (1) có nghiệm khi

$$f(2) \le m \le f(2\sqrt{2}) \Leftrightarrow 3 \le m \le \frac{13 + 12\sqrt{2}}{7}.$$

**Thí dụ 2.** *Tìm các giá trị của tham số $m$ để phương trình sau có nghiệm*

$$(8m - 3)\sqrt{x + 3} + 2(3m - 2)\sqrt{1 - x} + 2m - 1 = 0 \tag{2}$$

**Lời giải.** ĐK: $-3 \le x \le 1$.

Với điều kiện trên, PT (2) trở thành:

$$2m(4\sqrt{x + 3} + 3\sqrt{1 - x} + 1) = 3\sqrt{x + 3} + 4\sqrt{1 - x} + 1 \Leftrightarrow \frac{3\sqrt{x + 3} + 4\sqrt{1 - x} + 1}{4\sqrt{x + 3} + 3\sqrt{1 - x} + 1} = 2m \quad (*).$$

Vì $(\sqrt{x + 3})^2 + (\sqrt{1 - x})^2 = 4$ nên có thể đặt

$$\begin{cases} \sqrt{x + 3} = 2 \cdot \dfrac{2t}{1 + t^2} \\[6pt] \sqrt{1 - x} = 2 \cdot \dfrac{1 - t^2}{1 + t^2} \end{cases} \quad \text{với } 0 \le t \le 1.$$

Khi đó PT $(*)$ trở thành $\dfrac{7t^2 - 12t - 9}{5t^2 - 16t - 7} = 2m$.

Xét hàm số $f(t) = \dfrac{7t^2 - 12t - 9}{5t^2 - 16t - 7}$ trên đoạn $[0; 1]$; có

$$f'(t) = -\frac{52t^2 + 8t + 60}{(5t^2 - 16t - 7)^2} < 0, \quad \forall t \in [0; 1]$$

nên hàm số nghịch biến trên $[0; 1]$.

Vậy PT (2) có nghiệm khi $f(1) \le 2m \le f(0) \Leftrightarrow \dfrac{7}{18} \le m \le \dfrac{9}{14}$. $\blacksquare$

*Lưu ý.* Thí dụ 1, 2 đã sử dụng tính chất: Nếu hàm số $y = f(x)$ liên tục trên $D$ và tồn tại $\min\limits_{x \in D} f(x) = m$, $\max\limits_{x \in D} f(x) = M$ thì PT $f(x) = k$ có nghiệm trên $D$ khi và chỉ khi $m \le k \le M$.

**Thí dụ 3 (Khối A – 2008).** *Tìm các giá trị của tham số $m$ để phương trình sau có đúng hai nghiệm thực phân biệt:*

$$\sqrt[4]{2x} + \sqrt{2x} + 2\sqrt[4]{6 - x} + 2\sqrt{6 - x} = m \quad (m \in \mathbb{R}) \tag{3}$$

**Lời giải.** ĐK: $0 \le x \le 6$.

Đặt $f(x) = \sqrt[4]{2x} + \sqrt{2x} + 2\sqrt[4]{6 - x} + 2\sqrt{6 - x}$, $x \in [0; 6]$. Ta có

$$f'(x) = \frac{1}{2\sqrt[4]{(2x)^3}} - \frac{1}{2\sqrt[4]{(6 - x)^3}} + \frac{1}{\sqrt{2x}} - \frac{1}{\sqrt{6 - x}} = \frac{\sqrt[4]{(6 - x)^3} - \sqrt[4]{(2x)^3}}{2\sqrt[4]{(2x)^3(6 - x)^3}} + \frac{\sqrt{6 - x} - \sqrt{2x}}{\sqrt{2x}\sqrt{6 - x}}, \quad \forall x \in (0; 6).$$

Nhận thấy hai số hạng của $f'(x)$ luôn cùng dấu với nhau nên $f'(x) = 0 \Leftrightarrow 6 - x = 2x \Leftrightarrow x = 2$.

Lập bảng biến thiên trên $[0; 6]$:

| $x$ | $0$ | | $2$ | | $6$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $2\sqrt[4]{6} + 2\sqrt{6}$ | $\nearrow$ | $3\sqrt{2} + 6$ | $\searrow$ | $\sqrt[4]{12} + 2\sqrt{3}$ |

Dựa vào bảng biến thiên, ta thấy PT (3) có hai nghiệm phân biệt khi $2\sqrt[4]{6} + 2\sqrt{6} \le m < 3\sqrt{2} + 6$.

*Lưu ý.* Thí dụ 3 là bài toán khó về ứng dụng khảo sát hàm số để biện luận nghiệm của PT. Việc tính đạo hàm và xét dấu của đạo hàm là không đơn giản. Đòi hỏi học sinh phải có kĩ năng tính toán thật tốt mới giải được.

**Thí dụ 4.** *Cho bất phương trình*

$$m(\sqrt{x^2 - 2x + 2} + 1) + x(2 - x) \ge 0 \tag{4}$$

*Tìm $m$ để (4) nghiệm đúng với mọi $x \in [0; 1 + \sqrt{3}]$.*

**Lời giải.** Đặt $t = \sqrt{x^2 - 2x + 2} = \sqrt{(x - 1)^2 + 1}$. Theo giả thiết $x \in [0; 1 + \sqrt{3}]$ nên $t \in [1; 2]$.

Với điều kiện $t$ trên, BPT (4) trở thành

$$m(t + 1) \ge t^2 - 2 \Leftrightarrow m \ge \frac{t^2 - 2}{t + 1} \quad (*).$$

Xét hàm số $f(t) = \dfrac{t^2 - 2}{t + 1}$ trên đoạn $[1; 2]$; có $f'(t) = \dfrac{t^2 + 2t + 2}{(t + 1)^2} > 0, \forall t \in [1; 2]$ nên hàm số đồng biến trên $[1; 2]$.

Yêu cầu bài toán $\Leftrightarrow (*)$ nghiệm đúng với mọi $t \in [1; 2] \Leftrightarrow m \ge \max\limits_{t \in [1; 2]} f(t) = f(2) = \dfrac{2}{3}$.

**Thí dụ 5.** *Cho bất phương trình*

$$4^x - 2014m \cdot 2^{x - 1} + 3 - 1007m \le 0 \tag{5}$$

*Tìm $m$ để (5) có nghiệm.*

**Lời giải.** Đặt $t = 2^x$, $t > 0$. Với điều kiện $t$ trên, BPT (5) trở thành

$$t^2 + 3 \le 1007m(t + 1) \Leftrightarrow \frac{t^2 + 3}{t + 1} \le 1007m \quad (*).$$

Xét hàm số $f(t) = \dfrac{t^2 + 3}{t + 1}$ trên $(0; +\infty)$; có $f'(t) = \dfrac{t^2 + 2t - 3}{(t + 1)^2}$, $f'(t) = 0 \Leftrightarrow t = 1$ (do $t > 0$).

Lập bảng biến thiên trên $(0; +\infty)$:

| $t$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(t)$ | | $-$ | $0$ | $+$ | |
| $f(t)$ | $3$ | $\searrow$ | $2$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên, ta thấy: BPT (5) có nghiệm $\Leftrightarrow (*)$ có nghiệm $t > 0 \Leftrightarrow 1007m \ge \min\limits_{t \in (0; +\infty)} f(t) = f(1) = 2 \Leftrightarrow m \ge \dfrac{2}{1007}$.

**Thí dụ 6.** *Cho bất phương trình*

$$9^{2x^2 - x} + 2(1 - 2014m) \cdot 6^{2x^2 - x} + (2014m + 1) \cdot 4^{2x^2 - x} \ge 0 \tag{6}$$

*Tìm $m$ để (6) nghiệm đúng với mọi $|x| \ge \dfrac{1}{2}$.*

**Lời giải.** Chia hai vế BPT (6) cho $4^{2x^2 - x}$ và đặt $t = \left(\dfrac{3}{2}\right)^{2x^2 - x}$, ta được:

$$t^2 + 2(1 - 2014m)t + 2014m + 1 \ge 0 \quad (*)$$

Với $|x| \ge \dfrac{1}{2}$ thì $2x^2 - x \ge 0 \Rightarrow t \ge 1$.

Với điều kiện $t$ trên, BPT $(*)$ trở thành

$$\frac{t^2 + 2t + 1}{2t - 1} \ge 2014m \quad (**).$$

Xét hàm số $f(t) = \dfrac{t^2 + 2t + 1}{2t - 1}$ trên $[1; +\infty)$; có $f'(t) = \dfrac{2t^2 - 2t - 4}{(2t - 1)^2}$, $f'(t) = 0 \Leftrightarrow t = 2$ (do $t > 0$).

Lập bảng biến thiên trên $[1; +\infty)$:

| $t$ | $1$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(t)$ | | $-$ | $0$ | $+$ | |
| $f(t)$ | $4$ | $\searrow$ | $3$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên, ta thấy: Yêu cầu bài toán $\Leftrightarrow (**)$ nghiệm đúng với mọi $t \ge 1 \Leftrightarrow 2014m \le \min\limits_{t \in [1; +\infty)} f(t) = f(2) = 3 \Leftrightarrow m \le \dfrac{3}{2014}$.

*Lưu ý.* Các thí dụ 4, 5 và 6 đã sử dụng một trong những tính chất: Nếu hàm số $y = f(x)$ liên tục trên $D$ và tồn tại $\min\limits_{x \in D} f(x) = m$, $\max\limits_{x \in D} f(x) = M$ thì:

- BPT $f(x) \ge k(m)$ có nghiệm $\forall x \in D$ khi và chỉ khi $k(m) \le \min\limits_{x \in D} f(x)$.
- BPT $f(x) \ge k(m)$ có nghiệm trên $D$ khi và chỉ khi $k(m) \le \max\limits_{x \in D} f(x)$.
- BPT $f(x) \le k(m)$ có nghiệm $\forall x \in D$ khi và chỉ khi $\max\limits_{x \in D} f(x) \le k(m)$.
- BPT $f(x) \le k(m)$ có nghiệm trên $D$ khi và chỉ khi $\min\limits_{x \in D} f(x) \le k(m)$.

**Thí dụ 7.** *Tìm $m$ để hệ sau có nghiệm:*

$$\begin{cases} \log_5(4^x + 144) - 4\log_5 2 \le 1 + \log_5(2^{x - 2} + 1) & (7.1) \\ 3x^2 - mx\sqrt{x} + 16 = 0 & (7.2) \end{cases}$$

**Lời giải.** Ta có

$$(7.1) \Leftrightarrow \log_5\left(\frac{4^x + 144}{16}\right) \le \log_5\left(5(2^{x - 2} + 1)\right) \Leftrightarrow \frac{4^x + 144}{16} \le 5(2^{x - 2} + 1) \quad (*)$$

Đặt $u = 2^x > 0$, khi đó $(*)$ có dạng: $u^2 - 20u + 64 \le 0 \Leftrightarrow 4 \le u \le 16$.

Suy ra $4 \le 2^x \le 16 \Leftrightarrow 2 \le x \le 4$.

Với điều kiện trên, $(7.2) \Leftrightarrow \dfrac{3x^2 + 16}{x\sqrt{x}} = m$.

Xét hàm số $f(x) = \dfrac{3x^2 + 16}{x\sqrt{x}}$ trên đoạn $[2; 4]$; có

$$f'(x) = \frac{6x^2\sqrt{x} - \dfrac{3}{2}\sqrt{x}(3x^2 + 16)}{x^3} = \frac{3\sqrt{x}(x^2 - 16)}{2x^3} \le 0, \quad \forall x \in [2; 4]$$

nên hàm số nghịch biến trên $[2; 4]$. Vậy HPT đã cho có nghiệm khi $f(4) \le m \le f(2) \Leftrightarrow 8 \le m \le 7\sqrt{2}$.

**Thí dụ 8.** *Tìm $m$ để hệ sau có nghiệm:*

$$\begin{cases} x - y + 2014m = 0 & (8.1) \\ y + \sqrt{xy} = 2 & (8.2) \end{cases}$$

**Lời giải.** Ta có

$$\text{PT } (8.2) \Leftrightarrow \sqrt{xy} = 2 - y \Leftrightarrow \begin{cases} y \le 2 \\ x = \dfrac{y^2 - 4y + 4}{y}. \end{cases}$$

Thay vào $(8.1)$ ta được $\dfrac{y^2 - 4y + 4}{y} - y + 2014m = 0 \Leftrightarrow \dfrac{4y - 4}{y} = 2014m \quad (*)$.

HPT đã cho có nghiệm $\Leftrightarrow (*)$ có nghiệm $y \le 2$.

Xét hàm số $f(y) = \dfrac{4y - 4}{y}$ trên nửa khoảng $(-\infty; 2]$; có $f'(y) = \dfrac{4}{y^2} > 0, \forall y \in (-\infty; 2] \setminus \{0\}$ nên hàm số đồng biến trên mỗi khoảng $(-\infty; 0)$ và $(0; 2]$.

Lập bảng biến thiên:

| $y$ | $-\infty$ | | $0$ | | $2$ |
|---|---|---|---|---|---|
| $f'(y)$ | | $+$ | $\parallel$ | $+$ | |
| $f(y)$ | $4$ | $\nearrow$ | $+\infty \parallel -\infty$ | $\nearrow$ | $2$ |

Dựa vào bảng biến thiên, ta thấy: HPT đã cho có nghiệm $\Leftrightarrow 2014m \in (-\infty; 2] \cup (4; +\infty) \Leftrightarrow m \in \left(-\infty; \dfrac{1}{1007}\right] \cup \left(\dfrac{2}{1007}; +\infty\right)$. $\blacksquare$

**Thí dụ 9.** *Tìm $m$ để hệ sau có nghiệm:*

$$\begin{cases} 5x + \sqrt{6x^2 + x^3 - x^4}\,\log_2 x > (x^2 - x)\log_2 x + 5\sqrt{6 + x - x^2} + 5 & (9.1) \\ |5 - 2x| + x^3 - 50x + 53 - 2m \le 0 & (9.2) \end{cases}$$

**Lời giải.** Giải BPT $(9.1)$. Điều kiện để BPT $(9.1)$ có nghĩa là:

$$\begin{cases} 6 + x - x^2 \ge 0 \\ x > 0 \end{cases} \Leftrightarrow 0 < x \le 3 \quad \text{(a)}.$$

Biến đổi bằng cách nhóm và đặt thừa số chung, ta có:

$$(x\log_2 x - 5)\left(\sqrt{6 + x - x^2} + 1 - x\right) > 0 \quad \text{(b)}$$

Do điều kiện (a) nên ta có: $x\log_2 x - 5 \le 3\log_2 3 - 5 < 0$.

Vì thế (b) $\Leftrightarrow \sqrt{6 + x - x^2} + 1 - x < 0 \Leftrightarrow \sqrt{6 + x - x^2} < x - 1 \Leftrightarrow \dfrac{5}{2} < x \le 3$.

Đối chiếu với điều kiện (a) ta được nghiệm của BPT $(9.1)$ là $\dfrac{5}{2} < x \le 3$.

Khi đó: $(9.2) \Leftrightarrow 2x - 5 + x^3 - 50x + 53 - 2m \le 0 \Leftrightarrow x^3 - 48x + 48 \le 2m \quad (*)$.

Xét hàm số $f(x) = x^3 - 48x + 48$ trên nửa khoảng $\left(\dfrac{5}{2}; 3\right]$; có $f'(x) = 3x^2 - 48 < 0, \forall x \in \left(\dfrac{5}{2}; 3\right]$ nên hàm số nghịch biến trên nửa khoảng $\left(\dfrac{5}{2}; 3\right]$.

Từ đó HPT đã cho có nghiệm $\Leftrightarrow (*)$ có nghiệm $x \in \left(\dfrac{5}{2}; 3\right] \Leftrightarrow 2m \ge \min\limits_{x \in \left(\frac{5}{2}; 3\right]} f(x) = f(3) = -69 \Leftrightarrow m \ge -\dfrac{69}{2}$. $\blacksquare$

*Lưu ý.* Các thí dụ 7, 8, 9 có phương pháp như sau: Khi gặp HPT mà trong đó có một PT (hoặc BPT) không chứa tham số thì ta sẽ giải quyết PT (hoặc BPT) này trước. Từ PT (hoặc BPT) này ta sẽ tìm được tập nghiệm $x \in D$ (đối với HPT một ẩn) hoặc sẽ rút được ẩn này qua ẩn kia. Khi đó nghiệm của HPT phụ thuộc vào nghiệm của PT (hoặc BPT) thứ hai với phương pháp được trình bày ở các thí dụ trước.

## Bài tập

1. Cho phương trình $4\sqrt{x - 1} + 3m\sqrt{x + 1} = \sqrt[4]{x^2 - 1}$. Tìm $m$ để phương trình có nghiệm.
2. Cho phương trình $4\sqrt{6 + x - x^2} - 3x = m(\sqrt{x + 2} + 2\sqrt{3 - x})$. Tìm $m$ để phương trình có nghiệm.
3. Cho phương trình $9^{1 + \sqrt{1 - x^2}} - 2(1 + a) \cdot 3^{1 + \sqrt{1 - x^2}} + 4a + 1 = 0$. Tìm $a$ để phương trình có nghiệm.
4. Cho phương trình $\log_5^2 x + \sqrt{\log_5^2 x + 1} + 2014m - 1 = 0$. Tìm $m$ để phương trình có ít nhất một nghiệm thuộc đoạn $\left[1; 5^{\sqrt{3}}\right]$.
5. Cho bất phương trình $\sqrt{(5 + x)(7 - x)} \le x^2 - 2x + m$. Tìm $m$ để bất phương trình nghiệm đúng mọi $x \in [-5; 7]$.
6. Cho bất phương trình $\sqrt{(m + 2)x + m} \ge |x - 1|$. Tìm $m$ để bất phương trình có nghiệm trên đoạn $[0; 2]$.
7. Cho bất phương trình $a \cdot 2^{2x + 1} + (2a - 1) \cdot 2^{x + 2} + 2a - 1 > 0$. Tìm $a$ để bất phương trình sau nghiệm đúng với mọi $x \in \mathbb{R}$.
8. Cho hệ phương trình
   $$\begin{cases} 14^{2x + \sqrt{x + 1}} - 14^{2 + \sqrt{x + 1}} + 2014x \le 2014 \\ x^2 - 2(m + 1)x + 4m + 3 = 0. \end{cases}$$
   Tìm $m$ để hệ phương trình có nghiệm.
9. Cho hệ phương trình
   $$\begin{cases} \sqrt{x + 1} + 2\sqrt{x - 2} \le \sqrt{5x + 1} \\ |x - 3| + x^3 - 29x + 27 - m \ge 0. \end{cases}$$
   Tìm $m$ để hệ phương trình có nghiệm.
