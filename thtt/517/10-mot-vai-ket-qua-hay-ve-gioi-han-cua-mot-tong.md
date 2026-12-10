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
lang: vi
permalink: /thtt/517/10-mot-vai-ket-qua-hay-ve-gioi-han-cua-mot-tong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## I. Đặt vấn đề

Bài viết nghiên cứu sự hội tụ và giới hạn của tổng liên quan đến các dãy truy hồi dạng
$$u_1 \in \mathbb{R},\; u_{n+1} = au_n^2 + bu_n + c \quad (n \ge 1) \qquad (1.1)$$
và mở rộng sang dạng
$$u_1 \in \mathbb{R},\; u_{n+1} = au_n^{\lambda + 1} + bu_n^\lambda + cu_n + d \quad (n \ge 1) \qquad (1.2)$$
với $\lambda, a, b, c, d$ là các số thực cho trước, cùng các minh họa qua nhiều đề thi Olympic sinh viên và học sinh.

---

## II. Kết quả đạt được

**Định lý 2.1.** *Cho $a, b$ là các số thực cho trước và $(u_n)$ là dãy số xác định bởi*
$$\begin{cases} u_1 = a \\ u_{n+1} = u_n^2 + (1 - 2b)u_n + b^2, & (n \ge 1). \end{cases}$$
*Dãy số trên hội tụ khi và chỉ khi $b - 1 \le a \le b$.*

**Chứng minh.** Ta có $u_{n+1} = u_n + (u_n - b)^2$, nên $(u_n)$ là dãy số tăng.
- *Điều kiện cần:* Nếu $(u_n)$ có giới hạn hữu hạn $l$, ta có $l = l + (l - b)^2 \Leftrightarrow l = b$. Do đó $u_{n+1} \le b \Leftrightarrow u_n^2 + (1 - 2b)u_n + b^2 - b \le 0 \Leftrightarrow b - 1 \le u_n \le b$. Với $n = 1$ suy ra $b - 1 \le a \le b$.
- *Điều kiện đủ:* Giả sử $b - 1 \le a \le b$. Xét $f(x) = x^2 + (1 - 2b)x + b^2$ trên $[b - 1; b]$. Ta có $f'(x) = 2x + 1 - 2b = 0 \Leftrightarrow x = b - \frac{1}{2} \in [b - 1; b]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-10-bbt.svg' | relative_url }}" alt="Bảng biến thiên của f(x) trên [b-1; b]">
</figure>

Từ bảng biến thiên suy ra $b - 1 \le f(x) \le b$ với mọi $x \in [b - 1; b]$. Quy nạp cho $b - 1 \le u_n \le b,\; \forall n \ge 1$, nên $(u_n)$ tăng và bị chặn trên bởi $b$, suy ra hội tụ.

---

**Định lý 2.2.** *Cho dãy số $(u_n)$ xác định bởi*
$$\begin{cases} u_1 = \alpha \\ u_{n+1} = \beta u_n^2 + \beta(a + b)u_n + a(\beta b - 1), & (n \ge 1). \end{cases}$$
*Nếu $\beta > 0$, $[\beta(a + b) - 1]^2 - 4\beta a(\beta b - 1) \le 0$ và $\alpha > \max\left\{-a;\; \frac{1}{\beta} - b\right\}$ thì dãy số đã cho không có giới hạn hữu hạn.*

**Chứng minh.** Ta có $u_{n+1} - u_n = \beta u_n^2 + [\beta(a + b) - 1]u_n + a(\beta b - 1) \ge 0$ (do $\Delta \le 0$ và $\beta > 0$), nên $(u_n)$ không giảm. Nếu có giới hạn $l \ge \alpha$ thì $l = -a$ hoặc $l = \frac{1}{\beta} - b$, mâu thuẫn với giả thiết về $\alpha$.

**Hệ quả 2.3.** *Với $(u_n)$ như Định lý 2.2 và $\beta = \frac{1}{b - a} > 0$, $[\beta(a + b) - 1]^2 - 4\beta a(\beta b - 1) \le 0$, $\alpha > \max\left\{-a;\; \frac{1}{\beta} - b\right\}$, ta có:*
$$\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + b} = \frac{1}{a + \alpha}.$$

