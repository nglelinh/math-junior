---
layout: thtt_article
title: "Về những dãy số sinh bởi hàm số"
slug: "09-ve-nhung-day-so-sinh-boi-ham-so"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Kiều Đình Minh (GV THPT Thanh Ba, Phú Thọ)"
issue: 380
month: "02"
year: 2009
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/380/09-ve-nhung-day-so-sinh-boi-ham-so/
---

Chuyên mục *Tìm hiểu sâu thêm Toán học sơ cấp* tiếp tục mở rộng chủ đề giới hạn dãy số (sau các bài đăng trên THTT số 361 và 368) bằng việc khảo sát lớp dãy truy hồi tạo bởi các hàm số nhiều biến.

### Thí dụ 1 (HSG Quốc gia THPT 1988)

*Cho dãy số $(x_n)_{n \ge 1}$ bị chặn, thỏa mãn $x_n + x_{n+1} \ge 2x_{n+2}$ với mọi $n \ge 1$. Chứng minh dãy $(x_n)$ hội tụ.*

**Lời giải.** Gọi $B$ là một cận dưới của $(x_n)$ và đặt $A_n = \max\{x_n, x_{n+1}\}$. Rõ ràng $A_n \ge B$ và

$$A_n = \max\left\{x_n, x_{n+1}, \frac{x_n + x_{n+1}}{2}\right\} \ge \max\left\{x_{n+1}, \frac{x_n + x_{n+1}}{2}\right\} \ge \max\{x_{n+1}, x_{n+2}\} = A_{n+1}.$$

Vì $(A_n)$ giảm và bị chặn dưới nên tồn tại giới hạn hữu hạn $L = \lim_{n \to +\infty} A_n$. Với mọi $\varepsilon > 0$, chọn $N_0$ sao cho $L - \dfrac{\varepsilon}{3} < A_n < L + \dfrac{\varepsilon}{3}$ với mọi $n \ge N_0$. Với $m > N_0$, ta luôn có $x_{m-1} \le A_{m-1} < L + \dfrac{\varepsilon}{3}$:
- Nếu $x_m > L - \dfrac{\varepsilon}{3}$ thì $L - \dfrac{\varepsilon}{3} < x_m \le A_m < L + \dfrac{\varepsilon}{3}$.
- Nếu $x_m \le L - \dfrac{\varepsilon}{3}$ thì vì $\max\{x_m, x_{m+1}\} = A_m > L - \dfrac{\varepsilon}{3}$ nên $x_{m+1} > L - \dfrac{\varepsilon}{3}$. Từ hệ thức truy hồi suy ra
  $$x_m \ge 2x_{m+1} - x_{m-1} > 2\left(L - \frac{\varepsilon}{3}\right) - \left(L + \frac{\varepsilon}{3}\right) = L - \varepsilon.$$

Như vậy $|x_m - L| < \varepsilon$ với mọi $m > N_0$, chứng tỏ $\lim_{n \to +\infty} x_n = L$.

**Bài tập tương tự** *(THTT – T11/365)*: Cho dãy $(x_n)$ bị chặn trên và thỏa mãn $x_{n+2} \ge \dfrac{1}{4}x_{n+1} + \dfrac{3}{4}x_n$ ($\forall n \ge 1$). Chứng minh $(x_n)$ hội tụ và tìm giới hạn.

### Thí dụ 2

*Cho $x_1, x_2 > 0$ và $x_{n+2} = \sqrt{x_{n+1}} + \sqrt{x_n}$ ($\forall n \ge 1$). Chứng minh $(x_n)$ hội tụ và tìm giới hạn.*

**Lời giải.** Xây dựng hai dãy kẹp $(a_n), (b_n)$:

$$a_1 = \max\{x_1, x_2, 4\},\; a_{n+1} = 2\sqrt{a_n}; \qquad b_1 = \min\{x_1, x_2, 4\},\; b_{n+1} = 2\sqrt{b_n}.$$

Ta có $(a_n)$ giảm về $4$, $(b_n)$ tăng về $4$, nên $\lim a_n = \lim b_n = 4$. Quy nạp theo $n$ cho thấy $b_n \le \min\{x_{2n}, x_{2n+1}\}$ và $\max\{x_{2n}, x_{2n+1}\} \le a_n$ với mọi $n \ge 1$. Áp dụng nguyên lí kẹp, suy ra $\lim_{n \to +\infty} x_n = 4$.

**Bài tập tương tự** *(THTT – T8/357)*: Cho $x_0, x_1, x_2 > 0$ và $x_{n+2} = \sqrt{x_{n+1}} + \sqrt{x_n} + \sqrt{x_{n-1}}$ ($\forall n \ge 1$). Chứng minh $(x_n)$ hội tụ và tính giới hạn.

### Bài toán tổng quát

*Giả sử $f : \mathbb{R}_+^k \to \mathbb{R}$ đồng biến theo từng biến và có số $a > 0$ sao cho $f(x, \dots, x) > x$ khi $0 < x < a$ và $f(x, \dots, x) < x$ khi $x > a$. Với các số dương $x_1, \dots, x_k$ cho trước, xét dãy $x_n = f(x_{n-1}, x_{n-2}, \dots, x_{n-k})$ ($n > k$). Chứng minh $\lim_{n \to +\infty} x_n = a$.*

**Lời giải.** Có thể chứng minh $f$ liên tục tại $(a, \dots, a)$ và $f(a, \dots, a) = a$. Xác định hai dãy $(a_n), (b_n)$ theo cùng quy tắc truy hồi $u_n = f(u_{n-1}, \dots, u_{n-k})$ với $k$ số hạng đầu lần lượt bằng $\min\{x_1, \dots, x_k\}$ và $\max\{x_1, \dots, x_k\}$. Hai dãy này đơn điệu (tăng hoặc giảm về $a$ tùy vị trí so với $a$) và hội tụ về $a$. Do $f$ tăng theo từng biến, quy nạp cho ta $a_n \le x_n \le b_n$ (hoặc theo thứ tự cận dưới–cận trên tương ứng), nên theo định lí kẹp $\lim_{n \to +\infty} x_n = a$.

### Kiến thức bổ sung: Hàm số nhiều biến

Trên $\mathbb{R}^k = \{(x_1, \dots, x_k) \mid x_i \in \mathbb{R}\}$, một quy tắc $f$ gán mỗi điểm $x \in \mathbb{R}^k$ với duy nhất một số thực $y = f(x_1, \dots, x_k)$ gọi là hàm số $k$ biến (chẳng hạn $f(x_1, x_2, x_3) = \sqrt{x_1} + \sqrt{x_2} + \sqrt{x_3}$). Hàm $f : A \subset \mathbb{R}^k \to \mathbb{R}$ tăng theo biến $x_i$ nếu cố định các biến khác thì $x_{i_1} < x_{i_2} \Rightarrow f(\dots, x_{i_1}, \dots) < f(\dots, x_{i_2}, \dots)$. Ta viết $\lim_{x \to x^0} f(x) = l$ nếu $\forall \varepsilon > 0, \exists \delta > 0$ sao cho $|f(x) - l| < \varepsilon$ với mọi $x \in A$ thỏa $0 < |x_i - x_i^0| < \delta$ ($\forall i = 1, \dots, k$); hàm $f$ liên tục tại $x^0 \in A$ nếu $\lim_{x \to x^0} f(x) = f(x^0)$.
