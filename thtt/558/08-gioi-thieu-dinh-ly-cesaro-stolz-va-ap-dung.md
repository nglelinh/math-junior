---
layout: thtt_article
title: "Giới thiệu định lý Cesaro-Stolz và áp dụng"
slug: "08-gioi-thieu-dinh-ly-cesaro-stolz-va-ap-dung"
section: "Phương pháp giải toán"
author: "Huỳnh Thanh Luân (GV THPT chuyên Hùng Vương, Gia Lai) & Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai)"
issue: 558
month: 12
year: 2023
magazine_pages: "35–41"
lang: vi
permalink: /thtt/558/08-gioi-thieu-dinh-ly-cesaro-stolz-va-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong những kỳ thi TST Việt Nam, Olympic sinh viên toàn quốc hay kỳ thi Học sinh giỏi cấp tỉnh từ năm 1993 đến nay, chúng ta luôn thấy có sự xuất hiện của các bài toán tìm giới hạn của dãy số. Chẳng hạn, với dãy số $(u_n)$, hãy tìm giới hạn $\lim\limits_{n\to\infty} \dfrac{u_n}{n^\alpha}$, $\lim\limits_{n\to\infty} n^\alpha(u_n - a)$, với $\alpha$ là một số thực nào đó và trong các trường hợp $\lim\limits_{n\to\infty} u_n = \pm\infty$; $\lim\limits_{n\to\infty} u_n = a$.

Với khuôn khổ bài viết ngắn, bài báo này sẽ xâu chuỗi lại một số mạch kiến thức về định lý nổi tiếng Cesaro-Stolz và hệ quả của nó. Qua đó giúp cho học sinh và sinh viên có cách nhìn tổng quát hơn về bài toán tìm giới hạn của dãy số, giúp các em ôn tập tốt trong các kỳ thi Học sinh giỏi các cấp.

### 1. Định lý Cesaro-Stolz

Xét hai dãy các số thực là $(u_n)_n$ và $(v_n)_n$, sao cho:
a) $v_n$ tăng thực sự và không bị chặn;
b) $\lim\limits_{n\to\infty} \dfrac{u_{n+1} - u_n}{v_{n+1} - v_n} = a$ hữu hạn.

Khi đó dãy số $\left(\dfrac{u_n}{v_n}\right)$ hội tụ về $a$.

**Hệ quả 1.1.** *Cho dãy số $(a_n)$, nếu $\lim\limits_{n\to\infty}(a_{n+1} - a_n) = a$ thì $\lim\limits_{n\to\infty} \dfrac{a_n}{n} = a$, với $a$ hữu hạn.*

**Hệ quả 1.2.** *Cho dãy số $(a_n)$, nếu $\lim\limits_{n\to\infty} a_n = a$ thì*
$$\lim_{n\to\infty} \frac{1}{n} \sum_{k=1}^{n} a_k = a, \quad \text{với } a \text{ hữu hạn.}$$

### 2. Một số kết quả và áp dụng

Nếu đơn thuần tìm giới hạn của $\dfrac{u_n}{n}$ hay $n u_n$ thì ta dễ dàng dùng ngay định lý Cesaro-Stolz, hệ quả 1.1 hay hệ quả 1.2. Nhưng nếu tìm giới hạn của các dãy số có dạng $(2.2)$ hay $(2.3)$ bên dưới thì việc giải quyết bài toán trở nên phức tạp hơn. Trước khi đưa ra một số kết quả chính chúng ta nhắc lại mệnh đề sau, mệnh đề này được suy ra trực tiếp từ định nghĩa đạo hàm tại một điểm và sẽ được sử dụng xuyên suốt cho bài viết này.

**Mệnh đề 2.1.** *Nếu hàm số $f(x)$ có đạo hàm tại $0$ thì khi đó với mọi dãy số $(x_n)$ hội tụ về $0$, ta có*
$$\lim_{n\to\infty} \frac{f(x_n) - f(0)}{x_n} = f'(0) \quad (2.1).$$

**Định lý 2.1.** *Cho $a, b, \alpha$ là các số thực dương và dãy số $(u_n)$ được xác định bởi công thức truy hồi*
$$\begin{cases} u_1 = a \\ u_{n+1} = u_n + \dfrac{b}{u_n^\alpha}, \quad n \ge 1 \end{cases} \quad (2.2).$$
*Khi đó $\lim\limits_{n\to\infty} \dfrac{u_n^{1+\alpha}}{n} = b(1 + \alpha)$.*

**Chứng minh.** Ta có $u_{n+1} - u_n = \dfrac{b}{u_n^\alpha} > 0$. Như vậy dãy số đã cho tăng.

