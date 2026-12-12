---
layout: thtt_article
title: "Tính chất số học đặc trưng trong bài toán đa thức"
slug: "10-tinh-chat-so-hoc-dac-trung-trong-bai-toan-da-thuc"
section: "Diễn đàn phương pháp giải toán"
author: "Nguyễn Lưu (GV THPT chuyên Hà Tĩnh)"
issue: 456
month: "06"
year: 2015
magazine_pages: "12–15, tiếp tr. 26"
pages: "12–15, 26"
lang: vi
permalink: /thtt/456/10-tinh-chat-so-hoc-dac-trung-trong-bai-toan-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/photos/header-diendan-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán">
</figure>

Nhiều bài toán về đa thức trong các kì thi học sinh giỏi Quốc gia và Quốc tế có bản chất là bài toán số học (tính chia hết, chẵn lẻ, số nguyên tố, định lí Bézout, Fermat nhỏ, tiêu chuẩn Eisenstein).

## Nhắc lại kiến thức cơ bản

- Đa thức bậc $n$ có không quá $n$ nghiệm thực; đa thức có vô số nghiệm là đa thức không.
- Hai đa thức bậc $\le n$ bằng nhau tại $n + 1$ giá trị phân biệt thì đồng nhất bằng nhau.
- Định lí Bézout: dư khi chia $f(x)$ cho $x - c$ là $f(c)$. Với $f, g \in \mathbb{Z}[x]$ luôn tồn tại $\text{ƯCLN}(f, g) = d$ và các đa thức $u, v$ sao cho $fu + gv = d$.
- Mọi nghiệm $x_0$ của $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n$ ($a_0 \neq 0$) thỏa mãn $|a_0|(|x_0| - 1) \le \max_{1 \le k \le n}|a_k|$.
- **Tiêu chuẩn Eisenstein:** Cho $P(x) = a_n x^n + \dots + a_1 x + a_0 \in \mathbb{Z}[x]$. Nếu tồn tại số nguyên tố $p$ sao cho $p \nmid a_n$, $p \mid a_k$ ($\forall k < n$) và $p^2 \nmid a_0$ thì $P(x)$ bất khả quy trên $\mathbb{Q}[x]$.

## Các bài toán điển hình

**Bài toán 1.** Cho $P(x), Q(x) \in \mathbb{Z}[x]$ và $a \in \mathbb{Z}$ thỏa mãn $P(a) = P(a + 2015) = 0$; $Q(2014) = 2016$. Chứng minh $Q(P(x)) = 1$ không có nghiệm nguyên.

*Lời giải.* $P(x) = (x - a)(x - a - 2015)g(x)$ luôn chẵn với mọi $x \in \mathbb{Z}$. Nếu $Q(P(x_0)) = 1$ với $x_0 \in \mathbb{Z}$ thì $Q(2014) = [2014 - P(x_0)]h(x_0) + 1$; vế trái chẵn ($2016$), vế phải lẻ — mâu thuẫn.

**Bài toán 2.** Tồn tại hay không đa thức $P(x)$ bậc $2015$ sao cho $P(x^2 - 2014)$ chia hết cho $P(x)$?

*Lời giải.* Xét $P(x) = (x + a)^{2015}$ với $a$ là nghiệm của $a^2 + a - 2014 = 0$. Khi đó $P(x^2 - 2014) = [(x + a)^2 - 2a(x + a)]^{2015} = (x + a)^{2015}(x - a)^{2015} \vdots P(x)$.

**Bài toán 3.** Cho $k \in \mathbb{N}^*$. Tìm mọi đa thức $P(x)$ thỏa mãn $(x - 2015)^k P(x) = (x - 2016)^k P(x + 1)$.

*Lời giải.* $x = 2016$ là nghiệm bội $\ge k$ của $P(x)$, nên $P(x) = (x - 2016)^k Q(x)$. Thay vào giả thiết suy ra $Q(x) = Q(x + 1)$, tức $Q(x) \equiv a$ (hằng số). Vậy $P(x) = a(x - 2016)^k$.

**Bài toán 4.** Cho $P, Q \in \mathbb{Z}[x]$ sao cho $xP(x^3) + Q(x^3)$ chia hết cho $x^2 + x + 1$. Gọi $d = \gcd(P(2015), Q(2015))$. Chứng minh $d \ge 2014$.

*Lời giải.* Phân tích $xP(x^3) + Q(x^3) = [Q(x^3) - Q(1)] + x[P(x^3) - P(1)] + [xP(1) + Q(1)]$. Vì hai hạng tử đầu chia hết cho $x^3 - 1$ (nên chia hết cho $x^2 + x + 1$), suy ra $xP(1) + Q(1) \vdots (x^2 + x + 1)$, do đó $P(1) = Q(1) = 0$. Vậy $P(x) = (x - 1)R_1(x), Q(x) = (x - 1)R_2(x)$, suy ra $2014 \mid P(2015)$ và $2014 \mid Q(2015) \Rightarrow d \ge 2014$.

