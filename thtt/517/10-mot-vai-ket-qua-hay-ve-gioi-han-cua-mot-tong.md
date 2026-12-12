---
layout: thtt_article
title: "Một vài kết quả hay về giới hạn của một tổng"
slug: "10-mot-vai-ket-qua-hay-ve-gioi-han-cua-mot-tong"
section: "Phương pháp giải toán"
author: "Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai), Trần Thị Thanh Minh (GV THPT Nguyễn Bỉnh Khiêm, Gia Lai), Huỳnh Kim Linh (GV THPT chuyên Lê Quý Đôn, Khánh Hòa)"
issue: 517
month: 7
year: 2020
magazine_pages: "33–40"
pages: "33–40"
lang: vi
permalink: /thtt/517/10-mot-vai-ket-qua-hay-ve-gioi-han-cua-mot-tong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## I. Đặt vấn đề

Nghiên cứu về dãy số và sự hội tụ của dãy số đóng một vai trò quan trọng và then chốt trong sự phát triển của hầu hết các lĩnh vực của toán học. Phương pháp giới hạn là phương pháp cơ bản mà dựa trên đó giải tích toán học được xây dựng và một trong những phép toán cơ bản của giải tích là chuyển qua giới hạn.

Như đã biết, dãy truy hồi cấp một $u_1 \in \mathbb{R},\; u_{n+1} = a u_n + f(n)\; (n \ge 1)$ đã được nhiều nhà toán học nghiên cứu và đạt được một số kết quả nhất định. Trong khi đó dãy truy hồi bậc hai:
$$u_1 \in \mathbb{R},\quad u_{n+1} = a u_n^2 + b u_n + c \quad (n \ge 1) \quad (1.1)$$
với $a, b, c \in \mathbb{R}$, và dạng tổng quát hơn:
$$u_1 \in \mathbb{R},\quad u_{n+1} = a u_n^{\lambda + 1} + b u_n^\lambda + c u_n + d \quad (n \ge 1) \quad (1.2)$$
với $\lambda, a, b, c, d \in \mathbb{R}$, ít được quan tâm hệ thống hơn. Bài viết này nghiên cứu sự hội tụ và giới hạn tổng liên quan đến (1.1) và (1.2), minh họa qua các đề thi Olympic trong và ngoài nước.

## II. Kết quả đạt được

**Định lý 2.1.** *Cho $a, b$ là các số thực cho trước và $(u_n)$ là dãy số được xác định bởi:*
$$\begin{cases} u_1 = a \\ u_{n+1} = u_n^2 + (1 - 2b)u_n + b^2,\; (n \ge 1) \end{cases}.$$
*Dãy số trên hội tụ khi và chỉ khi $b - 1 \le a \le b$.*

**Chứng minh.** Trước hết ta có $u_{n+1} = u_n + (u_n - b)^2$, do đó $(u_n)$ là dãy số tăng.

- *Điều kiện cần:* Giả sử dãy có giới hạn hữu hạn $l$, ta có $l = l + (l - b)^2 \Leftrightarrow l = b$. Vì vậy dãy tăng và bị chặn trên bởi $b$, nên với mọi $n$:
  $$u_{n+1} \le b \Leftrightarrow u_n^2 + (1 - 2b)u_n + b^2 - b \le 0 \Leftrightarrow b - 1 \le u_n \le b.$$
  Đặc biệt với $n = 1$ ta được $b - 1 \le a \le b$.
- *Điều kiện đủ:* Giả sử $b - 1 \le a \le b$. Ta chứng minh quy nạp $b - 1 \le u_n \le b,\; \forall n$ (*).
  Với $n = 1$, (*) đúng. Giả sử $b - 1 \le u_k \le b$. Xét $f(x) = x^2 + (1 - 2b)x + b^2$ trên $[b - 1; b]$. Ta có $f'(x) = 2x + (1 - 2b) = 0 \Leftrightarrow x = b - \frac{1}{2} \in [b - 1; b]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/10-bbt-dl21.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) = x^2 + (1-2b)x + b^2 trên [b-1; b]">