Giả sử dãy số bị chặn trên, khi đó tồn tại $l = \lim\limits_{n\to\infty} u_n$, ta được phương trình:
$$l = l + \frac{b}{l^\alpha} \Leftrightarrow \frac{b}{l^\alpha} = 0 \quad (\text{mâu thuẫn}).$$

Vậy ta có $\lim\limits_{n\to\infty} u_n = +\infty$. Ta biến đổi:
$$u_{n+1}^{1+\alpha} - u_n^{1+\alpha} = \left(u_n + \frac{b}{u_n^\alpha}\right)^{1+\alpha} - u_n^{1+\alpha} = \frac{\dfrac{\left(u_n + \dfrac{b}{u_n^\alpha}\right)^{1+\alpha} - u_n^{1+\alpha}}{u_n^{1+\alpha}}}{\dfrac{1}{u_n^{1+\alpha}}} = \frac{\left(1 + \dfrac{b}{u_n^{1+\alpha}}\right)^{1+\alpha} - 1}{\dfrac{1}{u_n^{1+\alpha}}}.$$

Đặt $f(x) = (1 + bx)^{1+\alpha}$ với $x_n = \dfrac{1}{u_n^{1+\alpha}}$, áp dụng mệnh đề 2.1 ta được:
$$\lim_{n\to\infty} \frac{f(x_n) - f(0)}{x_n} = f'(0) = b(1 + \alpha).$$

Điều đó có nghĩa là $\lim\limits_{n\to\infty} \left(u_{n+1}^{1+\alpha} - u_n^{1+\alpha}\right) = b(1 + \alpha)$, theo hệ quả 1.1 suy ra:
$$\lim_{n\to\infty} \frac{u_n^{1+\alpha}}{n} = b(1 + \alpha).$$

**Định lý 2.2.** *Cho $(b_i)_{i=1}^m, (\alpha_i)_{i=1}^m$ là hai bộ $m$ số dương cho trước. Xét dãy số $(u_n)$ xác định bởi công thức*
$$\begin{cases} u_1 = a > 0 \\ u_{n+1} = u_n + \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{\alpha_i}}, \quad n \ge 1 \end{cases} \quad (2.3).$$
*Giả sử $\alpha_l = \min\{\alpha_i\}, l \in \{1, 2, \dots, m\}$ (và $\alpha_l$ đạt duy nhất tại $l$). Khi đó*
$$\lim_{n\to\infty} \frac{u_n^{1+\alpha_l}}{n} = b_l(1 + \alpha_l).$$

**Chứng minh.** Dễ dàng chứng minh được dãy số trên tăng và không bị chặn trên, nghĩa là $\lim\limits_{n\to\infty} u_n = +\infty$. Ta biến đổi:
$$\begin{aligned}
u_{n+1}^{1+\alpha_l} - u_n^{1+\alpha_l} &= \left(u_n + \sum_{i=1}^{m} \frac{b_i}{u_n^{\alpha_i}}\right)^{1+\alpha_l} - u_n^{1+\alpha_l} = \frac{\left(1 + \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}\right)^{1+\alpha_l} - 1}{\dfrac{1}{u_n^{1+\alpha_l}}} \\
&= \frac{\left(1 + \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}\right)^{1+\alpha_l} - 1}{\displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}} \cdot \frac{\displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}}{\dfrac{1}{u_n^{1+\alpha_l}}} \\
&= \frac{\left(1 + \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}\right)^{1+\alpha_l} - 1}{\displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}} \cdot \sum_{i=1}^{m} \frac{b_i}{u_n^{\alpha_i - \alpha_l}}.
\end{aligned}$$

Đặt $x_n = \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}$ thì $\lim\limits_{n\to\infty} x_n = 0$, $f(x) = (1 + x)^{1+\alpha_l}$ thì như chứng minh trên ta có:
$$\lim_{n\to\infty} \frac{\left(1 + \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}\right)^{1+\alpha_l} - 1}{\displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{1+\alpha_i}}} = \lim_{n\to\infty} \frac{f(x_n) - f(0)}{x_n} = f'(0) = 1 + \alpha_l.$$

Ta lại có $\lim\limits_{n\to\infty} \displaystyle\sum_{i=1}^{m} \dfrac{b_i}{u_n^{\alpha_i - \alpha_l}} = b_l$. Do đó:
$$\lim_{n\to\infty} \left(u_{n+1}^{1+\alpha_l} - u_n^{1+\alpha_l}\right) = b_l(1 + \alpha_l).$$
Áp dụng hệ quả 1.1 ta có điều phải chứng minh.

**Thí dụ 1 (Chọn Đội tuyển HSG Trường THPT chuyên, ĐHSP Hà Nội, 2020).** *Cho dãy số $(u_n)$ được xác định bởi công thức truy hồi:*
$$\begin{cases} u_1 = 1 \\ u_{n+1} = \dfrac{u_n}{\sqrt{u_n} + 1}, \quad n \ge 1. \end{cases}$$
*Chứng minh rằng $\lim\limits_{n\to\infty} (n u_n) = 0$.*

