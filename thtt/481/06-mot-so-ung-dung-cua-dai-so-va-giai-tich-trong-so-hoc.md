---
layout: thtt_article
title: "Một số ứng dụng của đại số và giải tích trong số học"
slug: 06-mot-so-ung-dung-cua-dai-so-va-giai-tich-trong-so-hoc
section: "Phương pháp giải toán"
author: "Phạm Đức Hiệp (GV ĐH Giáo Dục, ĐHQG Hà Nội)"
issue: 481
month: "07"
year: 2017
magazine_pages: "15–18"
pages: [17, 18, 19, 20]
lang: vi
permalink: /thtt/481/06-mot-so-ung-dung-cua-dai-so-va-giai-tich-trong-so-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Nhiều bài toán số học nếu chỉ dùng công cụ thuần túy số học sẽ gặp khó khăn, nhưng khi kết hợp các đồng nhất thức đại số, tỉ lệ thức hoặc giới hạn trong giải tích lại cho lời giải ngắn gọn và dễ tổng quát hóa.

## Phần 1. Ứng dụng của đại số trong số học

**Thí dụ 1.** Cho $x, y, z, t \in \mathbb{Z}^+$ thỏa mãn $xy = zt$. Chứng minh $x^n + y^n + z^n + t^n$ là hợp số với mọi $n \in \mathbb{N}$.

**Chứng minh.** Giả sử tồn tại $n \in \mathbb{N}$ để $x^n + y^n + z^n + t^n = p$ là số nguyên tố. Vì $x^n y^n = z^n t^n$, ta có
$$p t^n = (x^n + y^n + z^n + t^n)t^n = x^n t^n + y^n t^n + x^n y^n + t^{2n} = (x^n + t^n)(y^n + t^n).$$
Do đó $p \mid (x^n + t^n)$ hoặc $p \mid (y^n + t^n)$, vô lí vì $0 < x^n + t^n, y^n + t^n < p$. Vậy $x^n + y^n + z^n + t^n$ là hợp số.

**Thí dụ 2.** Cho $p$ là số nguyên tố và $m, n \in \mathbb{Z}^+$. Giả sử tồn tại $a, b, c, d \in \mathbb{Z}^+$ sao cho $p = ma^2 + nb^2 = mc^2 + nd^2$. Chứng minh:
1. Nếu $m > 1$ hoặc $n > 1$ thì $a = c$ và $b = d$;
2. Nếu $m = n = 1$ thì $(a, b)$ là một hoán vị của $(c, d)$.

**Chứng minh.** Từ các đồng nhất thức
$$(ma^2 + nb^2)(mc^2 + nd^2) = (mac + nbd)^2 + mn(ad - bc)^2 = (mac - nbd)^2 + mn(ad + bc)^2,$$
$$(mac + nbd)(ad + bc) = (ma^2 + nb^2)cd + (mc^2 + nd^2)ab,$$
suy ra
$$p^2 = (mac + nbd)^2 + mn(ad - bc)^2 = (mac - nbd)^2 + mn(ad + bc)^2 \quad (1)$$
và $p(ab + cd) = (mac + nbd)(ad + bc)$, nên $p \mid (mac + nbd)$ hoặc $p \mid (ad + bc)$.
- Nếu $m > 1$ hoặc $n > 1$ thì $mn > 1$, nên từ $(1)$ có $p^2 \ge mn(ad + bc)^2 > (ad + bc)^2 \Rightarrow p > ad + bc$, suy ra $p \nmid (ad + bc)$. Do đó $p \mid (mac + nbd) \Rightarrow (mac + nbd)^2 \ge p^2$. Theo $(1)$, $mn(ad - bc)^2 = 0 \Rightarrow \dfrac{a}{c} = \dfrac{b}{d}$. Từ tỉ lệ thức $\dfrac{ma^2}{mc^2} = \dfrac{nb^2}{nd^2} = \dfrac{p}{p} = 1$, suy ra $a = c$ và $b = d$.
- Nếu $m = n = 1$: trường hợp $p \mid (ac + bd)$ cho $a = c, b = d$; trường hợp $p \mid (ad + bc)$ cho $(ad + bc)^2 \ge p^2 \Rightarrow ac = bd \Rightarrow a = d, b = c$.