</figure>

  Từ bảng biến thiên suy ra $b - 1 < b - \frac{1}{4} \le u_{k+1} = f(u_k) \le b$. Theo nguyên lí quy nạp (*) đúng với mọi $n$, nên dãy tăng và bị chặn trên bởi $b$, do đó hội tụ.

**Định lý 2.2.** *Cho dãy số $(u_n)$ xác định bởi:*
$$\begin{cases} u_1 = \alpha \\ u_{n+1} = \beta u_n^2 + \beta(a + b)u_n + a(\beta b - 1),\; (n \ge 1) \end{cases}.$$
*Nếu các điều kiện sau thỏa mãn:*
- $\beta > 0$,
- $\left[\beta(a + b) - 1\right]^2 - 4\beta a(\beta b - 1) \le 0$,
- $\alpha > \max\left\{-a;\; \frac{1}{\beta} - b\right\}$,

*thì dãy số đã cho không có giới hạn hữu hạn.*

**Chứng minh.** Ta có $u_{n+1} - u_n = \beta u_n^2 + \left[\beta(a + b) - 1\right]u_n + a(\beta b - 1)$. Tam thức bậc hai tương ứng có $\Delta \le 0$ và hệ số $\beta > 0$ nên $u_{n+1} - u_n \ge 0,\; \forall n$; suy ra $(u_n)$ không giảm.

Nếu $(u_n)$ bị chặn trên thì tồn tại $l = \lim_{n \to +\infty} u_n \ge \alpha$, là nghiệm phương trình:
$$\beta x^2 + \left[\beta(a + b) - 1\right]x + a(\beta b - 1) = 0 \Leftrightarrow (x + a)\left[\beta(x + b) - 1\right] = 0 \Leftrightarrow x = -a \text{ hoặc } x = \frac{1}{\beta} - b.$$
Mâu thuẫn với $\alpha > \max\left\{-a;\; \frac{1}{\beta} - b\right\}$. Vậy $\lim_{n \to +\infty} u_n = +\infty$.

**Hệ quả 2.3.** *Cho dãy số $(u_n)$ như trong Định lý 2.2. Nếu $\beta = \frac{1}{b - a} > 0$, $\left[\beta(a + b) - 1\right]^2 - 4\beta a(\beta b - 1) \le 0$ và $\alpha > \max\left\{-a;\; \frac{1}{\beta} - b\right\}$ thì:*
$$\lim_{n \to +\infty} \sum_{k=1}^{n} \frac{1}{u_k + b} = \frac{1}{a + \alpha}.$$

**Chứng minh.** Theo Định lý 2.2, $u_n \to +\infty$ và $u_n \neq -a,\; u_n \neq -b$. Với mọi $k \ge 1$:
$$u_{k+1} + a = \beta\left[u_k^2 + (a + b)u_k + ab\right] = \beta(u_k + a)(u_k + b)$$
$$\Leftrightarrow \frac{1}{u_{k+1} + a} = \frac{1}{\beta(b - a)}\left(\frac{1}{u_k + a} - \frac{1}{u_k + b}\right) = \frac{1}{u_k + a} - \frac{1}{u_k + b} \Leftrightarrow \frac{1}{u_k + b} = \frac{1}{u_k + a} - \frac{1}{u_{k+1} + a}.$$
Lấy tổng theo $k = 1, \dots, n$ rồi cho $n \to +\infty$:
$$\sum_{k=1}^{n} \frac{1}{u_k + b} = \frac{1}{u_1 + a} - \frac{1}{u_{n+1} + a} \longrightarrow \frac{1}{a + \alpha}.$$

**Thí dụ 2.4 (Đề thi viên chức Hà Nội 2014).** *Cho $u_1 = 3,\; u_{n+1} = \frac{1}{3}(u_n^2 - u_n + 4)\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 1}$.*

*Lời giải.* Áp dụng Hệ quả 2.3 với $a = -2,\; b = 1,\; \beta = \frac{1}{3},\; \alpha = 3$, ta được giới hạn bằng $\frac{1}{a + \alpha} = 1$.

