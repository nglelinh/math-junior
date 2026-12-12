---
layout: thtt_article
title: "Giải bài kỳ trước (T1/513 – T12/513, L1/513 – L2/513)"
slug: "09-giai-bai-ky-truoc-513"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 517
month: 7
year: 2020
magazine_pages: "24–32"
pages: "24–32"
lang: vi
permalink: /thtt/517/09-giai-bai-ky-truoc-513/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/513
*Tìm các số nguyên tố $p, q, r$ thỏa mãn $p + q^2 + r^3 = 200$.*

**Lời giải.** Từ $p + q^2 + r^3 = 200$ suy ra $r^3 < 200$, nên $r \le 5$. Vì $r$ nguyên tố nên $r \in \{2, 3, 5\}$.

- **Với $r = 5$:** $p + q^2 = 75$ (lẻ) nên một trong hai số $p, q$ bằng $2$.
  - $p = 2 \Rightarrow q^2 = 73$ (loại).
  - $q = 2 \Rightarrow p = 71$ (nguyên tố, nhận).
- **Với $r = 3$:** $p + q^2 = 173$ (lẻ) nên một trong hai số $p, q$ bằng $2$.
  - $p = 2 \Rightarrow q^2 = 171$ (loại).
  - $q = 2 \Rightarrow p = 169 = 13^2$ (loại).
- **Với $r = 2$:** $p + q^2 = 192$ (chẵn) nên $p, q$ cùng lẻ và $q^2 < 192 \Rightarrow q \le 13$. Thử $q \in \{3, 5, 7, 11, 13\}$:
  - $q = 3 \Rightarrow p = 183 = 3 \cdot 61$ (loại).
  - $q = 5 \Rightarrow p = 167$ (nhận).
  - $q = 7 \Rightarrow p = 143 = 11 \cdot 13$ (loại).
  - $q = 11 \Rightarrow p = 71$ (nhận).
  - $q = 13 \Rightarrow p = 23$ (nhận).

Vậy có bốn bộ nghiệm $(p; q; r)$: $(71; 2; 5),\; (167; 5; 2),\; (71; 11; 2),\; (23; 13; 2)$.

*Nhận xét:* Có thể lập luận trực tiếp rằng tổng $p + q^2 + r^3 = 200$ chẵn nên tồn tại một số bằng $2$. *(Nguyễn Việt Hải — Tuyên dương nhiều bạn đọc từ Thái Nguyên, Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Ngãi, Sóc Trăng).*

## Bài T2/513
*Cho số thực $P = \frac{2^2 + 1}{2^2 + 3 \cdot 2 + 4} \cdot \frac{3^2 + 1}{3^2 + 3 \cdot 3 + 4} \cdots \frac{98^2 + 1}{98^2 + 3 \cdot 98 + 4}$ (tích $97$ phân số). Chứng minh $\frac{6}{10^6} < P < \frac{2}{83325}$.*

**Lời giải.** Với $a, b, k \in \mathbb{N}^*$ và $a > b > k$ ta có $\frac{b}{a} > \frac{b - k}{a - k}$ (*).

Áp dụng (*) cho mỗi thừa số ($n \ge 2$):
$$\frac{n^2 + 1}{n^2 + 3n + 4} > \frac{(n^2 + 1) - 2}{(n^2 + 3n + 4) - 2} = \frac{n^2 - 1}{n^2 + 3n + 2} = \frac{(n - 1)(n + 1)}{(n + 1)(n + 2)} = \frac{n - 1}{n + 2} \quad (1).$$

Suy ra:
$$P > \frac{1}{4} \cdot \frac{2}{5} \cdot \frac{3}{6} \cdots \frac{97}{100} = \frac{1 \cdot 2 \cdot 3}{98 \cdot 99 \cdot 100} > \frac{6}{10^6}.$$