*Nhận xét.* Có thể dùng đồng dư: $ma^2 \equiv -nb^2 \pmod p$ và $mc^2 \equiv -nd^2 \pmod p \Rightarrow p \mid (mac - nbd)(mac + nbd)$, dẫn đến cùng kết quả.

**Thí dụ 3.** Cho $n \in \mathbb{Z}^+$ và số có ba chữ số $\overline{abc}$ thỏa mãn $\overline{abc}, \overline{bca}, \overline{cab}$ đều chia hết cho $n$. Chứng minh $n \mid (a^3 + b^3 + c^3 - 3abc)$.

**Chứng minh.** Ta có $n$ chia hết $(100a + 10b + c)(c^2 - ab)$, $(100b + 10c + a)(a^2 - bc)$ và $(100c + 10a + b)(b^2 - ca)$. Cộng ba tích lại thu được
$$100\bigl[a(c^2 - ab) + b(a^2 - bc) + c(b^2 - ca)\bigr] + 10\bigl[b(c^2 - ab) + c(a^2 - bc) + a(b^2 - ca)\bigr] + \bigl[c(c^2 - ab) + a(a^2 - bc) + b(b^2 - ca)\bigr].$$
Hai ngoặc đầu bằng $0$, ngoặc cuối bằng $a^3 + b^3 + c^3 - 3abc$, suy ra $n \mid (a^3 + b^3 + c^3 - 3abc)$.

*Tổng quát:* Với mọi $n, a, b, c, k, l \in \mathbb{Z}$, nếu $n$ chia hết $ka + lb + c$, $kb + lc + a$, $kc + la + b$ thì $n \mid (a^3 + b^3 + c^3 - 3abc)$ (thực chất là định thức ma trận cấp 3).

## Phần 2. Ứng dụng của giải tích trong số học

**Bổ đề 1.** Nếu dãy số nguyên $(a_n)_{n \ge 1}$ có giới hạn $\lim_{n \to \infty} a_n = a \in \mathbb{R}$ thì tồn tại $n_0$ sao cho $a_n = a$ với mọi $n \ge n_0$ (đặc biệt $a \in \mathbb{Z}$).

**Bổ đề 2.** Với đa thức thực $f(x) = a_d x^d + \dots + a_0$ bậc $d \ge 0$, ta có $\lim_{x \to \infty} \dfrac{f(x)}{x^d} = a_d$.

**Thí dụ 4.** Cho $a, b \in \mathbb{R}$ sao cho $2^n a + b$ là số chính phương với mọi $n \in \mathbb{Z}^+$. Chứng minh $a = 0$.

**Chứng minh.** Giả sử $a \neq 0$, suy ra $a > 0$ và tồn tại dãy số tự nhiên $x_n$ với $x_n^2 = 2^n a + b$. Ta có
$$(x_{n+2} - 2x_n)(x_{n+2} + 2x_n) = (2^{n+2}a + b) - 4(2^n a + b) = -3b.$$
Do $\lim_{n \to \infty} x_n = +\infty$, suy ra $\lim_{n \to \infty}(x_{n+2} - 2x_n) = 0$. Theo Bổ đề 1, tồn tại $n_0$ để $x_{n+2} = 2x_n \; (\forall n \ge n_0)$, kéo theo $b = 0$. Khi đó $a$ và $2a$ đều là số chính phương, vô lí vì $a > 0$. Vậy $a = 0$.

**Thí dụ 5.** Cho đa thức bậc hai hệ số thực $f(x) = ax^2 + bx + c$ sao cho $f(n)$ là số chính phương với mọi $n \in \mathbb{Z}^+$. Chứng minh $f(x)$ là bình phương của một đa thức bậc nhất hệ số nguyên.

**Chứng minh.** Viết $f(n) = a_n^2$ ($a_n \in \mathbb{N}$). Theo Bổ đề 2, $a = \lim \dfrac{a_n^2}{n^2} > 0$, nên $a_n > 0$ với mọi $n \ge n_0$. Ta có
$$\lim_{n \to \infty}(a_{n+1} - a_n) = \lim_{n \to \infty}\frac{\dfrac{f(n+1) - f(n)}{n}}{\sqrt{\dfrac{f(n+1)}{n^2}} + \sqrt{\dfrac{f(n)}{n^2}}} = \frac{2a}{2\sqrt{a}} = \sqrt{a}.$$
Theo Bổ đề 1, $\sqrt{a} = A \in \mathbb{Z}^+$ và tồn tại $n_1 \ge n_0$ để $a_{n+1} - a_n = A \; (\forall n \ge n_1)$, suy ra $a_{n_1 + k} = a_{n_1} + kA$. Đặt $B = a_{n_1} - n_1 A \in \mathbb{Z}$, khi đó $f(n_1 + k) = (A(n_1 + k) + B)^2 \; \forall k \in \mathbb{N}$, nên $f(x) \equiv (Ax + B)^2$.