**Thí dụ 2.5 ([1]).** *Cho $u_1 = 1,\; u_{n+1} = \sqrt{u_n(u_n + 1)(u_n + 2)(u_n + 3) + 1}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 2}$.*

*Lời giải.* Vì $a(a + 1)(a + 2)(a + 3) + 1 = (a^2 + 3a + 1)^2$ nên $u_{n+1} = u_n^2 + 3u_n + 1$. Áp dụng Hệ quả 2.3 với $a = \alpha = \beta = 1,\; b = 2$, ta được giới hạn bằng $\frac{1}{a + \alpha} = \frac{1}{2}$.

**Thí dụ 2.6 ([4] – Dự bị).** *Cho $u_1 \in \mathbb{R},\; u_{n+1} = \frac{u_n^2}{u_n^2 - u_n + 1}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n u_k$.*

*Lời giải.* Với mọi $n \ge 1$, $u_{n+1} = \frac{u_n^2}{\left(u_n - \frac{1}{2}\right)^2 + \frac{3}{4}} \ge 0$, nên $u_n \ge 0,\; \forall n \ge 2$. Nếu $u_1 = 0$ thì $u_n = 0$; nếu $u_1 = 1$ thì $u_n = 1$.

Xét $u_1 \notin \{0, 1\}$. Ta có $u_{n+1} - 1 = \frac{u_n - 1}{u_n^2 - u_n + 1}$, suy ra nếu $u_1 < 1$ thì $u_n < 1,\; \forall n$; nếu $u_1 > 1$ thì $u_n > 1,\; \forall n$. Ngoài ra $\frac{u_{n+1}}{u_n} = \frac{u_n}{u_n^2 - u_n + 1} \le 1$ (với $n \ge 2$) nên $(u_n)$ giảm.
- Nếu $u_1 > 1$: $(u_n)$ giảm và bị chặn dưới bởi $1$, giải $l = \frac{l^2}{l^2 - l + 1} \Rightarrow l = 1$.
- Nếu $u_1 < 1$: $(u_n)$ giảm và bị chặn dưới bởi $0$, nên $\lim u_n = 0$.

Biến đổi $u_{k+1} - 1 = \frac{u_k - 1}{u_k^2 - u_k + 1} \Leftrightarrow u_k = \frac{1}{u_{k+1} - 1} - \frac{1}{u_k - 1}$, suy ra $\sum_{k=1}^n u_k = \frac{1}{u_{n+1} - 1} - \frac{1}{u_1 - 1}$.

*Kết luận:*
- Nếu $u_1 = 0$ thì $\lim \sum_{k=1}^n u_k = 0$.
- Nếu $u_1 = 1$ hoặc $u_1 > 1$ thì $\lim \sum_{k=1}^n u_k = +\infty$.
- Nếu $u_1 < 1$ và $u_1 \neq 0$ thì $\lim \sum_{k=1}^n u_k = -1 - \frac{1}{u_1 - 1}$.

**Thí dụ 2.7 ([2], trang 21).** *Cho $u_1 \in (0; 1),\; u_{n+1} = u_n^2 - u_n + 1\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \prod_{k=1}^n u_k$.*

*Lời giải.* Theo Định lý 2.1 (với $b = 1$), $(u_n)$ hội tụ về $l = 1$. Biến đổi $u_{k+1} - 1 = u_k(u_k - 1) \Leftrightarrow u_k = \frac{u_{k+1} - 1}{u_k - 1}$, suy ra $\prod_{k=1}^n u_k = \frac{u_{n+1} - 1}{u_1 - 1} \to 0$.

**Định lý 2.8.** *Cho dãy số $(u_n)$ xác định bởi:*
$$\begin{cases} u_1 = \alpha \\ u_{n+1} = \beta u_n^2 + (1 + a\beta + b\beta)u_n + ab\beta,\; (n \ge 1) \end{cases}.$$
*Nếu $\beta > 0$ và $\alpha > \max\{-a;\; -b\}$ thì:*
$$\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k + b}{u_{k+1} + a} = \frac{1}{\beta(a + \alpha)}.$$