**Bài toán 5.** Cho $f(x) = x^{2017} + ax^2 + bx + c$ ($a, b, c \in \mathbb{Z}$) có ba nghiệm nguyên $x_1, x_2, x_3$. Chứng minh $(a^{2017} + b^{2017} + c^{2017} + 1)(x_1 - x_2)(x_2 - x_3)(x_3 - x_1) \vdots 2017$.

*Lời giải.* Vì $2017$ nguyên tố, theo định lí Fermat nhỏ $x_i^{2017} \equiv x_i \pmod{2017}$, nên $g(x_i) = ax_i^2 + (b + 1)x_i + c \equiv 0 \pmod{2017}$ với $i = 1, 2, 3$. Nếu $2017 \nmid (x_1 - x_2)(x_2 - x_3)(x_3 - x_1)$ thì từ $g(x_1) - g(x_2) \equiv 0$ và $g(x_2) - g(x_3) \equiv 0 \pmod{2017}$ suy ra $a \equiv 0$, $b + 1 \equiv 0$, $c \equiv 0 \pmod{2017}$, nên $a^{2017} + b^{2017} + c^{2017} + 1 \equiv a + b + c + 1 \equiv 0 \pmod{2017}$.

**Bài toán 6.** Cho $n \ge 2$ và $P(x) = x^n + a_{n-1}x^{n-1} + \dots + a_1 x + 1$ có các hệ số nguyên dương đối xứng ($a_k = a_{n-k}$). Chứng minh tồn tại vô số cặp số nguyên dương $(x, y)$ sao cho $x \mid P(y)$ và $y \mid P(x)$.

*Lời giải.* Cặp $(1, P(1))$ thỏa mãn. Giả sử chỉ có hữu hạn cặp, chọn cặp $(x, y)$ với $y$ lớn nhất ($y > x$). Do $a_k = a_{n-k}$ nên $x^n P\left(\dfrac{P(y)}{x}\right) = [P(y)]^n P\left(\dfrac{x}{P(y)}\right) \equiv P(x) \equiv 0 \pmod y$; lại có $\gcd(x, y) = 1$ nên $y \mid P\left(\dfrac{P(y)}{x}\right)$. Hơn nữa $\dfrac{P(y)}{x} > \dfrac{y^2}{x} > y$, mâu thuẫn tính lớn nhất của $y$.

**Bài toán 7.** Cho $a, b, c \in \mathbb{Z}$ phân biệt và $P \in \mathbb{Z}[x]$ thỏa $P(a) = P(b) = P(c) = 2$. Chứng minh $P(x) - 3 = 0$ vô nghiệm nguyên.

*Lời giải.* $P(x) - 2 = (x - a)(x - b)(x - c)Q(x)$. Nếu $P(d) = 3$ ($d \in \mathbb{Z}$) thì $(d - a)(d - b)(d - c)Q(d) = 1$, vô lí vì ba số nguyên $d - a, d - b, d - c$ phân biệt không thể cùng thuộc $\{-1, 1\}$.

**Bài toán 8.** Cho $f \in \mathbb{Z}[x]$. Nếu $Q(x) = f(x) + 12$ có ít nhất $6$ nghiệm nguyên phân biệt thì $f(x)$ không có nghiệm nguyên.

*Lời giải.* Nếu $f(x_0) = 0$ thì $12 = |x_0 - x_1|\cdots|x_0 - x_6|\cdot|g(x_0)| \ge 1^2 \cdot 2^2 \cdot 3^2 = 36$ *(bản in ghi $24$)*, vô lí.

**Bài toán 9.** Cho $f \in \mathbb{Z}[x]$ bậc $5$ nhận giá trị $2015$ tại $4$ số nguyên phân biệt. Chứng minh $f(x) = 2046$ vô nghiệm nguyên.

*Lời giải.* Nếu $f(x_0) = 2046$ thì $31 = (x_0 - x_1)(x_0 - x_2)(x_0 - x_3)(x_0 - x_4)g(x_0)$, vô lí vì $31$ nguyên tố không thể viết thành tích $4$ số nguyên đôi một khác nhau.

**Bài toán 10.** Chứng minh $P(x) = (x - 1)(x - 2)\cdots(x - 2015) - 1$ bất khả quy trên $\mathbb{Z}[x]$.