Mặt khác, với mọi $n \ge 2$:
$$\frac{n^2 + 1}{n^2 + 3n + 4} < \frac{n}{n + 3} \Leftrightarrow (n^2 + 1)(n + 3) < n(n^2 + 3n + 4) \Leftrightarrow n > 1 \quad (2).$$

Áp dụng (2):
$$P < \frac{2}{5} \cdot \frac{3}{6} \cdot \frac{4}{7} \cdots \frac{98}{101} = \frac{2 \cdot 3 \cdot 4}{99 \cdot 100 \cdot 101} = \frac{2}{83325}.$$

*Nhận xét:* Tính trực tiếp hai thừa số đầu được $\frac{25}{154} < \frac{1}{6}$, từ đó có thể thu được đánh giá chặt hơn $P < \frac{1}{49995}$. *(Trần Hữu Nam).*

## Bài T3/513
*Tìm tất cả các số nguyên dương $a, b, c, d$ thỏa mãn $\begin{cases} a + b + c + d - 3 = ab \\ a + b + c + d - 3 = cd \end{cases}$.*

**Lời giải.** Cộng hai phương trình vế theo vế rồi biến đổi tương đương:
$$ab + cd = 2(a + b + c + d) - 6 \Leftrightarrow (a - 2)(b - 2) + (c - 2)(d - 2) = 2 \quad (*).$$

Không mất tính tổng quát, giả sử $a = \min\{a, b, c, d\}$. Từ (*) và $a, b, c, d \in \mathbb{N}^*$, suy ra $-1 \le a - 2 \le 1$:

1. **$a - 2 = -1 \Rightarrow a = 1$:** Hệ trở thành $c + d = 2$ và $b = cd$, cho $c = d = 1,\; b = 1$, tức $(1, 1, 1, 1)$.
2. **$a - 2 = 0 \Rightarrow a = 2$:** Phương trình (*) thành $(c - 2)(d - 2) = 2$, cho $(c, d) \in \{(4, 3), (3, 4)\}$. Thay vào hệ được $2 + b + 7 - 3 = 2b \Rightarrow b = 6$, thu được $(2, 6, 3, 4)$ và $(2, 6, 4, 3)$.
3. **$a - 2 = 1 \Rightarrow a = 3$:** Từ (*) suy ra $b - 2 = c - 2 = d - 2 = 1 \Rightarrow a = b = c = d = 3$.

Hoán vị $a \leftrightarrow b$, $c \leftrightarrow d$ và $(a, b) \leftrightarrow (c, d)$, ta thu được $10$ nghiệm: $(1,1,1,1),\; (3,3,3,3),\; (2,6,4,3),\; (6,2,4,3),\; (2,6,3,4),\; (6,2,3,4),\; (3,4,6,2),\; (3,4,2,6),\; (4,3,6,2),\; (4,3,2,6)$. *(Vũ Đình Hòa).*

## Bài T4/513
*Cho tứ giác $ABCD$ có $AB = AD,\; CB = CD$ và $\widehat{ABC} = 90^\circ$. Gọi $R, r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tứ giác $ABCD$. Chứng minh $R \ge r\sqrt{2}$.*