**Chứng minh.** Ta có $u_{n+1} - u_n = \beta(u_n + a)(u_n + b) > 0$, nên $(u_n)$ tăng và không bị chặn trên (nếu có giới hạn $l$ thì $l = -a$ hoặc $l = -b$, mâu thuẫn $\alpha > \max\{-a; -b\}$). Biến đổi:
$$(u_{k+1} + a) - (u_k + a) = \beta(u_k + a)(u_k + b) \Leftrightarrow \frac{1}{u_k + a} - \frac{1}{u_{k+1} + a} = \beta\frac{u_k + b}{u_{k+1} + a}.$$
Lấy tổng theo $k$ rồi cho $n \to +\infty$ ta được điều phải chứng minh.

**Hệ quả 2.9.** *Cho $u_1 = \alpha,\; u_{n+1} = \beta u_n^2 + (1 + 2a\beta)u_n + \beta a^2\; (n \ge 1)$. Nếu $\beta > 0,\; \alpha > -a$ thì $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k + a}{u_{k+1} + a} = \frac{1}{\beta(a + \alpha)}$.*

**Hệ quả 2.10.** *Cho $u_1 = \alpha,\; u_{n+1} = \beta u_n^2 + (1 + a\beta)u_n\; (n \ge 1)$. Nếu $\beta > 0,\; \alpha > \max\{-a; 0\}$ thì $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} + a} = \frac{1}{\beta(a + \alpha)}$.*

**Thí dụ 2.11 (Olympic 30/4 – 1999).** *Cho $u_1 = 1,\; u_{n+1} = u_n + \frac{u_n^2}{1999}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1}}$.*

*Lời giải.* Áp dụng Hệ quả 2.10 với $\alpha = 1,\; \beta = \frac{1}{1999},\; a = 0$ được kết quả $1999$.

**Thí dụ 2.12 ([8] Giải Tích).** *Cho $u_1 = 2019,\; u_{n+1} = \frac{2017}{2018}u_n + \frac{u_n^2}{2018}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} - 1}$.*

*Lời giải.* Áp dụng Hệ quả 2.10 với $\alpha = 2019,\; \beta = \frac{1}{2018},\; a = -1$ được kết quả $1$.

**Hệ quả 2.13.** *Cho $\lambda > 0$ và dãy số $(u_n)$ xác định bởi:*
$$\begin{cases} u_1 = \alpha \\ u_{n+1} = \beta u_n^{\lambda + 1} + a\beta u_n^\lambda + (1 + b\beta)u_n + ab\beta,\; (n \ge 1) \end{cases}.$$
*Nếu $\beta > 0$ và $\alpha > \max\left\{0;\; -a;\; |b|^{1/\lambda}\right\}$ thì:*
$$\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k^\lambda + b}{u_{k+1} + a} = \frac{1}{\beta(\alpha + a)}.$$

**Chứng minh.** Ta có $u_{n+1} = u_n + \beta(u_n^\lambda + b)(u_n + a)$ (**). Quy nạp suy ra $u_n > \max\left\{0; -a; |b|^{1/\lambda}\right\}$ và $(u_n)$ tăng. Nếu bị chặn trên thì giới hạn $l \ge \alpha$ thỏa mãn $(l + a)(l^\lambda + b) = 0$, vô lí. Vậy $u_n \to +\infty$. Từ (**) chia hai vế cho $(u_{k+1} + a)(u_k + a)$:
$$\frac{1}{u_k + a} - \frac{1}{u_{k+1} + a} = \beta\frac{u_k^\lambda + b}{u_{k+1} + a}.$$
Lấy tổng theo $k$ và cho $n \to +\infty$ ta được điều phải chứng minh.

**Thí dụ 2.14.** *Cho $u_1 = 1,\; u_{n+1} = u_n + u_n^{2013}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k^{2012}}{u_{k+1}}$.*

*Lời giải.* Áp dụng Hệ quả 2.13 với $\alpha = 1,\; \beta = 1,\; a = b = 0,\; \lambda = 2012$, kết quả bằng $1$.