*Lời giải.* Giả sử $P = F \cdot G$ với $\deg F, \deg G \ge 1$, hệ số cao nhất cùng bằng $1$. Với mọi $k = 1, \ldots, 2015$, $F(k)G(k) = -1 \Rightarrow F(k) + G(k) = 0$. Do $\deg(F + G) \le 2014$ nên $F + G \equiv 0$, mâu thuẫn hệ số cao nhất.

**Bài toán 11 (IMO 1993).** Chứng minh $f(x) = x^n + 5x^{n-1} + 3$ ($n \ge 2$) bất khả quy trên $\mathbb{Z}[x]$.

*Lời giải.* Với $n \ge 3$, giả sử $f = g \cdot h$ với $k = \deg g > 1$ và $|g(0)| = 1$. Gọi $a_1, \ldots, a_k$ là nghiệm của $g$, ta có $|a_1 \cdots a_k| = 1$ và $a_i^{n-1}(a_i + 5) = -3$, suy ra $|(a_1 + 5)\cdots(a_k + 5)| = 3^k$. Mặt khác $|g(-5)| = |(a_1 + 5)\cdots(a_k + 5)|$ là ước của $f(-5) = 3$, mâu thuẫn vì $k > 1$.

**Bài toán 12 (VMO 2013–2014).** Chứng minh $P(x) = (x^2 - 7x + 6)^{2n} + 13$ ($n \in \mathbb{N}^*$) không thể phân tích thành tích của $n + 1$ đa thức khác hằng hệ số nguyên.

*Lời giải.* $P(x)$ bậc $4n$, vô nghiệm thực nên mỗi nhân tử có bậc chẵn. Nếu có $n + 1$ nhân tử thì ít nhất hai nhân tử bậc $2$, giả sử $P_1(x) = x^2 + ax + b, P_2(x) = x^2 + cx + d > 0$. Vì $P(1) = P(6) = 13$ nguyên tố, giả sử $P_1(1) = 1 \Rightarrow a = -b$, khi đó $P_1(6) = 36 - 5b \in \{1, 13\}$. Trường hợp $36 - 5b = 1 \Rightarrow b = 7, a = -7 \Rightarrow P_1(x) = x^2 - 7x + 7$ có nghiệm thực (mâu thuẫn); trường hợp $36 - 5b = 13$ không có $b$ nguyên.

## Bài tập

1. Tìm $m, n \in \mathbb{N}^*$ để $f(x) = x^3 - 17x^2 + mx - n^2$ có tất cả các nghiệm đều nguyên.
2. Cho $Q(x) = x^3 + 19x^2 + 99x + a$ ($a \in \mathbb{Z}$). Chứng minh với mọi số nguyên tố $p \ge 5$, trong $Q(0), Q(1), \ldots, Q(p - 1)$ có không quá $3$ số chia hết cho $p$.
3. Xác định đa thức $P(x)$ bậc nhỏ nhất, hệ số nguyên không âm sao cho $4^n + P(n) \vdots 27$ với mọi $n \in \mathbb{N}^*$.
4. Cho $4$ số nguyên tố phân biệt $p_1, p_2, p_3, p_4$. Chứng minh không tồn tại đa thức bậc $3$ hệ số nguyên $Q(x)$ thỏa mãn $|Q(p_1)| = |Q(p_2)| = |Q(p_3)| = |Q(p_4)| = 3$.
5. Cho $n \in \mathbb{Z}^+$. Tìm số tự nhiên $k$ nhỏ nhất sao cho tồn tại đa thức monic $P(x) \in \mathbb{Z}[x]$ bậc $k$ thỏa mãn $n \mid P(x)$ với mọi $x \in \mathbb{Z}$.
6. Cho $P(x) = ax^3 + bx^2 + cx + d \in \mathbb{Z}[x]$ với $3 \mid a, 3 \mid b, 3 \nmid c$. Chứng minh với mỗi $n \in \mathbb{N}$ tồn tại $a_n \in \mathbb{Z}$ sao cho $3^n \mid P(a_n)$.
7. Xét $P_n(x) = C_n^2 + C_n^5 x + \dots + C_n^{3k+2} x^k$ ($k = \left\lfloor\dfrac{n-2}{3}\right\rfloor$).
   - a) Chứng minh $P_{n+3}(x) = 3P_{n+2}(x) - 3P_{n+1}(x) + (x + 1)P_n(x)$.
   - b) Tìm tất cả các số tự nhiên $a$ sao cho $P_n(a^3)$ chia hết cho $3^{\lfloor(n-1)/2\rfloor}$ với mọi $n \ge 2$.
8. Tìm mọi $n$ để $x^n + 4$ phân tích được thành tích hai đa thức khác hằng hệ số nguyên.
9. Cho $p$ nguyên tố. Chứng minh $f_p(x) = x^{p-1} + x^{p-2} + \dots + x + 1$ bất khả quy trên $\mathbb{Z}[x]$.
