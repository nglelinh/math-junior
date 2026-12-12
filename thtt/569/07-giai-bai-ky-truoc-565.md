---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 565 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-565"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 569
month: 11
year: 2024
magazine_pages: "20–28"
pages: "20–28"
lang: vi
permalink: /thtt/569/giai-bai-ky-truoc-565/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/565

*Tìm số tự nhiên có ba chữ số sao cho bình phương chữ số hàng đơn vị bằng số có hai chữ số gồm hàng trăm và hàng chục, còn tích số mới đó với chữ số hàng đơn vị bằng số có hai chữ số gồm hàng chục và hàng đơn vị.*

*Lời giải (Nguyễn Việt Hải).* Gọi số cần tìm là $n = \overline{abc}$. Theo giả thiết: $c^2 = \overline{ab}$ $(1)$ và $\overline{ab}\cdot c = \overline{bc}$ $(2)$.
Từ $(1)$ suy ra $c^2 = \overline{ab} > 9 \Rightarrow c > 3$.
Từ $(1), (2)$ có $125 > \overline{bc} = \overline{ab}\cdot c = c^3 \Rightarrow c < 5$. Do đó $c = 4$.
Suy ra $\overline{ab} = c^2 = 16 \Rightarrow n = 164$. Thử lại: $16\cdot 4 = 64 = \overline{bc}$ (đúng). Vậy $n = 164$.

## Bài T2/565

*Cho $a, b \in \mathbb{R}$ thỏa mãn $a^3 + b^3 = 3191$ và $(a + b)(a + 1)(b + 1) = 2023$. Tính $S = a + b$.*

*Lời giải (Phạm Thị Bạch Ngọc).* Đặt $P = ab$. Ta có:
$$a^3 + b^3 = S^3 - 3SP = 3191 \quad (1),$$
$$(a + b)(a + 1)(b + 1) = S(P + S + 1) = S^2 + SP + S = 2023 \Rightarrow 3S^2 + 3SP + 3S + 1 = 6070 \quad (2).$$
Cộng $(1)$ và $(2)$: $S^3 + 3S^2 + 3S + 1 = 9261 \Leftrightarrow (S + 1)^3 = 21^3 \Rightarrow S + 1 = 21 \Rightarrow S = 20$.

## Bài T3/565

*Tìm các nghiệm tự nhiên của phương trình $x^2(x^3 + 2xy^3 + 68x - 4y) = 8y^4 + 272y + 1817$.*

*Lời giải (Nguyễn Anh Dũng).* Viết lại phương trình dưới dạng tích:
$$(x^5 - 4x^2y) + (2x^3y^3 - 8y^4) + (68x^3 - 272y) = 1817 \Leftrightarrow (x^3 - 4y)(x^2 + 2y^3 + 68) = 1817 \quad (1).$$
Vì $1817 = 23\cdot 79 = 1\cdot 1817$ lẻ nên $x$ lẻ; đồng thời $x^2 + 2y^3 + 68 > 68$ nên chỉ có hai trường hợp:
- **TH1:** $\begin{cases} x^2 + 2y^3 + 68 = 79 \\ x^3 - 4y = 23. \end{cases}$ Từ phương trình đầu: $2y^3 = 11 - x^2 \le 11 \Rightarrow y \in \{0, 1\}$. Với $y = 0 \Rightarrow x^3 = 23$ (loại); với $y = 1 \Rightarrow x^3 = 27 \Rightarrow x = 3$ (thỏa mãn).
- **TH2:** $\begin{cases} x^2 + 2y^3 + 68 = 1817 \\ x^3 - 4y = 1. \end{cases}$ Nếu $x \ge 5 \Rightarrow 4y = x^3 - 1 \ge 124 \Rightarrow y > 30 \Rightarrow x^2 + 2y^3 + 68 > 1817$ (loại). Với $x \in \{1, 3\}$ lần lượt cho $y = 0$ (loại) và $4y = 26$ (loại).

Vậy nghiệm duy nhất là $(x; y) = (3; 1)$.

## Bài T4/565

*Cho $\triangle ABC$ vuông tại $A$ có $AC = 2AB$, đường cao $AH$. Trên $BC$ lấy $D$ sao cho $BD = BA$. Tính tỉ số $\dfrac{DH}{AH}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/565">
  <figcaption>Hình vẽ Bài T4/565.</figcaption>
</figure>