**Lời giải.** Dễ thấy $u_n > 0, \forall n \ge 1$ và dãy $(u_n)$ giảm thực sự. Ta chứng minh bằng quy nạp rằng với mọi $n \ge 1$ thì $u_n \le \dfrac{1}{n}$ $(*)$.

Thật vậy, với $n = 1$ thì $(*)$ đúng. Giả sử $(*)$ đúng với $n$, ta có:
$$u_{n+1} = \frac{u_n}{\sqrt{u_n} + 1} = \frac{1}{\dfrac{1}{u_n} + \dfrac{1}{\sqrt{u_n}}} < \frac{1}{n + \sqrt{n}} \le \frac{1}{n + 1} \quad (\text{do } n \ge 1).$$
Vì vậy $(*)$ đúng với $n + 1$ nên $(*)$ đúng với mọi $n \in \mathbb{N}^*$. Do đó cho $n \to +\infty$ thì $\lim u_n = 0$.

Đặt $y_n = \dfrac{1}{u_n}, \forall n \ge 1$. Khi đó dãy $(y_n)$ là dãy tăng thực sự (do $(u_n)$ là dãy giảm thực sự) và $\lim y_n = +\infty$. Đặt $x_n = n, \forall n \ge 1$. Theo định lý Cesaro-Stolz ta có:
$$\lim_{n\to\infty} (n u_n) = \lim_{n\to\infty} \frac{x_n}{y_n} = \lim_{n\to\infty} \frac{x_{n+1} - x_n}{y_{n+1} - y_n} = \lim_{n\to\infty} \frac{1}{\dfrac{1}{u_{n+1}} - \dfrac{1}{u_n}} = \lim_{n\to\infty} \sqrt{u_n} = 0.$$

**Thí dụ 2 (Romania 2007).** *Cho dãy số $(a_n)$ được xác định bởi công thức truy hồi:*
$$a_1 \in (0; 1); \quad a_{n+1} = a_n(1 - a_n^2), \quad n \ge 1.$$
*Hãy tìm giới hạn của dãy số $(\sqrt{n}\, a_n)$.*

**Lời giải.** Trước hết bằng quy nạp ta chứng minh rằng $a_n \in (0; 1), \forall n \ge 1$. Thật vậy, với $n = 1$ thì khẳng định trên đúng. Giả sử rằng $a_n \in (0; 1), \forall n \le k$ với $k \ge 1$ nào đó. Khi đó ta sẽ chứng minh $a_{k+1} \in (0; 1)$ để hoàn tất chứng minh.

Ta có $a_{k+1} = a_k(1 - a_k^2) > 0$ và áp dụng bất đẳng thức Cauchy thì:
$$a_{k+1} = a_k(1 - a_k^2) = \frac{1}{2} a_k(2 - 2a_k)(1 + a_k) \le \frac{1}{2}\left(\frac{a_k + 2 - 2a_k + 1 + a_k}{3}\right)^3 = \frac{1}{2} \in (0; 1).$$
Từ đó ta khẳng định $a_n \in (0; 1), \forall n \ge 1$.

Từ công thức truy hồi ta có $a_{n+1} - a_n = -a_n^3 < 0$, do đó dãy số giảm và vì vậy nó hội tụ (tính bị chặn đã có ở trên). Gọi $l = \lim\limits_{n\to+\infty} a_n$ thì $l = l(1 - l^2) \Leftrightarrow l = 0$.

Bây giờ ta đi vào tìm giới hạn của đề bài. Ta có:
$$\lim_{n\to+\infty} \left(\frac{1}{a_{n+1}^2} - \frac{1}{a_n^2}\right) = \lim_{n\to+\infty} \left(\frac{1}{a_n^2(1 - a_n^2)^2} - \frac{1}{a_n^2}\right) = \lim_{n\to+\infty} \frac{1}{a_n^2}\left(\frac{1}{(1 - a_n^2)^2} - 1\right) = \lim_{n\to+\infty} \frac{2 - a_n^2}{(1 - a_n^2)^2} = 2.$$

Do đó áp dụng hệ quả 1.1 ta có:
$$\lim_{n\to+\infty} \frac{\dfrac{1}{a_n^2}}{n} = 2 \Rightarrow \lim_{n\to+\infty} \frac{1}{n a_n^2} = 2 \Rightarrow \lim_{n\to+\infty} n a_n^2 = \frac{1}{2} \Rightarrow \lim_{n\to+\infty} \sqrt{n}\, a_n = \frac{\sqrt{2}}{2}.$$