**Thí dụ 2.15 ([9] – Đồng Tháp đề nghị).** *Cho $u_1 = 1,\; u_{n+1} = u_n^{2020} + 2018 u_n^{2019} + u_n\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k^{2019}}{u_{k+1} + 2018}$.*

*Lời giải.* Áp dụng Hệ quả 2.13 với $\alpha = 1,\; \beta = 1,\; a = 2018,\; b = 0,\; \lambda = 2019$, kết quả bằng $\frac{1}{2019}$.

## III. Bài tập tương tự

1. Cho $u_1 = 1,\; u_{n+1} = \sqrt{u_n(u_n + 2)(u_n + 4)(u_n + 6) + 16}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \prod_{k=1}^n \frac{1}{u_k + 5}$ *(hoặc tổng tương ứng)*.
2. *(Putnam 1956)* Cho $u_1 = 2,\; u_{n+1} = u_n^2 - u_n + 1\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 1}$.
3. *(Olympic 30/4 – 2015)* Cho $u_1 = \frac{2016}{2015},\; u_{n+1} = u_n^2 + 2u_n\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 2}$.
4. *(ĐH Hùng Vương, Phú Thọ đề nghị)* Cho $u_1 = 4,\; u_{n+1} = u_n^2 - 3u_n + 4\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k - 1}$.
5. *(CĐ Tuyên Quang đề nghị)* Cho $u_1 = \sqrt{2},\; u_{n+1} = u_n + \frac{u_n^2}{2013\sqrt{2}}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1}}$.
6. *(SPKT Vĩnh Long đề nghị)* Cho $u_1 = 1,\; u_{n+1} = u_n + \frac{u_n^2}{2018}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1}}$.
7. *(Olympic 30/4 – 1999)* Cho $u_1 = 2,\; u_{n+1} = \frac{u_n^2 + 1999u_n}{2000}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} - 1}$.
8. Cho $u_1 = 2,\; u_{n+1} = \frac{2013}{2014}u_n + \frac{u_n^2}{2014}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} - 1}$.
9. *(ĐHKT Hà Nội)* Cho $u_1 = a,\; 2019u_n = 2019u_{n+1} + (u_n - 2019)^2\; (n \ge 1)$.
   a) Chứng minh dãy số đơn điệu.
   b) Nếu dãy không có giới hạn hữu hạn, tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k - 2019}{u_{k+1} - 2019}$.
   c) Nếu dãy có giới hạn hữu hạn, tính $\lim_{n \to +\infty} n(u_n - 2019)$.
10. Cho $u_1 = 3,\; u_{n+1} = \frac{1}{5}(u_n^2 + u_n + 4)\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 3}$.
11. Cho $u_1 = \sqrt{2} + \sqrt{3},\; u_{n+1} = (\sqrt{3} - \sqrt{2})u_n^2 + (2\sqrt{6} - 5)u_n + 3\sqrt{3} - 3\sqrt{2}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + \sqrt{2}}$.
12. Cho $m > 1,\; a > 4$, xét $u_1 = a,\; u_{n+1} = \frac{u_n^{m+1} + 3u_n + 6}{u_n^m - u_n + 1}\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k^m + 7}$.
13. *(ĐH Hùng Vương, Phú Thọ đề nghị)* Cho $u_1 = 5,\; u_{n+1} = \frac{1}{7}(u_n^2 - u_n + 16)\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 3}$.
14. *(ĐHSP Huế đề nghị)* Cho $u_1 = 1,\; u_{n+1} = (n + 1)(u_n + 1)\; (n \ge 1)$. Tính $\lim_{n \to +\infty} \prod_{k=1}^n \left(1 + \frac{1}{u_k}\right)$.

### Tài liệu tham khảo
- [1] Nguyễn Hoàng Anh, *Chuyên đề giới hạn của dãy số*, năm 2018.
- [2] Khuyết danh, *A collection of limits*, năm 2011.
- [3]–[10] Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên* các năm 2013–2019.