*Lời giải (Nguyễn Thanh Hồng).* Đặt $AB = a \Rightarrow AC = 2a,\ BC = a\sqrt{5}$. Ta có:
$$AH = \frac{AB\cdot AC}{BC} = \frac{2a\sqrt{5}}{5}, \qquad BH = \frac{AB^2}{BC} = \frac{a\sqrt{5}}{5}.$$
Suy ra $DH = BD - BH = a - \dfrac{a\sqrt{5}}{5} = \dfrac{a(5 - \sqrt{5})}{5}$, nên $\dfrac{DH}{AH} = \dfrac{5 - \sqrt{5}}{2\sqrt{5}} = \dfrac{\sqrt{5} - 1}{2}$.

## Bài T5/565

*Cho $a, b, c > 0$ thỏa mãn $abc = 2$. Tìm GTNN của $P = \dfrac{a^5}{\sqrt{b + c}} + \dfrac{b^5}{\sqrt{c + a}} + \dfrac{c^5}{\sqrt{a + b}}$.*

*Lời giải (Như Hoàng).* Theo bất đẳng thức Cauchy–Schwarz:
$$P = \frac{a^6}{a\sqrt{b + c}} + \frac{b^6}{b\sqrt{c + a}} + \frac{c^6}{c\sqrt{a + b}} \ge \frac{(a^3 + b^3 + c^3)^2}{a\sqrt{b + c} + b\sqrt{c + a} + c\sqrt{a + b}} \quad (1).$$
- **Cách 1:** Do $a^3 + b^3 \ge ab(a + b)$ nên $a^3 + b^3 + 2c^3 \ge ab(a + b) + 2c^3 \ge 2\sqrt{2abc^3(a + b)} = 4c\sqrt{a + b}$. Cộng ba bất đẳng thức tương tự được $a^3 + b^3 + c^3 \ge \sum_{\text{cyc}} a\sqrt{b + c}$. Thay vào $(1)$: $P \ge a^3 + b^3 + c^3 \ge 3abc = 6$.
- **Cách 2 (Nguyễn Chánh Thiện):** Áp dụng Chebyshev $3(a^3 + b^3 + c^3) \ge (a + b + c)(a^2 + b^2 + c^2)$ và Cauchy–Schwarz ở mẫu: $\sum a\sqrt{b+c} \le \sqrt{2(a+b+c)(a^2+b^2+c^2)} \le \sqrt{6(a^3+b^3+c^3)}$, suy ra $P \ge \dfrac{1}{\sqrt{6}}(a^3 + b^3 + c^3)^{3/2} \ge \dfrac{1}{\sqrt{6}}(3abc)^{3/2} = 6$.

Dấu bằng tại $a = b = c = \sqrt[3]{2}$. Vậy $\min P = 6$.

## Bài T6/565

*Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Tìm GTNN của*
$$P = 6\left[\frac{1}{a^2(b + c)} + \frac{1}{b^2(c + a)} + \frac{1}{c^2(a + b)}\right] - 5(a^2 + b^2 + c^2).$$

*Lời giải (Hoàng Ngọc Minh, dựa theo bài của Huỳnh Trần Gia Huy).* Theo AM–GM:
$$\frac{1}{a^2(b + c)} + \frac{b + c}{4} \ge \frac{1}{a},$$
cộng ba bất đẳng thức tương tự với $a + b + c = 3$ suy ra:
$$P \ge 6\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} - \frac{3}{2}\right) - 5(a^2 + b^2 + c^2) = F(a, b, c).$$
Giả sử $a \ge b \ge c \Rightarrow a \ge 1,\ b + c \le 2$. Khi đó:
$$F(a, b, c) - F\!\left(a, \frac{b + c}{2}, \frac{b + c}{2}\right) = (b - c)^2\left[\frac{6}{bc(b + c)} - \frac{5}{2}\right] \ge 0$$
vì $bc(b + c) \le 2bc \le \dfrac{1}{2}(b + c)^2 \le 2$. Hơn nữa:
$$F\!\left(a, \frac{3 - a}{2}, \frac{3 - a}{2}\right) = \frac{3(a - 1)^2\left[5\left(a - \dfrac{3}{2}\right)^2 + \dfrac{3}{4}\right]}{2a(3 - a)} - 6 \ge -6.$$
Dấu bằng khi $a = b = c = 1$. Vậy $\min P = -6$.

## Bài T7/565

*Giải hệ phương trình*
$$\begin{cases} x^4 - y^4 = \dfrac{1562x - 1563y}{4xy} \\ x^4 + 14x^2y^2 + y^4 = \dfrac{1563x + 1562y}{x^2 + y^2}. \end{cases}$$