**Lời giải** *(theo Thân Kiều Trang, Cần Thơ).* Ta chứng minh bài toán tổng quát: *Cho tứ giác $ABCD$ nội tiếp $(O; R)$ và ngoại tiếp $(I; r)$. Chứng minh $R \ge r\sqrt{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/09-t4-513.svg' | relative_url }}" alt="Hình vẽ Bài T4/513 — Tứ giác ABCD vừa nội tiếp vừa ngoại tiếp">
</figure>

Đặt $AB = a,\; BC = b,\; CD = c,\; DA = d$. Vì tứ giác ngoại tiếp nên $a + c = b + d$ và
$$S_{ABCD} = \frac{1}{2}(a + b + c + d)r = (a + c)r \quad (1).$$

Lại có $2S_{ABC} \le ab,\; 2S_{ADC} \le cd \Rightarrow 2S_{ABCD} \le ab + cd$. Tương tự $2S_{ABCD} \le ad + bc$. Cộng lại:
$$4S_{ABCD} \le ab + cd + ad + bc = (a + c)(b + d) = (a + c)^2 \quad (2).$$

Từ (1) và (2) suy ra $S_{ABCD}^2 \ge 4r^2 S_{ABCD} \Rightarrow S_{ABCD} \ge 4r^2$.

Mặt khác $S_{ABCD} \le \frac{1}{2} AC \cdot BD \le 2R^2$, do đó $2R^2 \ge 4r^2 \Leftrightarrow R \ge r\sqrt{2}$. Đẳng thức xảy ra khi và chỉ khi $ABCD$ là hình vuông. *(Nguyễn Thanh Hồng).*

## Bài T5/513
*Cho các số thực dương $x, y, z$ thỏa mãn $\sqrt{x^2 + y^2} + \sqrt{y^2 + z^2} + \sqrt{z^2 + x^2} = 2020$. Tìm giá trị nhỏ nhất của $T = \frac{x^2}{y + z} + \frac{y^2}{z + x} + \frac{z^2}{x + y}$.*

**Lời giải.** Áp dụng $u + v \le \sqrt{2(u^2 + v^2)}$, ta có:
$$T \ge \frac{1}{\sqrt{2}}\left(\frac{x^2}{\sqrt{y^2 + z^2}} + \frac{y^2}{\sqrt{z^2 + x^2}} + \frac{z^2}{\sqrt{x^2 + y^2}}\right) \quad (1).$$

Đặt $a = \sqrt{x^2 + y^2},\; b = \sqrt{y^2 + z^2},\; c = \sqrt{z^2 + x^2}$ thì $a, b, c > 0$, $a + b + c = 2020$ và:
$$x^2 = \frac{a^2 + c^2 - b^2}{2},\quad y^2 = \frac{a^2 + b^2 - c^2}{2},\quad z^2 = \frac{b^2 + c^2 - a^2}{2}.$$

BĐT (1) trở thành:
$$\begin{aligned}
T &\ge \frac{1}{2\sqrt{2}}\left(\frac{a^2 + c^2 - b^2}{b} + \frac{a^2 + b^2 - c^2}{c} + \frac{b^2 + c^2 - a^2}{a}\right) \quad (2) \\
&= \frac{1}{2\sqrt{2}}\left(\frac{a^2 + c^2}{b} + \frac{a^2 + b^2}{c} + \frac{b^2 + c^2}{a} - (a + b + c)\right) \\
&\ge \frac{1}{2\sqrt{2}}\left(\frac{2ac}{b} + \frac{2ab}{c} + \frac{2bc}{a} - 2020\right).
\end{aligned}$$

Theo BĐT Cauchy:
$$\frac{2ac}{b} + \frac{2ab}{c} + \frac{2bc}{a} = \left(\frac{ac}{b} + \frac{ab}{c}\right) + \left(\frac{ab}{c} + \frac{bc}{a}\right) + \left(\frac{ac}{b} + \frac{bc}{a}\right) \ge 2(a + b + c) = 2 \cdot 2020.$$

Suy ra $T \ge \frac{1}{2\sqrt{2}} \cdot 2020 = 505\sqrt{2}$. Dấu bằng đạt được khi $a = b = c = \frac{2020}{3} \Leftrightarrow x = y = z = \frac{1010\sqrt{2}}{3}$.

*Nhận xét:* Từ (2) cũng có thể dùng $(a^2 + b^2 + c^2)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 3(a + b + c)$ hoặc bất đẳng thức Cauchy–Schwarz dạng phân thức. *(Nguyễn Anh Dũng).*

## Bài T6/513
*Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:*
$$\sqrt{\frac{ab}{bc^2 + 1}} + \sqrt{\frac{bc}{ca^2 + 1}} + \sqrt{\frac{ca}{ab^2 + 1}} \le \frac{a + b + c}{\sqrt{2}}.$$

**Lời giải.** Ta sử dụng BĐT Bunyakovsky và BĐT $\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y}$ ($x, y > 0$).

