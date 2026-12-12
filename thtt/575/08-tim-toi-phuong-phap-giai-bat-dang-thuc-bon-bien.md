---
layout: thtt_article
title: "Tìm tòi phương pháp giải cho bài toán – Bất đẳng thức bốn biến"
slug: "tim-toi-phuong-phap-giai-bat-dang-thuc-bon-bien"
section: "Phương pháp giải toán"
author: "Nguyễn Minh Thọ (214 Điện Biên Phủ, Q. 3, TP. Hồ Chí Minh)"
issue: 575
month: 5
year: 2025
magazine_pages: "38–42"
pages: "38–42"
lang: vi
permalink: /thtt/575/tim-toi-phuong-phap-giai-bat-dang-thuc-bon-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết trình bày một số phương pháp tiếp cận cho các bài toán đẳng thức và bất đẳng thức bốn biến bậc cao: (i) công thức truy hồi tổng quát từ phương trình bậc bốn; (ii) xây dựng bất đẳng thức bốn biến từ bất đẳng thức Schur ba biến; và (iii) bổ đề "chặn tích" cho bốn số thực không âm.

## I. Xác định công thức truy hồi tổng quát cho bài toán 4 biến

Xét phương trình bậc bốn với bốn nghiệm $a, b, c, d \in \mathbb{R}$:

$$(x - a)(x - b)(x - c)(x - d) = 0 \Leftrightarrow x^4 - px^3 + qx^2 - sx + r = 0 \quad (2),$$

với $p = a + b + c + d$, $q = ab + ac + ad + bc + bd + cd$, $s = abc + abd + acd + bcd$, $r = abcd$.

Đặt $S_n = a^n + b^n + c^n + d^n$ ($n \ge 1$). Ta có $S_1 = p$, $S_2 = p^2 - 2q$, $S_3 = p^3 - 3pq + 3s$. Nhân hai vế của (2) với $x^{n-4}$ ($n \ge 4$) rồi cộng theo $a, b, c, d$ thu được hệ thức truy hồi:

$$S_n = p S_{n-1} - q S_{n-2} + s S_{n-3} - r S_{n-4} \quad (4).$$

Từ đó tính được:

$$\begin{aligned}
S_4 &= p^4 - 4p^2 q + 4ps + 2q^2 - 4r; \\
S_5 &= p^5 - 5p^3 q + 5p^2 s + 5pq^2 - 5pr - 5qs; \\
S_6 &= p^6 - 6p^4 q + 6p^3 s + 9p^2 q^2 - 6p^2 r - 12pqs - 2q^3 + 6qr + 3s^2; \\
S_7 &= p^7 - 7p^5 q + 7p^4 s + 14p^3 q^2 - 7p^3 r - 21p^2 qs - 7pq^3 + 14pqr + 7ps^2 + 7q^2 s - 7rs.
\end{aligned}$$

**Thí dụ 1.** *Cho $a, b, c, d \in \mathbb{R}$ thỏa mãn $a + b + c + d = 0$ và $a^2 + b^2 + c^2 + d^2 = 4$. Chứng minh rằng:*

a) $3(a^5 + b^5 + c^5 + d^5) = 10(a^3 + b^3 + c^3 + d^3)$;

b) $a^6 + b^6 + c^6 + d^6 \ge 3(a^4 + b^4 + c^4 + d^4) - 8$.

**Lời giải.** Ta có $p = 0$, $S_2 = -2q = 4 \Rightarrow q = -2$, $S_3 = 3s$, $S_4 = 8 - 4r$, $S_5 = 10s$, $S_6 = 3s^2 - 12r + 16$.

a) $3S_5 = 30s = 10S_3$ (đpcm).

b) $S_6 = 3s^2 - 12r + 16 = \dfrac{S_3^2}{3} - 12\left(2 - \dfrac{S_4}{4}\right) + 16 = \dfrac{S_3^2}{3} + 3S_4 - 8 \ge 3S_4 - 8$. Dấu "=" xảy ra khi $s = 0$.

**Thí dụ 2.** *Cho $a, b, c, d \in \mathbb{R}$. Chứng minh $12(a^2 + b^2 + c^2 + d^2) \ge 3(a + b + c + d)^2 \ge 8(ab + ac + ad + bc + bd + cd)$.*

**Lời giải.** Từ $\sum_{\text{sym}} (a - b)^2 \ge 0 \Leftrightarrow 3S_2 \ge 2q \Leftrightarrow 4S_2 \ge S_2 + 2q = p^2 \Leftrightarrow 4(p^2 - 2q) \ge p^2 \Leftrightarrow 3p^2 \ge 8q$. Dấu "=" xảy ra khi $a = b = c = d$.