*Lời giải (Trần Hữu Nam, theo bài của Nguyễn Gia Văn).* Điều kiện $xy \neq 0,\ x \neq \pm y$. Nhân chéo và quy đồng về mẫu $x^2 + y^2$:
$$\begin{cases} 4xy(x^2 - y^2) - \dfrac{1562x - 1563y}{x^2 + y^2} = 0 & (1) \\ x^4 + 14x^2y^2 + y^4 - \dfrac{1563x + 1562y}{x^2 + y^2} = 0 & (2). \end{cases}$$
Lấy $x\cdot(1) + y\cdot(2)$ và $x\cdot(2) - y\cdot(1)$ để khử mẫu $x^2 + y^2$:
$$\begin{cases} y^5 + 5x^4y + 10x^2y^3 - 1562 = 0 & (3) \\ x^5 + 10x^3y^2 + 5xy^4 - 1563 = 0 & (4). \end{cases}$$
Lấy $(3) + (4)$ và $(3) - (4)$ thu được:
$$\begin{cases} (x + y)^5 = 3125 \\ (y - x)^5 = -1 \end{cases} \Leftrightarrow \begin{cases} x + y = 5 \\ y - x = -1 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = 2. \end{cases}$$
Thử lại thỏa mãn. Nghiệm duy nhất là $(x; y) = (3; 2)$.

## Bài T8/565

*Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ vuông tại $A$; $S$ là trung điểm $AA'$. Chứng minh*
$$\text{mp}(SBC) \perp \text{mp}(SB'C') \Leftrightarrow \frac{1}{AB^2} + \frac{1}{AC^2} = \frac{4}{AA'^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/565">
  <figcaption>Hình vẽ Bài T8/565.</figcaption>
</figure>

*Lời giải (Hồ Quang Vinh).* Gọi $AD, A'D'$ là đường cao của $\triangle ABC, \triangle A'B'C'$. Khi đó $DD' \parallel AA',\ DD' = AA',\ SD = SD'$, và $BC \perp (ADD'A') \Rightarrow SD \perp BC,\ SD' \perp B'C'$.
Giao tuyến $\Delta$ của $(SBC)$ và $(SB'C')$ đi qua $S$ và song song $BC, B'C'$, nên góc giữa hai mặt phẳng là góc giữa $SD$ và $SD'$. Do đó:
$$\begin{aligned}
(SBC) \perp (SB'C') &\Leftrightarrow SD \perp SD' \Leftrightarrow SD^2 + SD'^2 = DD'^2 \Leftrightarrow 2(SA^2 + AD^2) = AA'^2 \\
&\Leftrightarrow 2\left(\frac{1}{4}AA'^2 + AD^2\right) = AA'^2 \Leftrightarrow 4AD^2 = AA'^2 \Leftrightarrow \frac{1}{AD^2} = \frac{4}{AA'^2} \Leftrightarrow \frac{1}{AB^2} + \frac{1}{AC^2} = \frac{4}{AA'^2}.
\end{aligned}$$

## Bài T9/565

*Cho $a, b, c$ là độ dài ba cạnh tam giác. Chứng minh*
$$a^2b^2c^2 \ge \frac{(a + b - c)(b + c - a)(c + a - b)(a + b)(b + c)(c + a)}{8}.$$

*Lời giải (Nguyễn Tiến Lâm).* Trình bày 3 cách:
- **Cách 1 (Đổi biến Ravi):** Đặt $x = a + b - c,\ y = b + c - a,\ z = c + a - b > 0$, bất đẳng thức thành $(x+y)^2(y+z)^2(z+x)^2 \ge xyz(x+y+2z)(y+z+2x)(z+x+2y)$. Dùng AM–GM cho vế phải: $\text{VP} \le \dfrac{64}{27}xyz(x+y+z)^3 \le \dfrac{64}{81}(x+y+z)^2(xy+yz+zx)^2 \le (x+y)^2(y+z)^2(z+x)^2$ (nhờ bổ đề $(x+y)(y+z)(z+x) \ge \dfrac{8}{9}(x+y+z)(xy+yz+zx)$).
- **Cách 2 (Heron & bán kính ngoại tiếp $R$):** Do $a^2b^2c^2 = R^2(a+b+c)(a+b-c)(b+c-a)(c+a-b)$, ta chỉ cần chứng minh $8R^2(a+b+c) \ge (a+b)(b+c)(c+a)$. Điều này suy ra từ $9R^2 \ge a^2+b^2+c^2 \ge \dfrac{1}{3}(a+b+c)^2$ và $(a+b)(b+c)(c+a) \le \dfrac{8}{27}(a+b+c)^3$.
- **Cách 3 (Đại số trực tiếp):** Từ $(a - b)^2[(a + b)^2 - c^2] \ge 0$ viết $(a - b)^2 = (a + b)^2 - 4ab$ để suy ra $4abc^2 \ge (a + b)^2(c - a + b)(c + a - b)$. Nhân ba bất đẳng thức tương tự rồi khai căn.

## Bài T10/565

*Tìm tất cả các số nguyên tố $p$ sao cho $p \mid (1^{p-1} + 2^{p-1} + \cdots + 2012^{p-1})$.*

*Lời giải (Đặng Hùng Thắng, theo bài của Huỳnh Trần Gia Huy).* Theo định lí Fermat bé, số hạng $k^{p-1} \equiv 1 \pmod{p}$ nếu $p \nmid k$ và $\equiv 0 \pmod{p}$ nếu $p \mid k$. Vậy:
$$1^{p-1} + 2^{p-1} + \cdots + 2012^{p-1} \equiv 2012 - \left\lfloor \frac{2012}{p} \right\rfloor \equiv 0 \pmod{p} \Leftrightarrow \left\lfloor \frac{2012}{p} \right\rfloor \equiv 2012 \pmod{p} \quad (1).$$
Đặt $2012 = kp + r$ ($0 \le r < p$), khi đó $(1) \Leftrightarrow r \equiv k \pmod{p}$.
- Nếu $p > 2012 \Rightarrow k = 0$, vô lí.
- Nếu $p < 2012$ và $k < p \Rightarrow k = r \Rightarrow 2012 = r(p + 1) \le p^2 - 1 \Rightarrow p > 45$ và $(p + 1) \mid 2012 = 4\cdot 503$, chỉ có $p + 1 = 2012 \Rightarrow p = 2011$ (nguyên tố, thỏa mãn).
- Nếu $k \ge p \Rightarrow p^2 \le 2012 \Rightarrow p \le 44$. Thử trực tiếp các số nguyên tố $p \le 43$ vào $(1)$ được $p \in \{2, 5, 29\}$.

Vậy $p \in \{2, 5, 29, 2011\}$.

## Bài T11/565

*Tồn tại hay không đa thức $P(x)$ bậc $2024$ hệ số thực có $2024$ nghiệm thực phân biệt thỏa mãn $P^3(a) + P^3(b) + P^3(c) \ge 3P(a)P(b)P(c)$ với mọi $a, b, c \in \mathbb{R}$ mà $a + b + c = 0$?*

*Lời giải (Nguyễn Văn Mậu, theo Nguyễn Trí Hậu).* Câu trả lời là **có**. Chọn $2024$ số thực phân biệt $x_1, x_2, \ldots, x_{2024} \in (2; 3)$ và xét $P(x) = \prod_{k=1}^{2024} (x - x_k)$.
Với mọi $a + b + c = 0$, đặt $a = \min\{a, b, c\} \le 0$. Khi đó $P(a) = \prod (a - x_k) > 2^{2024}$. Với mọi $x \in \mathbb{R}$, nếu $x \notin (2; 3)$ thì $P(x) > 0$, còn nếu $x \in (2; 3)$ thì $|P(x)| < 1 \Rightarrow P(x) > -1$.
Do đó $P(a) + P(b) + P(c) > 2^{2024} - 2 > 0$, kéo theo:
$$P^3(a) + P^3(b) + P^3(c) - 3P(a)P(b)P(c) = (P(a) + P(b) + P(c))\left[P^2(a) + P^2(b) + P^2(c) - P(a)P(b) - P(b)P(c) - P(c)P(a)\right] \ge 0.$$

## Bài T12/565

*Cho $\triangle ABC$ nội tiếp $(O)$, phép quay tâm $O$ góc $\alpha$ biến $A, B, C$ thành $D, E, F$. Đường tròn $(D; DA)$ cắt $AC, AB$ tại $A_c, A_b$; tương tự có $B_a, B_c$ và $C_a, C_b$. Chứng minh tâm ngoại tiếp tam giác tạo bởi $A_cA_b, B_aB_c, C_aC_b$ chuyển động trên một đường tròn cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t12-bo-de.svg' | relative_url }}" alt="Minh họa Bổ đề 1 và Bổ đề 4 của Bài T12/565">
  <figcaption>Minh họa Bổ đề 1 (trái) và Bổ đề 4 (phải) cho Bài T12/565.</figcaption>
</figure>

*Lời giải (Nguyễn Minh Hà).* Sử dụng bốn bổ đề:
- **Bổ đề 1:** Hai đường tròn $(O), (O')$ cùng đi qua $A$; hai đường thẳng $m, n$ qua $A$ cắt $(O), (O')$ tại $M, M'$ và $N, N'$; trực tâm $H, H'$ của $\triangle AMN, \triangle AM'N'$. Khi đó $\triangle AOO'$ và $\triangle AHH'$ đồng dạng ngược hướng.
- **Bổ đề 2:** Nếu $\triangle ABC \sim \triangle A'B'C'$ cùng hướng và $A'', B'', C''$ chia $AA', BB', CC'$ cùng tỉ số $k$ thì $\triangle A''B''C''$ đồng dạng cùng hướng với chúng và trực tâm chia đoạn nối hai trực tâm theo tỉ số $k$.
- **Bổ đề 3:** Trong $\triangle ABC$ có tâm ngoại tiếp $O$, trực tâm $H$, trung điểm $K$ của $OH$, điểm đối xứng $L$ của $A$ qua $K$; khi đó $OL$ và $BC$ có cùng trung điểm và $OL \perp BC$.
- **Bổ đề 4:** Cho $\triangle ABC$ trực tâm $H$; các đường thẳng $x, y, z$ qua $A, B, C$ thỏa $(AH, x) \equiv (BH, y) \equiv (CH, z) \pmod{2\pi}$ tạo thành $\triangle MNP$. Khi đó $H$ là tâm ngoại tiếp $\triangle MNP$.

Áp dụng vào bài toán: đặt $X = B_cB_a \cap C_aC_b,\ Y = C_aC_b \cap A_bA_c,\ Z = A_bA_c \cap B_cB_a$. Gọi $H, K, H_a, H_b, H_c$ là trực tâm các tam giác $ABC, DEF, AA_bA_c, BB_cB_a, CC_aC_b$. Áp dụng Bổ đề 1 cho $(O)$ và $(D; DA)$ cho $\triangle AOD \sim \triangle AHH_a$ ngược hướng, suy ra phép quay tâm $H$ góc $\alpha$ biến $H_a, H_b, H_c$ thành $A, B, C$. Tiếp tục dùng Bổ đề 2 và Bổ đề 3 cho trung điểm $D'', E'', F''$ (thuộc $YZ, ZX, XY$ và $DD', EE', FF'$ vuông góc $YZ, ZX, XY$), ta thu được $(D''K, YZ) \equiv (E''K, ZX) \equiv (F''K, XY) \pmod{\pi}$. Theo Bổ đề 4, $K$ chính là tâm ngoại tiếp $\triangle XYZ$. Vì phép quay tâm $O$ góc $\alpha$ biến $H$ thành $K$, nên $K$ luôn chuyển động trên đường tròn cố định $(O; OH)$.

## Bài L1/565

*Một điện tích điểm đứng yên tại $O$ có điện tích biến thiên $q = 10^{-4}\cos 10^5 t\text{ (C)}$. a) Tính cường độ điện trường tại $M$ cách $O$ khoảng $r = 30\text{ km}$. b) Mọi điểm trong không gian có từ trường biến thiên không?*

*Lời giải (Nguyễn Xuân Quang).*
a) $E_M = k\dfrac{q}{r^2} = 9\cdot 10^9\cdot\dfrac{10^{-4}\cos 10^5 t}{9\cdot 10^8} = 10^{-3}\cos 10^5 t\text{ (V/m)}$.
b) Theo thuyết Maxwell, vì mọi điểm đều có điện trường biến thiên điều hòa theo thời gian nên mọi nơi trong không gian đều xuất hiện từ trường xoáy biến thiên.

## Bài L2/565

*Truyền tải công suất $P = 1{,}2\text{ MW}$ dưới điện áp $U = 6\text{ kV}$, điện trở dây $R = 4{,}05\ \Omega$, hệ số công suất $\cos\varphi = 0{,}9$, giá điện $1800\text{ đồng/kWh}$. Tính tiền điện hao phí trong $30$ ngày.*

*Lời giải (Đinh Thị Thái Quỳnh).*
Công suất hao phí: $\Delta P = \left(\dfrac{P}{U\cos\varphi}\right)^2 R = \left(\dfrac{1{,}2\cdot 10^6}{6\cdot 10^3\cdot 0{,}9}\right)^2\cdot 4{,}05 = 200\cdot 10^3\text{ W} = 200\text{ kW}$.
Điện năng hao phí trong $30$ ngày: $\Delta A = 200\times 30\times 24 = 144\cdot 10^3\text{ kWh}$.
Tiền điện hao phí: $144\cdot 10^3 \times 1800 = 259{,}2\cdot 10^6\text{ đồng}$.