Vì $abc = 1$ nên $\sqrt{\frac{ab}{bc^2 + 1}} = \sqrt{\frac{ab}{bc^2 + abc}} = \frac{1}{\sqrt{c}}\sqrt{\frac{a}{c + a}}$. Đặt vế trái là $P$, ta có:
$$P = \frac{1}{\sqrt{c}}\sqrt{\frac{a}{c + a}} + \frac{1}{\sqrt{a}}\sqrt{\frac{b}{a + b}} + \frac{1}{\sqrt{b}}\sqrt{\frac{c}{b + c}}.$$

Theo BĐT Bunyakovsky:
$$P^2 \le \left(\frac{1}{c} + \frac{1}{a} + \frac{1}{b}\right)\left(\frac{a}{c + a} + \frac{b}{a + b} + \frac{c}{b + c}\right).$$

Lại có:
$$\left(\frac{1}{c} + \frac{1}{a} + \frac{1}{b}\right)\frac{a}{c + a} \le \frac{a + c}{ca} \cdot \frac{a}{c + a} + \frac{a}{4b}\left(\frac{1}{c} + \frac{1}{a}\right) = \frac{1}{c} + \frac{1}{4b} + \frac{a}{4bc} = ab + \frac{ca}{4} + \frac{a^2}{4}.$$

Thiết lập hai bất đẳng thức tương tự rồi cộng lại:
$$P^2 \le \frac{5}{4}(ab + bc + ca) + \frac{1}{4}(a^2 + b^2 + c^2) = \frac{1}{2}(a + b + c)^2 - \frac{1}{8}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] \le \frac{(a + b + c)^2}{2}.$$

Do đó $P \le \frac{a + b + c}{\sqrt{2}}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. *(Nguyễn Minh Đức).*

## Bài T7/513
*Giải hệ phương trình trên tập số thực:*
$$\begin{cases} x \notin (-\pi; \pi) & (1) \\[4pt] \sin y - \sin x = \dfrac{2xy(\pi + x)}{\pi^2 + x^2} & (2) \\[6pt] y^3 + \pi^3 = x^3 - 3\pi xy & (3) \end{cases} \quad \text{(I)}$$