**Thí dụ 3.** *Cho dãy số $(x_n)$ được xác định bởi công thức truy hồi:*
$$\begin{cases} x_1 = a < 0 \\ x_{n+1} = 3 - \sqrt{9 - 6x_n}, \quad n \ge 1. \end{cases}$$
*Chứng minh rằng $\lim\limits_{n\to+\infty} n x_n = -6$.*

**Lời giải.** Dễ dàng chứng minh bằng quy nạp rằng với mọi $n$ ta có $x_n < 0$. Thật vậy, rõ ràng là $x_1 = a < 0$. Khi đó giả sử rằng với mọi $n \le k$, $k \ge 1$ nào đó ta có $x_n < 0$, lúc này vì $\sqrt{9 - 6x_k} > \sqrt{9 - 6 \cdot 0} = 3$ nên $x_{k+1} = 3 - \sqrt{9 - 6x_k} < 3 - 3 = 0$ hay $x_{k+1} < 0$. Vì vậy theo nguyên lý quy nạp giúp ta khẳng định $x_n < 0$ với mọi $n \ge 1$.

Từ công thức truy hồi ta có:
$$x_{n+1} - x_n = \frac{6x_n}{3 + \sqrt{9 - 6x_n}} - x_n = x_n\left(\frac{6}{3 + \sqrt{9 - 6x_n}} - 1\right) = x_n \cdot \frac{3 - \sqrt{9 - 6x_n}}{3 + \sqrt{9 - 6x_n}} = \frac{x_n x_{n+1}}{3 + \sqrt{9 - 6x_n}} > 0, \quad \forall n \ge 1.$$

Vì vậy ta có $x_{n+1} - x_n > 0$ hay $(x_n)$ là dãy số tăng. Từ dãy số tăng và bị chặn trên bởi $0$ nên dãy số đã cho hội tụ về $l \le 0$. Ta được phương trình:
$$l = 3 - \sqrt{9 - 6l} \Leftrightarrow 3 - l = \sqrt{9 - 6l} \Leftrightarrow \begin{cases} 3 - l \ge 0 \\ 9 - 6l + l^2 = 9 - 6l \end{cases} \Leftrightarrow l = 0.$$

Ta được $\lim\limits_{n\to\infty} x_n = 0$. Xét giới hạn:
$$\lim_{n\to+\infty} \left(\frac{1}{x_{n+1}} - \frac{1}{x_n}\right) = \lim_{n\to+\infty} \left(\frac{3 + \sqrt{9 - 6x_n}}{6x_n} - \frac{1}{x_n}\right) = \lim_{n\to+\infty} \frac{\sqrt{9 - 6x_n} - 3}{6x_n} = \lim_{n\to+\infty} \frac{-6x_n}{6x_n(\sqrt{9 - 6x_n} + 3)} = \lim_{n\to+\infty} \frac{-1}{\sqrt{9 - 6x_n} + 3} = \frac{-1}{6}.$$

Từ đó áp dụng hệ quả 1.1 ta có $\lim\limits_{n\to+\infty} \dfrac{\dfrac{1}{x_n}}{n} = \dfrac{-1}{6}$ hay $\lim\limits_{n\to+\infty} n x_n = -6$.

**Thí dụ 4 (Olympic 30/4, 2000).** *Cho dãy số $(u_n)$ được xác định bởi công thức truy hồi:*
$$\begin{cases} u_1 = 2000 \\ u_{n+1} = u_n + \dfrac{1}{u_n^2}, \quad n \ge 1. \end{cases}$$
*Tìm $\lim\limits_{n\to\infty} \dfrac{u_n^3}{n}$.*

**Lời giải.** Áp dụng định lý 2.1 với $b = 1; \alpha = 2$ ta được $\lim\limits_{n\to\infty} \dfrac{u_n^3}{n} = 3$.

**Thí dụ 5 (TST Việt Nam, 1993).** *Cho dãy số $(u_n)$ được xác định bởi công thức truy hồi:*
$$\begin{cases} u_1 = 1 \\ u_{n+1} = u_n + \dfrac{1}{\sqrt{u_n}}, \quad n \ge 1. \end{cases}$$
*Tìm tất cả các số thực $\beta$ để cho dãy số $\left(\dfrac{u_n^\beta}{n}\right)$ có giới hạn hữu hạn khác $0$.*

**Lời giải.** Áp dụng định lý 2.1 ta được $\beta = 1 + \dfrac{1}{2} = \dfrac{3}{2}$. Khi đó $\lim\limits_{n\to\infty} \dfrac{u_n^{3/2}}{n} = \dfrac{3}{2}$. Điều đó có nghĩa là nếu $\beta < \dfrac{3}{2}$ thì dãy số $\left(\dfrac{u_n^\beta}{n}\right)_n$ hội tụ về $0$ và $\beta > \dfrac{3}{2}$ thì dãy số $\left(\dfrac{u_n^\beta}{n}\right)$ không có giới hạn hữu hạn. Vậy $\beta = \dfrac{3}{2}$ là giá trị cần tìm.