**Thí dụ 3.** *Cho $a, b, c, d \in \mathbb{R}^+$. Chứng minh $qs \ge 6pr$.*

**Lời giải.** Khai triển $qs = (ab + ac + ad + bc + bd + cd)(abc + abd + acd + bcd)$ và ghép nhóm áp dụng AM-GM 3 số: $a^2 b^2 c + a^2 c^2 d + a^2 d^2 b \ge 3a^2 bcd$ (tương tự cho $b, c, d$), cộng thêm $3(a^2 bcd + b^2 acd + c^2 abd + d^2 abc)$ suy ra $qs \ge 6abcd(a + b + c + d) = 6pr$. Dấu "=" khi $a = b = c = d$.

## II. Xây dựng một bài toán bất đẳng thức 4 biến từ bất đẳng thức đã biết

a) Áp dụng bất đẳng thức Schur bậc 3 cho từng bộ $3$ số trong $4$ số không âm $a, b, c, d$:

$$(a + b - c)(b + c - a)(c + a - b) \le abc$$

và ba bất đẳng thức tương tự. Cộng vế theo vế và rút gọn theo $p, q, s$ thu được bất đẳng thức mạnh:

$$18s \ge -3p^3 + 11pq.$$

b) Với $a, b, c, d \ge 0$, đặt $T = (a + b + c - d)(a + b + d - c)(a + c + d - b)(b + c + d - a)$. Áp dụng $mn \le \left(\dfrac{m + n}{2}\right)^2$ cho từng cặp thừa số thu được $T \le (a + b)^2(c + d)^2$, $T \le (a + c)^2(b + d)^2$, $T \le (a + d)^2(b + c)^2$. Cộng ba bất đẳng thức lại và biểu diễn theo $p, q, s, r$:

$$3p^4 + 22ps + 2q^2 \ge 12p^2 q + 40r.$$

## III. Xây dựng bổ đề "chặn tích" cho bài toán bất đẳng thức 4 biến

**Bổ đề.** *Cho $a, b, c, d \ge 0$ thỏa mãn $p = a + b + c + d = 4$. Tồn tại $t \in [0; 1]$ sao cho $q = 6 - 6t^2$ và $a^2 + b^2 + c^2 + d^2 = 4 + 12t^2$. Khi đó:*

a) $s \ge -\dfrac{44}{3}t^2 + 4 \ge 4 - 20t^2$ và $(1 - t^2)s \ge 4r$;

b) $(1 - 3t)\left(-9t^3 + 12t^2 + 3t - 2 + \dfrac{3s}{4}\right) \le r \le (1 + 3t)\left(9t^3 + 12t^2 - 3t - 2 + \dfrac{3s}{4}\right)$.

**Chứng minh.** Từ $8q \le 3p^2 = 48 \Rightarrow q \le 6$, nên tồn tại $t \in [0; 1]$ thỏa $q = 6 - 6t^2$. Từ $4 + 12t^2 = a^2 + b^2 + c^2 + d^2 \ge a^2 + \dfrac{(4 - a)^2}{3}$ suy ra $1 - 3t \le a, b, c, d \le 1 + 3t$. Do đó:

$$\sum_{\text{cyc}} a(b - 1 + 3t)(c - 1 + 3t)(d - 1 + 3t) \ge 0, \qquad \sum_{\text{cyc}} a(b - 1 - 3t)(c - 1 - 3t)(d - 1 - 3t) \le 0.$$

Khai triển $\sum_{\text{cyc}} a(b - w)(c - w)(d - w) = -4w^3 + 12(1 - t^2)w^2 - 3ws + 4r$ tại $w = 1 - 3t$ và $w = 1 + 3t$ cho hai bất đẳng thức:

$$\begin{cases}
4r + 3s(3t - 1) - 108t^4 + 180t^3 - 12t^2 - 36t + 8 \ge 0 \\
4r - 3s(3t + 1) - 108t^4 - 180t^3 - 12t^2 + 36t + 8 \le 0
\end{cases}$$

Trừ hai bất đẳng thức thu được $s \ge 4 - 20t^2$; kết hợp $qs \ge 6pr$ cho $(1 - t^2)s \ge 4r$; từ $18s \ge -3p^3 + 11pq$ suy ra $s \ge -\dfrac{44}{3}t^2 + 4$; và hai bất đẳng thức trên cho trực tiếp phần b).