*Chứng minh.* Từ $u_{k+1} + a = \beta(u_k + a)(u_k + b)$ và $\beta(b - a) = 1$, suy ra $\frac{1}{u_k + a} - \frac{1}{u_{k+1} + a} = \frac{1}{u_k + b}$. Lấy tổng theo $k$ từ $1$ đến $n$ và cho $n \to +\infty$ ($\lim u_n = +\infty$) ta được điều phải chứng minh.

- **Thí dụ 2.4 (Đề thi viên chức Hà Nội 2014).** $u_1 = 3,\; u_{n+1} = \frac{1}{3}(u_n^2 - u_n + 4)$. Áp dụng Hệ quả 2.3 với $a = -2, b = 1, \beta = \frac{1}{3}, \alpha = 3 \Rightarrow \lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 1} = 1$.
- **Thí dụ 2.5.** $u_1 = 1,\; u_{n+1} = \sqrt{u_n(u_n + 1)(u_n + 2)(u_n + 3) + 1} = u_n^2 + 3u_n + 1$. Với $a = \alpha = \beta = 1, b = 2 \Rightarrow \lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 2} = \frac{1}{2}$.
- **Thí dụ 2.6.** $u_1 \in \mathbb{R},\; u_{n+1} = \frac{u_n^2}{u_n^2 - u_n + 1}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n u_k$:
  - Nếu $u_1 = 0$: giới hạn bằng $0$;
  - Nếu $u_1 = 1$: giới hạn bằng $+\infty$;
  - Nếu $u_1 > 1$: $\lim u_n = 1 \Rightarrow$ tổng tiến tới $+\infty$;
  - Nếu $u_1 < 1, u_1 \ne 0$: $\lim u_n = 0$ và $u_k = \frac{1}{u_{k+1} - 1} - \frac{1}{u_k - 1}$, suy ra tổng bằng $-1 - \frac{1}{u_1 - 1}$.
- **Thí dụ 2.7.** $u_1 \in (0; 1),\; u_{n+1} = u_n^2 - u_n + 1$. Theo Định lý 2.1, $\lim u_n = 1$. Từ $u_k = \frac{u_{k+1} - 1}{u_k - 1}$ suy ra $\prod_{k=1}^n u_k = \frac{u_{n+1} - 1}{u_1 - 1} \to 0$.

---

**Định lý 2.8.** *Cho dãy số $(u_n)$ xác định bởi $u_1 = \alpha,\; u_{n+1} = \beta u_n^2 + (1 + a\beta + b\beta)u_n + ab\beta$ ($n \ge 1$). Nếu $\beta > 0$ và $\alpha > \max\{-a; -b\}$ thì*
$$\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k + b}{u_{k+1} + a} = \frac{1}{\beta(a + \alpha)}.$$

**Hệ quả 2.9.** *Cho $u_1 = \alpha,\; u_{n+1} = \beta u_n^2 + (1 + 2a\beta)u_n + \beta a^2$ ($n \ge 1$). Nếu $\beta > 0$ và $\alpha > -a$ thì $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k + a}{u_{k+1} + a} = \frac{1}{\beta(a + \alpha)}$.*

**Hệ quả 2.10.** *Cho $u_1 = \alpha,\; u_{n+1} = \beta u_n^2 + (1 + a\beta)u_n$ ($n \ge 1$). Nếu $\beta > 0$ và $\alpha > \max\{-a; 0\}$ thì $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} + a} = \frac{1}{\beta(a + \alpha)}$.*

- **Thí dụ 2.11 (Olympic 30/4 - 1999).** $u_1 = 1,\; u_{n+1} = u_n + \frac{u_n^2}{1999} \Rightarrow \lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1}} = 1999$.
- **Thí dụ 2.12.** $u_1 = 2019,\; u_{n+1} = \frac{2017}{2018}u_n + \frac{u_n^2}{2018} \Rightarrow \lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} - 1} = 1$.