**Thí dụ 6.** *Xét dãy số $(u_n)$ xác định bởi công thức:*
$$\begin{cases} u_1 = 2020 \\ u_{n+1} = u_n + \dfrac{2}{u_n} + \dfrac{3}{u_n^2}, \quad n \ge 1. \end{cases}$$
*Chứng tỏ rằng $\lim\limits_{n\to\infty} \dfrac{u_n^2}{n} = 4$.*

**Lời giải.** Áp dụng định lý 2.2 với $\alpha_1 = 1; b_1 = 2$ ta được điều phải chứng minh.

**Thí dụ 7.** *Cho $a$ là số thực dương bất kỳ và dãy số $(u_n)$ xác định bởi công thức:*
$$\begin{cases} u_1 = a \\ u_{n+1} = u_n + \dfrac{2}{\sqrt{u_n}} + \dfrac{5}{\sqrt[5]{u_n}}, \quad n \ge 1. \end{cases}$$
*Chứng minh rằng dãy số $(v_n)$ với $v_n = \dfrac{u_n}{\sqrt[6]{n^5}}$ có giới hạn hữu hạn và tính giới hạn đó.*

**Lời giải.** Áp dụng định lý 2.2 cho $b_1 = 2; b_2 = 5$ và $\alpha_1 = \dfrac{1}{2}; \alpha_2 = \dfrac{1}{5}$. Ta có $\lim\limits_{n\to\infty} \dfrac{u_n^{6/5}}{n} = 5 \cdot \dfrac{6}{5} = 6$.

Suy ra $\lim\limits_{n\to+\infty} v_n = \lim\limits_{n\to+\infty} \dfrac{u_n}{n^{5/6}} = \sqrt[6]{6^5}$.

Định lý sau là một dạng khác, tuy nhiên kỹ thuật tính toán là tương tự.

**Định lý 2.3.** *Cho $\alpha, \beta$ là các số nguyên dương và dãy số $(u_n)$ được xác định bởi công thức truy hồi:*
$$\begin{cases} u_1 = 1 \\ u_{n+1} = u_n + \dfrac{n^\alpha}{u_n^\beta}, \quad n \ge 1 \end{cases} \quad (2.4).$$
*Khi đó $\lim\limits_{n\to+\infty} \dfrac{u_n^{\beta+1}}{n^{\alpha+1}} = \dfrac{\beta + 1}{\alpha + 1}$.*

Để chứng minh kết quả trên, chúng tôi có bổ đề sau.

**Bổ đề.** *Với mọi $\alpha > 0$, ta có:*
$$\lim_{n\to+\infty} \frac{1}{n^{\alpha+1}} \sum_{k=1}^{n} k^\alpha = \frac{1}{\alpha + 1}.$$

*Chứng minh bổ đề.* Xét hàm số $f(x) = x^\alpha$ khả tích trên $[0; 1]$. Ta có:
$$\lim_{n\to+\infty} \frac{1}{n^{\alpha+1}} \sum_{k=1}^{n} k^\alpha = \lim_{n\to+\infty} \frac{1}{n} \sum_{k=1}^{n} \left(\frac{k}{n}\right)^\alpha = \lim_{n\to+\infty} \frac{1}{n} \sum_{k=1}^{n} f\!\left(\frac{k}{n}\right) = \int_0^1 f(x)\,dx = \frac{1}{\alpha + 1}.$$
Vì vậy bổ đề được chứng minh.

**Chứng minh định lý 2.3.** Với mọi số nguyên dương $n$, ta có:
$$u_{n+1}^{\beta+1} = \left(u_n + \frac{n^\alpha}{u_n^\beta}\right)^{\beta+1} = u_n^{\beta+1} + (\beta + 1)n^\alpha + \sum_{l=2}^{\beta+1} C_{\beta+1}^l u_n^{\beta+1-l} \frac{n^{\alpha l}}{u_n^{\beta l}} \quad (2.5),$$
vì vậy ta viết lại:
$$u_{n+1}^{\beta+1} = u_n^{\beta+1} + (\beta + 1)n^\alpha + \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{n^{\alpha l}}{u_n^{(\beta+1)(l-1)}} \quad (2.6).$$

Ta suy ra $u_{n+1}^{\beta+1} \ge u_n^{\beta+1} + (\beta + 1)n^\alpha$ $(2.7)$. Từ $(2.7)$ ta suy ra:
$$u_{n+1}^{\beta+1} \ge u_1^{\beta+1} + (\beta + 1) \sum_{k=1}^{n} k^\alpha = 1 + (\beta + 1) \sum_{k=1}^{n} k^\alpha \quad (2.8).$$