*Lưu ý:* Với $0 \le t \le \dfrac{1}{3}$, ta có $r \ge 27t^4 + 12t^3 - 8t^2 + 1 \ge 27t^4 - 12t^2 + 1 \ge 0$.

**Thí dụ 4 (Leo Giugiuc – 2024).** *Cho $a, b, c, d \ge 0$ và $S = 4(a^2 + b^2 + c^2 + d^2) - (a + b + c + d)^2$. Chứng minh:*

$$(a + b + c + d)^2\left(\frac{S}{3} + \sqrt{abcd}\right) \ge (a^2 + b^2 + c^2 + d^2)^2.$$

**Lời giải.** Chuẩn hóa $p = 4$, đặt $q = 6 - 6t^2$ ($t \in [0; 1]$). Bất đẳng thức tương đương với:

$$\sqrt{r} \ge \frac{(3q - 16)q}{12} \Leftrightarrow \sqrt{r} \ge 9t^4 - 10t^2 + 1 = (t - 1)(3t - 1)(3t + 1)(t + 1) \quad (8).$$

Chỉ cần xét $0 \le t \le \dfrac{1}{3}$. Theo bổ đề, $r \ge 27t^4 - 12t^2 + 1 \ge 0$, nên đủ chứng minh:

$$27t^4 - 12t^2 + 1 \ge (9t^4 - 10t^2 + 1)^2 \Leftrightarrow t^2(1 - 3t)(3t + 1)(9t^4 - 19t^2 + 8) \ge 0,$$

đúng vì $9t^4 - 19t^2 + 8 \ge 6 > 0$ trên $\left[0; \dfrac{1}{3}\right]$. Dấu "=" xảy ra khi $t = 0$ ($a = b = c = d = 1$) hoặc $t = \dfrac{1}{3}$ (một biến bằng $0$, ba biến còn lại bằng nhau).

**Thí dụ 5.** *Cho $a, b, c, d \ge 0$. Chứng minh $4r + p^2 q \ge q^2 + 4ps$.*

**Lời giải.** Chuẩn hóa $p = 4$, đặt $q = 6 - 6t^2$ ($t \in [0; 1]$). Bất đẳng thức tương đương $9t^4 + 6t^2 + 4s - 15 \le r$. Vì $s \le 4(1 - t^2)$, vế trái $\le (t^2 - 1)(3t - 1)(3t + 1)$. Với $t \in \left[\dfrac{1}{3}; 1\right]$ thì vế trái $\le 0 \le r$. Với $t \in \left[0; \dfrac{1}{3}\right]$, dùng $r \ge 27t^4 + 12t^3 - 8t^2 + 1$, ta cần $(t^2 - 1)(3t - 1)(3t + 1) \le 27t^4 + 12t^3 - 8t^2 + 1 \Leftrightarrow -2t^2(3t + 1)^2 \le 0$ (đúng). Dấu "=" khi $a = b = c = d$.

## Bài tập vận dụng

**Bài 1.** Cho $a, b, c, d \in \mathbb{R}$ thỏa mãn $a + b + c + d = 2$ và $ab + ac + ad + bc + bd + cd = 0$. Chứng minh:

a) $5(a^4 + b^4 + c^4 + d^4) = 2(a^5 + b^5 + c^5 + d^5) + 16$;

b) $6(a^4 + b^4 + c^4 + d^4) \le a^6 + b^6 + c^6 + d^6 + 32$.

**Bài 2.** Cho $a, b, c, d \in \mathbb{R}^+$. Chứng minh:

a) $16(a^3 + b^3 + c^3 + d^3) \ge (a + b + c + d)^3 \ge 16(abc + abd + acd + bcd)$;

b) $(a + b + c + d)(ab + ac + ad + bc + bd + cd) \ge 6(abc + abd + acd + bcd)$;

c) $(ab + ac + ad + bc + bd + cd)(abc + abd + acd + bcd) \ge 6abcd(a + b + c + d)$;

d) $5(ab + ac + ad + bc + bd + cd)^3 \ge 12abcd\left[6(a + b + c + d)^2 - (ab + ac + ad + bc + bd + cd)\right]$.

**Bài 3.** Cho $a, b, c, d \in \mathbb{R}^+$ với $p = 4$, $q = 6 - 6t^2$ ($t \in [0; 1]$). Chứng minh $4(1 - 2t)(1 + t)^2 \le s \le 4(1 + 2t)(1 - t)^2$.