**Hệ quả 2.13.** *Cho $\lambda > 0$ và dãy số $(u_n)$ xác định bởi $u_1 = \alpha,\; u_{n+1} = \beta u_n^{\lambda + 1} + a\beta u_n^\lambda + (1 + b\beta)u_n + ab\beta$ ($n \ge 1$). Nếu $\beta > 0$ và $\alpha > \max\left\{0;\; -a;\; |b|^{1/\lambda}\right\}$ thì*
$$\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k^\lambda + b}{u_{k+1} + a} = \frac{1}{\beta(\alpha + a)}.$$

- **Thí dụ 2.14.** $u_1 = 1,\; u_{n+1} = u_n + u_n^{2013} \Rightarrow \lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k^{2012}}{u_{k+1}} = 1$.
- **Thí dụ 2.15 (Đồng Tháp đề nghị).** $u_1 = 1,\; u_{n+1} = u_n^{2020} + 2018u_n^{2019} + u_n \Rightarrow \lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k^{2019}}{u_{k+1} + 2018} = \frac{1}{2019}$.

---

## III. Bài tập tương tự

1. $u_1 = 1,\; u_{n+1} = \sqrt{u_n(u_n + 2)(u_n + 4)(u_n + 6) + 16}$. Tính $\lim_{n \to +\infty} \prod_{k=1}^n \frac{1}{u_k + 5}$.
2. *(Putnam 1956)* $u_1 = 2,\; u_{n+1} = u_n^2 - u_n + 1$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 1}$.
3. *(Olympic 30/4 - 2015)* $u_1 = \frac{2016}{2015},\; u_{n+1} = u_n^2 + 2u_n$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 2}$.
4. *(ĐH Hùng Vương, Phú Thọ)* $u_1 = 4,\; u_{n+1} = u_n^2 - 3u_n + 4$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k - 1}$.
5. *(CĐ Tuyên Quang)* $u_1 = \sqrt{2},\; u_{n+1} = u_n + \frac{u_n^2}{2013\sqrt{2}}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1}}$.
6. *(SPKT Vĩnh Long)* $u_1 = 1,\; u_{n+1} = u_n + \frac{u_n^2}{2018}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1}}$.
7. *(Olympic 30/4 - 1999)* $u_1 = 2,\; u_{n+1} = \frac{u_n^2 + 1999u_n}{2000}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} - 1}$.
8. $u_1 = 2,\; u_{n+1} = \frac{2013}{2014}u_n + \frac{u_n^2}{2014}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{u_k}{u_{k+1} - 1}$.
9. *(ĐHKT Hà Nội)* $u_1 = a,\; 2019u_n = 2019u_{n+1} + (u_n - 2019)^2$. Chứng minh $(u_n)$ đơn điệu; tính $\lim \sum \frac{u_k - 2019}{u_{k+1} - 2019}$ (khi không có giới hạn hữu hạn) và $\lim n(u_n - 2019)$ (khi có giới hạn hữu hạn).
10. $u_1 = 3,\; u_{n+1} = \frac{1}{5}(u_n^2 + u_n + 4)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 3}$.
11. $u_1 = \sqrt{2} + \sqrt{3},\; u_{n+1} = (\sqrt{3} - \sqrt{2})u_n^2 + (2\sqrt{6} - 5)u_n + 3\sqrt{3} - 3\sqrt{2}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + \sqrt{2}}$.
12. Cho $m > 1, a > 4$, $u_1 = a,\; u_{n+1} = \frac{u_n^{m+1} + 3u_n + 6}{u_n^m - u_n + 1}$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k^m + 7}$.
13. *(ĐH Hùng Vương, Phú Thọ)* $u_1 = 5,\; u_{n+1} = \frac{1}{7}(u_n^2 - u_n + 16)$. Tính $\lim_{n \to +\infty} \sum_{k=1}^n \frac{1}{u_k + 3}$.
14. *(ĐHSP Huế)* $u_1 = 1,\; u_{n+1} = (n + 1)(u_n + 1)$. Tính $\lim_{n \to +\infty} \prod_{k=1}^n \left(1 + \frac{1}{u_k}\right)$.

---

## Tài liệu tham khảo

[1] Nguyễn Hoàng Anh, *Chuyên đề giới hạn của dãy số*, năm 2018.
[2] Khuyết danh, *A collection of limits*, năm 2011.
[3]–[10] Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên* các năm 2013–2019.