Ta có đánh giá $u_{n+1}^{\beta+1} \ge \displaystyle\sum_{k=1}^{n} k^\alpha, \forall n \in \mathbb{Z}^+$. Và bằng quy nạp ta có thể chứng minh được:
$$\sum_{k=1}^{n} k^\alpha \ge \frac{n^{\alpha+1}}{\alpha + 1}, \quad \forall n \in \mathbb{Z}^+.$$

Thật vậy, với $n = 1$ thì mệnh đề cần chứng minh đúng. Ta giả sử rằng $\displaystyle\sum_{k=1}^{n} k^\alpha \ge \dfrac{n^{\alpha+1}}{\alpha + 1}, n \in \mathbb{Z}^+$. Khi đó ta có:
$$\sum_{k=1}^{n+1} k^\alpha = \sum_{k=1}^{n} k^\alpha + (n + 1)^\alpha \ge \frac{n^{\alpha+1}}{\alpha + 1} + (n + 1)^\alpha.$$
Do vậy mệnh đề cần chứng minh đúng nếu ta kiểm tra được:
$$\frac{n^{\alpha+1}}{\alpha + 1} + (n + 1)^\alpha \ge \frac{(n + 1)^{\alpha+1}}{\alpha + 1} \Leftrightarrow \frac{n^{\alpha+1}}{\alpha + 1} + (n + 1)^\alpha - \frac{(n + 1)^{\alpha+1}}{\alpha + 1} \ge 0 \quad (*).$$

Xét hàm số $g(x) = \dfrac{x^{\alpha+1}}{\alpha + 1} + (x + 1)^\alpha - \dfrac{(x + 1)^{\alpha+1}}{\alpha + 1}$ với $x \ge 1$. Ta có:
$$g'(x) = x^\alpha + \alpha(x + 1)^{\alpha-1} - (x + 1)^\alpha.$$
Xét hàm số $h(t) = (1 - t)^\alpha + \alpha t$ với $t \in [0; 1]$. Ta có $h'(t) = \alpha\left[1 - (1 - t)^{\alpha-1}\right] \ge 0, \forall t \in [0; 1]$ nên hàm số $h(t)$ đồng biến trên $[0; 1]$. Vậy $h(t) \ge h(0) = 1$. Áp dụng điều này với $t = \dfrac{1}{x + 1}$, ta được:
$$\left(1 - \frac{1}{x + 1}\right)^\alpha + \alpha \frac{1}{x + 1} \ge 1 \Leftrightarrow \left(\frac{x}{x + 1}\right)^\alpha + \alpha \frac{1}{x + 1} \ge 1 \Leftrightarrow x^\alpha + \alpha(x + 1)^{\alpha-1} \ge (x + 1)^\alpha.$$

Từ đây suy ra $g'(x) \ge 0$ hay ta được $g(x) \ge g(1) = \dfrac{1}{\alpha + 1} + 2^\alpha - \dfrac{2^{\alpha+1}}{\alpha + 1} \ge \dfrac{1}{\alpha + 1} > 0$ (vì $\alpha$ là số nguyên dương). Do đó bất đẳng thức cần chứng minh đúng theo nguyên lý quy nạp.

Suy ra $u_{n+1}^{\beta+1} \ge \dfrac{n^{\alpha+1}}{\alpha + 1}, \forall n \in \mathbb{Z}^+$ $(2.9)$.

Từ kết quả $(2.6)$ và $(2.8)$ ta có:
$$u_{n+1}^{\beta+1} \le u_n^{\beta+1} + (\beta + 1)n^\alpha + (\alpha + 1) \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{n^{\alpha l}}{n^{(\alpha+1)(l-1)}} \quad (2.10).$$
Suy ra:
$$u_{n+1}^{\beta+1} \le u_n^{\beta+1} + (\beta + 1)n^\alpha + (\alpha + 1) \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{n^{l - \alpha - 1}} \quad (2.11).$$
Vì vậy ta được:
$$u_{n+1}^{\beta+1} \le 1 + (\beta + 1)\sum_{k=1}^{n} k^\alpha + (\alpha + 1)\sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{l - \alpha - 1}} \quad (2.12).$$

Theo bổ đề ở trên ta có:
$$\lim_{n\to+\infty} \frac{1}{n^{\alpha+1}}\left[1 + (\beta + 1)\sum_{k=1}^{n} k^\alpha\right] = \frac{\beta + 1}{\alpha + 1} \quad (2.13).$$