*Mở rộng:* Nếu đa thức thực bậc $k \ge 1$ nhận giá trị là lũy thừa bậc $k$ của số tự nhiên với mọi $n \in \mathbb{Z}^+$ thì $f(x)$ là lũy thừa bậc $k$ của một đa thức bậc nhất hệ số nguyên.

**Thí dụ 6.** Tìm tất cả đa thức hệ số nguyên $f(x)$ sao cho với mỗi số nguyên tố $p$ và mỗi $n \in \mathbb{Z}^+$, tồn tại số nguyên tố $q$ và $m \in \mathbb{Z}^+$ thỏa $f(p^n) = q^m$.

**Chứng minh.** Nếu $\deg f = 0$ thì $f(x) = q^m$ ($q$ nguyên tố, $m \in \mathbb{Z}^+$). Xét $d = \deg f \ge 1$. Lấy số nguyên tố $p$ bất kì; tồn tại $q$ nguyên tố, $m \in \mathbb{Z}^+$ sao cho $f(p) = q^m$. Với mọi $k \in \mathbb{N}$, theo định lí Fermat nhỏ $q \mid p(p^{q-1} - 1) \mid (p^{k(q-1)+1} - p) \mid \bigl(f(p^{k(q-1)+1}) - f(p)\bigr)$, nên $q \mid f(p^{k(q-1)+1})$, suy ra $f(p^{k(q-1)+1}) = q^{m_k}$. Theo Bổ đề 2:
$$p^{(q-1)d} = \lim_{k \to \infty}\frac{f(p^{(k+1)(q-1)+1})}{f(p^{k(q-1)+1})} = \lim_{k \to \infty} q^{m_{k+1} - m_k}.$$
Theo Bổ đề 1, tồn tại $M \in \mathbb{Z}$ sao cho $p^{(q-1)d} = q^M$, suy ra $q = p$. Vậy với mỗi số nguyên tố $p$, $f(p) = p^{M_p}$. Gọi $(p_k)$ là dãy các số nguyên tố tăng dần. Khi đó $a_d = \lim_{k \to \infty} p_k^{M_{p_k} - d} \ge 1$, nên theo Bổ đề 1 ta có $M_{p_k} = d$ (và $a_d = 1$) với mọi $k \ge k_2$, tức $f(p_k) = p_k^d$ với vô hạn số nguyên tố $p_k$. Do đó $f(x) = x^d$.

*Đáp số:* $f(x) = q^m$ ($q$ nguyên tố, $m \in \mathbb{Z}^+$) hoặc $f(x) = x^d$ ($d \in \mathbb{Z}^+$).

## Bài tập dành cho bạn đọc

1. **[Iranian MO 2010]** Cho $a > b > 0$ nguyên thỏa $(a - b, ab + 1) = (a + b, ab - 1) = 1$. Chứng minh $(a - b)^2 + (ab + 1)^2$ không là số chính phương.
2. **[USAMO 2015]** Cho $a, b, c, d, e \in \mathbb{Z}^+$ đôi một khác nhau thỏa $a^4 + b^4 = c^4 + d^4 = e^5$. Chứng minh $ac + bd$ là hợp số.
3. **[Bulgarian MO 2011]** Tìm tất cả đa thức hệ số nguyên $P(x)$ sao cho với mọi $n \in \mathbb{Z}^+$, phương trình $P(x) = 2^n$ có nghiệm nguyên.
4. **[Canadian MO 2010]** Cho $P(x), Q(x) \in \mathbb{Z}[x]$, $Q \not\equiv 0$, đặt $a_n = n! + n$. Chứng minh nếu $P(a_n)/Q(a_n) \in \mathbb{Z}$ với mọi $n$ mà $Q(a_n) \neq 0$, thì $P(n)/Q(n) \in \mathbb{Z}$ với mọi $n$ mà $Q(n) \neq 0$.