**Lời giải** *(theo Ngô Quốc Bảo và tác giả Phạm Hải Đăng).* Biến đổi (3):
$$\begin{aligned}
(3) &\Leftrightarrow \left[(y + \pi)^3 - x^3\right] - 3\pi y(y + \pi) + 3\pi xy = 0 \\
&\Leftrightarrow (y + \pi - x)\left[y^2 + \pi^2 + x^2 - y\pi + x\pi + xy\right] = 0 \\
&\Leftrightarrow \left[\begin{aligned} &y + \pi - x = 0 \quad (3') \\ &y^2 + \pi^2 + x^2 - y\pi + x\pi + xy = 0 \quad (3'') \end{aligned}\right..
\end{aligned}$$

- Với $(3'') \Leftrightarrow \left(x + \frac{y + \pi}{2}\right)^2 + \frac{3}{4}(y - \pi)^2 = 0 \Leftrightarrow x = -\pi,\; y = \pi$. Thử lại thấy $(-\pi; \pi)$ thỏa mãn (1) và (2).
- Với $(3')$: $y = x - \pi$. Thay vào (2):
  $$\text{VT}(2) = \sin(x - \pi) - \sin x = -2\sin x,\quad \text{VP}(2) = \frac{-2x(\pi^2 - x^2)}{\pi^2 + x^2}.$$
  Phương trình (2) trở thành $\sin x - \frac{x(\pi^2 - x^2)}{\pi^2 + x^2} = 0$ (2').

Đặt $f(x) = \sin x - \frac{x(\pi^2 - x^2)}{\pi^2 + x^2}$. Vì $f(x)$ là hàm lẻ và $x \notin (-\pi; \pi)$, ta chỉ cần xét $x \ge \pi$.

Với $x \ge \pi$, đặt $u = \pi - x \le 0$. Vì $\sin u \ge u$ với mọi $u \le 0$ nên $\sin x = \sin(\pi - x) \ge \pi - x$. Mặt khác, với mọi $x \ge \pi$:
$$\pi - x - \frac{x(\pi^2 - x^2)}{\pi^2 + x^2} = (\pi - x)\left(1 - \frac{x(\pi + x)}{\pi^2 + x^2}\right) = \frac{\pi(\pi - x)^2}{\pi^2 + x^2} \ge 0.$$

Suy ra $f(x) \ge 0$ với mọi $x \ge \pi$. Dấu "$=$" xảy ra $\Leftrightarrow x = \pi$ (khi đó $y = 0$). Do tính lẻ nên $x = -\pi$ (khi đó $y = -2\pi$) cũng là nghiệm.

Vậy hệ (I) có ba nghiệm: $(-\pi; \pi),\; (\pi; 0),\; (-\pi; -2\pi)$. *(Tạ Duy Phượng).*

## Bài T8/513
*Cho đường tròn $(O)$ và điểm $P$ nằm trong $(O)$ ($P \neq O$). Đường thẳng $\Delta$ di động qua $P$ (không qua $O$) cắt $(O)$ tại $E, F$. Tiếp tuyến tại $E, F$ của $(O)$ cắt nhau tại $T$. Gọi $S = TP \cap (O)$ (thuộc đoạn $TP$), $\omega$ là đường tròn qua $S, T$ và tiếp xúc với $(O)$. Chứng minh $\omega$ luôn đi qua một điểm cố định khi $\Delta$ di động.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/09-t8-513.svg' | relative_url }}" alt="Hình vẽ Bài T8/513 — Đường tròn omega tiếp xúc với (O)">
</figure>

Gọi $M$ là trung điểm $EF$, kẻ $ON \perp ST\; (N \in ST)$ và gọi $K = ON \cap EF$. Vì $P$ là trực tâm $\triangle TOK$ nên $OP \perp KT$ (1).

Trong tam giác vuông $OET$ có $OE^2 = \overline{OM} \cdot \overline{OT}$. Mặt khác $\overline{OM} \cdot \overline{OT} = \overline{ON} \cdot \overline{OK}$ và $OE = OS$ nên $OS^2 = \overline{ON} \cdot \overline{OK}$. Suy ra $\triangle SOK$ vuông tại $S$, nên $KS$ tiếp xúc với $(O)$ tại $S$, do đó $KS$ cũng tiếp xúc với $\omega$.

Gọi $H$ là giao điểm thứ hai của $KT$ với $\omega$. Do $KS$ tiếp xúc với $\omega$ nên $KS^2 = \overline{KT} \cdot \overline{KH}$. Mà theo hệ thức lượng trong tam giác vuông $SOK$ có $KS^2 = \overline{KN} \cdot \overline{KO}$, suy ra $\overline{KH} \cdot \overline{KT} = \overline{KN} \cdot \overline{KO}$. Vậy tứ giác $ONHT$ nội tiếp, suy ra $\widehat{OHT} = \widehat{ONT} = 90^\circ \Rightarrow OH \perp TK$ (2).

Từ (1) và (2) suy ra $O, P, H$ thẳng hàng. Tứ giác $MPHT$ nội tiếp nên $\overline{OP} \cdot \overline{OH} = \overline{OM} \cdot \overline{OT} = OE^2$ (không đổi), suy ra $H$ cố định. Vậy $\omega$ luôn đi qua điểm cố định $H$. *(Hồ Quang Vinh).*

## Bài T9/513
*Cho các số thực $x, y, z$ sao cho $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức:*
$$S = \frac{1}{4e^{2x} - 2e^x + 1} + \frac{1}{4e^{2y} - 2e^y + 1} + \frac{1}{4e^{2z} - 2e^z + 1}.$$

**Lời giải.** Đặt $a = e^x,\; b = e^y,\; c = e^z$ ($a, b, c > 0$) thì $abc = e^{x+y+z} = 1$. Khi đó:
$$S = \frac{\frac{1}{a^2}}{4 - \frac{2}{a} + \frac{1}{a^2}} + \frac{\frac{1}{b^2}}{4 - \frac{2}{b} + \frac{1}{b^2}} + \frac{\frac{1}{c^2}}{4 - \frac{2}{c} + \frac{1}{c^2}}.$$

Theo BĐT Schwarz:
$$S \ge \frac{\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2}{12 - 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}} \quad (1).$$

Theo BĐT Cauchy: $\left(a + \frac{1}{a}\right) + \left(b + \frac{1}{b}\right) + \left(c + \frac{1}{c}\right) \ge 6$. Vì $abc = 1$ nên $a = \frac{1}{bc},\; b = \frac{1}{ac},\; c = \frac{1}{ab}$, suy ra:
$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} + \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge 6 \Leftrightarrow \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 \ge 12 - 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}.$$

Do mẫu số bằng $\left(\frac{1}{a} - 1\right)^2 + \left(\frac{1}{b} - 1\right)^2 + \left(\frac{1}{c} - 1\right)^2 + 9 > 0$, kết hợp với (1) suy ra $S \ge 1$. Đẳng thức xảy ra khi $a = b = c = 1 \Leftrightarrow x = y = z = 0$. Vậy $\min S = 1$.

*Nhận xét:* Có thể chứng minh bằng phương pháp tiếp tuyến với hàm $f(t) = \frac{1}{4t^2 - 2t + 1} + \frac{2}{3}\ln t \ge \frac{1}{3}$ ($t > 0$). *(Phạm Thị Bạch Ngọc).*

## Bài T10/513
*Cho ba dãy số $(a_n), (b_n), (c_n)$ xác định bởi $a_0 = 2,\; b_0 = 9,\; c_0 = 2020$ và:*
$$\begin{cases} a_n = -\frac{1}{4}a_{n-1} + \frac{1}{2}b_{n-1} + \frac{1}{2}c_{n-1} \\ b_n = \frac{1}{2}a_{n-1} - \frac{1}{4}b_{n-1} + \frac{1}{2}c_{n-1} \\ c_n = \frac{1}{2}a_{n-1} + \frac{1}{2}b_{n-1} - \frac{1}{4}c_{n-1} \end{cases},\quad \forall n \ge 1 \quad (1).$$
*Tìm $\lim a_n,\; \lim b_n,\; \lim c_n$ và tổng quát hóa bài toán.*

**Lời giải.**

- **Cách 1:** Xét $d_n = a_n^2 + b_n^2 + c_n^2$. Tính trực tiếp (nhờ các hệ số hoán vị vòng quanh có $\left(-\frac{1}{4}\right)^2 + \left(\frac{1}{2}\right)^2 + \left(\frac{1}{2}\right)^2 = \frac{9}{16}$ và tích chéo triệt tiêu):
  $$d_n = \frac{9}{16}(a_{n-1}^2 + b_{n-1}^2 + c_{n-1}^2) \Rightarrow d_n = \left(\frac{9}{16}\right)^n (2^2 + 9^2 + 2020^2).$$
  Vì $\lim \left(\frac{9}{16}\right)^n = 0$ nên $\lim d_n = 0$, suy ra $\lim a_n = \lim b_n = \lim c_n = 0$.
- **Cách 2:** Cộng ba phương trình được $a_n + b_n + c_n = \frac{3}{4}(a_{n-1} + b_{n-1} + c_{n-1}) = \left(\frac{3}{4}\right)^n \cdot 2031$. Từ đó:
  $$a_n = -\frac{3}{4}a_{n-1} + \frac{1}{2}\left(\frac{3}{4}\right)^{n-1} \cdot 2031.$$
  Đặt $g_n = a_n - 677 \cdot \left(\frac{3}{4}\right)^n$ thì $g_n = \left(-\frac{3}{4}\right)^n g_0$. Suy ra:
  $$a_n = -675\left(-\frac{3}{4}\right)^n + 677\left(\frac{3}{4}\right)^n,\quad b_n = -675\left(-\frac{3}{4}\right)^n + 677\left(\frac{3}{4}\right)^n,\quad c_n = 1343\left(-\frac{3}{4}\right)^n + 677\left(\frac{3}{4}\right)^n.$$
  Do đó $\lim a_n = \lim b_n = \lim c_n = 0$.

**Tổng quát hóa:** Cho $a_0, b_0, c_0$ và $\alpha, \beta, \gamma$; xét $a_n = -\alpha a_{n-1} + \beta b_{n-1} + \gamma c_{n-1}$ và hai phương trình hoán vị vòng quanh. Để áp dụng Cách 1 cần $|\alpha + \beta + \gamma| < 1$, $\alpha\beta + \beta\gamma + \gamma\alpha = 0$, $\alpha\beta\gamma \neq 0$; để áp dụng Cách 2 cần $\gamma = \beta$. *(Nguyễn Văn Mậu).*

## Bài T11/513
*Cho $h$ là số nguyên dương sao cho $2^h + 1 = p$ là số nguyên tố. Tìm số nguyên dương $k$ nhỏ nhất sao cho $2^k - 1$ chia hết cho $p$.*

**Lời giải** *(theo Nguyễn Trúc Như Bình, Đồng Tháp).* Ta có $2^h \equiv -1 \pmod p \Rightarrow 2^{2h} \equiv 1 \pmod p$ (1).

Số dương $k$ nhỏ nhất chính là cấp của $2$ modulo $p$: $k = \operatorname{ord}_p 2$. Từ (1) suy ra $k \mid 2h$.

- Nếu $k \le h$ thì $2^k - 1 < 2^h + 1 = p$ (loại). Vậy $k > h$.
- Nếu $k$ lẻ thì $k \mid 2h \Rightarrow k \mid h \Rightarrow 2^h \equiv 1 \pmod p \Rightarrow p = 2$ (loại).

Vậy $k$ chẵn. Đặt $k = 2t$ với $t \mid h$. Ta có $2^k - 1 = (2^t - 1)(2^t + 1) \;\vdots\; p$. Vì $p$ nguyên tố và $2^t - 1 < 2^h + 1 = p$ nên $2^t + 1 \;\vdots\; p \Rightarrow 2^t + 1 \ge p$. Mà $2^t + 1 \le 2^h + 1 = p$, suy ra $t = h$. Vậy $k = 2h$. *(Đặng Hùng Thắng).*

## Bài T12/513
*$(D)$ và $(O)$ là hai đường tròn tiếp xúc với nhau tại $X$ (nếu tiếp xúc trong thì $(D)$ nằm trong $(O)$). $A \in (D)$ khác $X$ sao cho tiếp tuyến với $(D)$ tại $A$ cắt $(O)$ tại hai điểm phân biệt hoặc trùng nhau; $B$ là một trong các giao điểm đó. Chứng minh trục đẳng phương của $(O)$ và $(B, BA)$ là một tiếp tuyến của $(D)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/09-t12-513.svg' | relative_url }}" alt="Hình vẽ Bài T12/513 — Trục đẳng phương Delta tiếp xúc với (D)">
</figure>

Gọi $P$ là giao điểm thứ hai của $XB$ và $(D)$; $Q$ là giao điểm thứ hai của $AP$ và $(B, BA)$; $\Delta$ là tiếp tuyến với $(D)$ tại $P$.

Vì $(O)$ và $(D)$ tiếp xúc tại $X$ nên $OB \parallel DP$. Do $\Delta$ tiếp xúc $(D)$ tại $P$ nên $\Delta$ qua $P$ và $\Delta \perp DP$, suy ra $\Delta \perp OB$ (1).

Vì $BQ = BA$ và $BA$ tiếp xúc với $(D)$ tại $A$ nên sử dụng góc định hướng:
$$(QA, QB) \equiv (AB, AQ) \equiv (AB, AP) \equiv (XA, XP) \equiv (XA, XB) \pmod \pi.$$

Do đó $A, X, B, Q$ cùng thuộc một đường tròn. Suy ra:
$$\mathcal{P}_{P/(O)} = \overline{PX} \cdot \overline{PB} = \overline{PA} \cdot \overline{PQ} = \mathcal{P}_{P/(B, BA)} \quad (2).$$

Từ (1) và (2) suy ra $\Delta$ là trục đẳng phương của $(O)$ và $(B, BA)$ (đpcm). *(Nguyễn Minh Hà).*

## Bài L1/513
*Hai điểm $A, B$ nằm trên cùng một đường thẳng đi qua nguồn âm $S$ và ở cùng một phía so với nguồn âm (đẳng hướng, môi trường không hấp thụ). Biết $L_A = 50\text{ dB},\; L_B = 30\text{ dB}$. Điểm $C$ thuộc đoạn $AB$ thỏa mãn $CB = 2CA$. Tính $L_C$.*

**Lời giải.** Ta có:
$$L_A - L_B = 10\lg\frac{I_A}{I_B} = 10\lg\left(\frac{SB}{SA}\right)^2 = 20 \Rightarrow SB = 10SA.$$

Vì $C$ nằm trên đoạn $AB$ và $CB = 2CA$ nên $SC = 4SA$. Lại có:
$$L_A - L_C = 10\lg\frac{I_A}{I_C} = 10\lg\left(\frac{SC}{SA}\right)^2 = 10\lg 16 \approx 12\text{ dB}.$$

Do vậy $L_C = L_A - 12 = 38\text{ dB}$. *(Nguyễn Xuân Quang).*

## Bài L2/513
*Trong thí nghiệm giao thoa ánh sáng với khe Y-âng, $a = 2\text{ mm},\; D = 2\text{ m}$. Chiếu ánh sáng trắng có bước sóng $\lambda \in [0{,}39\;\mu\text{m};\; 0{,}76\;\mu\text{m}]$. Khoảng cách gần nhất từ nơi có hai vân màu đơn sắc khác nhau trùng nhau đến vân sáng trung tâm là bao nhiêu?*

**Lời giải.** Vị trí đầu tiên, gần vân trung tâm nhất có hai vân sáng trùng nhau là vị trí vân sáng bậc $(k + 1)$ của bức xạ tím ($\lambda_t = 0{,}39\;\mu\text{m}$) trùng với vân sáng bậc $k$ của bức xạ $\lambda$:
$$(k + 1)\lambda_t = k\lambda \Rightarrow \lambda = \frac{k + 1}{k}\lambda_t \quad (\text{với } k \text{ nhỏ nhất}).$$

Điều kiện $0{,}39\;\mu\text{m} \le \lambda = \frac{k + 1}{k}\lambda_t \le 0{,}76\;\mu\text{m} \Rightarrow k \ge 1{,}05 \Rightarrow k_{\min} = 2$.

Vị trí trùng gần vân trung tâm nhất:
$$x_{\min} = (2 + 1)\frac{\lambda_t D}{a} = \frac{3 \cdot 0{,}39 \cdot 10^{-6} \cdot 2}{2 \cdot 10^{-3}} = 1{,}17 \cdot 10^{-3}\text{ m} = 1{,}17\text{ mm}.$$
*(Đinh Thị Thái Quỳnh).*