Vì
$$\sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{l - \alpha - 1}} \le \sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{1 - \alpha}} \le \beta \max_{2 \le l \le \beta+1} \{C_{\beta+1}^l\} \sum_{k=1}^{n} k^{\alpha - 1},$$
cho nên ta có:
$$\sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{l - \alpha - 1}} \le \beta \max_{2 \le l \le \beta+1} \{C_{\beta+1}^l\} n \cdot n^{\alpha - 1} = \beta \max_{2 \le l \le \beta+1} \{C_{\beta+1}^l\} n^\alpha.$$

Từ đó ta có:
$$\lim_{n\to+\infty} \frac{1}{n^{\alpha+1}} (\alpha + 1) \sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{l - \alpha - 1}} = 0 \quad (2.14).$$

Do đó theo các kết quả $(2.8)$ và $(2.12)$ ta có:
$$1 + (\beta + 1)\sum_{k=1}^{n} k^\alpha \le u_{n+1}^{\beta+1} \le 1 + (\beta + 1)\sum_{k=1}^{n} k^\alpha + (\alpha + 1)\sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{l - \alpha - 1}}.$$

Bằng cách chia cho $n^{\alpha+1}$, ta được:
$$\frac{1}{n^{\alpha+1}} + (\beta + 1)\frac{1}{n^{\alpha+1}}\sum_{k=1}^{n} k^\alpha \le \frac{u_{n+1}^{\beta+1}}{n^{\alpha+1}} \le \frac{1}{n^{\alpha+1}} + (\beta + 1)\frac{1}{n^{\alpha+1}}\sum_{k=1}^{n} k^\alpha + (\alpha + 1)\frac{1}{n^{\alpha+1}}\sum_{k=1}^{n} \sum_{l=2}^{\beta+1} C_{\beta+1}^l \frac{1}{k^{l - \alpha - 1}}.$$
Từ đây theo nguyên lý kẹp và sử dụng các kết quả $(2.13)$ và $(2.14)$ ta có điều phải chứng minh.

**Thí dụ 8 (TST Bà Rịa – Vũng Tàu 2020).** *Cho dãy số $(u_n)$ xác định bởi công thức:*
$$\begin{cases} u_1 = 2 \\ u_{n+1} = u_n + \dfrac{n}{u_n}, \quad n \ge 1. \end{cases}$$
*Chứng minh rằng dãy số $(v_n)$ với $v_n = \dfrac{u_n}{n}$ có giới hạn hữu hạn và tính giới hạn đó.*

**Lời giải.** Áp dụng định lý 2.3 với $\alpha = \beta = 1$ ta có điều phải chứng minh ($\lim v_n = 1$).

**Thí dụ 9 (TST Đại học Vinh 2020).** *Cho dãy số $(u_n)$ được xác định bởi công thức truy hồi:*
$$\begin{cases} u_1 = 1 \\ u_{n+1} = u_n + \dfrac{n^2}{u_n^2}, \quad n \ge 1. \end{cases}$$
*Chứng minh rằng $\lim\limits_{n\to\infty} \dfrac{u_n}{n} = 1$.*

**Lời giải.** Áp dụng định lý 2.3 với $\alpha = \beta = 2$ ta có điều phải chứng minh.

**Thí dụ 10 (Bà Rịa – Vũng Tàu 2022).** *Xét dãy số $(u_n)$ xác định bởi công thức:*
$$\begin{cases} u_1 = 1 \\ u_{n+1} = u_n + \dfrac{2}{u_n} + \dfrac{n}{u_n^4}, \quad n \ge 1. \end{cases}$$
*Chứng tỏ rằng $\lim\limits_{n\to\infty} \dfrac{u_n}{\sqrt{n}}$ có giới hạn hữu hạn và tính giới hạn đó.*

**Lời giải.** Phương pháp giải giống như định lý 2.3. Với mọi số nguyên dương $n$, ta có:
$$u_{n+1}^2 > \left(u_n + \frac{2}{u_n}\right)^2 = u_n^2 + 4 + \frac{4}{u_n^2} \quad (2.15).$$
Vì vậy ta có kết quả $u_{n+1}^2 > 1 + 4n$ $(2.16)$. Từ đó và công thức truy hồi ta được:
$$u_{n+1}^2 = u_n^2 + \frac{4}{u_n^2} + \frac{n^2}{u_n^8} + 4 + \frac{2n}{u_n^3} + \frac{4n}{u_n^5} \quad (2.17).$$

Do vậy, từ công thức $(2.16)$ để tiện cho đánh giá ta có thể coi $u_n^2 \ge n$, do đó từ $(2.17)$ ta có:
$$u_{n+1}^2 \le u_n^2 + \frac{4}{n} + \frac{n^2}{n^4} + 4 + \frac{2n}{n\sqrt{n}} + \frac{4n}{n^2\sqrt{n}} \quad (2.18).$$
Ta có $\dfrac{n^2}{n^4} \le \dfrac{1}{n}$; $\dfrac{2n}{n\sqrt{n}} \le \dfrac{2}{\sqrt{n}}$; $\dfrac{4n}{n^2\sqrt{n}} \le \dfrac{4}{n}$ $(2.19)$, cho nên ta có kết quả:
$$u_{n+1}^2 \le u_n^2 + 4 + \frac{9}{n} + \frac{2}{\sqrt{n}}.$$
Từ đó suy ra:
$$u_{n+1}^2 \le 1 + 4n + \sum_{k=1}^{n}\left(\frac{9}{k} + \frac{2}{\sqrt{k}}\right) \quad (2.20).$$

Vì $\lim \displaystyle\sum_{k=1}^{n+1} \frac{9}{k} - \lim \displaystyle\sum_{k=1}^{n} \frac{9}{k} = \lim \frac{9}{n + 1} = 0$ nên theo hệ quả 1.2 ta có $\lim \dfrac{1}{n} \displaystyle\sum_{k=1}^{n} \frac{9}{k} = 0$. Tương tự như vậy vì $\lim \dfrac{2}{\sqrt{n + 1}} = 0$ nên $\lim \dfrac{1}{n} \displaystyle\sum_{k=1}^{n} \frac{2}{\sqrt{k}} = 0$.

Do đó, theo các công thức $(2.16)$ và $(2.20)$, ta có:
$$\frac{1 + 4n}{n + 1} < \frac{u_{n+1}^2}{n + 1} \le \frac{1 + 4n}{n + 1} + \frac{1}{n + 1}\sum_{k=1}^{n}\left(\frac{9}{k} + \frac{2}{\sqrt{k}}\right).$$
Do đó theo nguyên lý kẹp, ta có $\lim\limits_{n\to\infty} \dfrac{u_{n+1}^2}{n + 1} = 4$ hay $\lim\limits_{n\to\infty} \dfrac{u_n}{\sqrt{n}} = 2$.

### Bài tập rèn luyện

**Bài 1 (TST Quảng Ninh 2023).** Cho dãy số $(x_n)$ được xác định bởi công thức truy hồi:
$$\begin{cases} x_1 = \dfrac{2023}{2022} \\ x_{n+1} = \dfrac{2023 x_n}{2022 x_n + 1}, \quad n \ge 1. \end{cases}$$
a) Với mỗi số nguyên dương $n$, đặt $y_n = \displaystyle\sum_{k=1}^{n} (x_k - 1)$. Chứng minh rằng dãy số $(y_n)$ có giới hạn hữu hạn.
b) Tìm tất cả các số thực dương $a$ sao cho dãy số $u_n = \displaystyle\sum_{k=1}^{n} a^k(x_k - 1)$ có giới hạn hữu hạn.

**Bài 2.** Cho dãy số $(a_n)$ được xác định bởi công thức truy hồi: $a_0 = \dfrac{1}{2};\; a_{n+1} = a_n - a_n^2, n \ge 0$. Hãy tìm giới hạn của dãy số $(n a_n)$.

**Bài 3.** Cho dãy số $(a_n)$ được xác định bởi công thức truy hồi: $2a_{n+1} - 2a_n + a_n^2 = 0, n = 0, 1, 2, \dots$
a) Chứng minh rằng dãy số đã cho là dãy số giảm.
b) Nếu $a_0 = 1$, tìm giới hạn của dãy số đã cho.
c) Trong trường hợp dãy số có giới hạn hữu hạn, hãy tìm giới hạn của dãy số $(n a_n)$.

**Bài 4.** Cho dãy số $(u_n)_{n=1}^{\infty}$ xác định bởi công thức:
$$\begin{cases} u_1 = 1 \\ u_{n+1} = \dfrac{\sqrt{u_n^2 + 2019 u_n} + u_n}{2}, \quad n \ge 1. \end{cases}$$
a) Đặt $v_n = \displaystyle\sum_{k=1}^{n} \frac{1}{u_k^2}$. Tìm $\lim\limits_{n\to\infty} v_n$.
b) Tìm $\lim\limits_{n\to\infty} \dfrac{u_n}{n}$.

**Bài 5.** Cho dãy số $(u_n)$ xác định bởi công thức:
$$\begin{cases} u_1 = 1 \\ u_{n+1} = u_n + \dfrac{1}{2u_n}, \quad n \ge 1. \end{cases}$$
Chứng minh rằng:
a) $n \le u_n^2 < n + \sqrt[3]{n}$.
b) $\lim\limits_{n\to\infty} (u_n - \sqrt{n}) = 0$.

### Tài liệu tham khảo

1. Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên 2015*, năm 2015.
2. Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên 2017*, năm 2017.
3. Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên 2018*, năm 2018.
4. Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên 2019*, năm 2019.
