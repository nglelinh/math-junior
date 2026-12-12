---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 573 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-573"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 577
month: 7
year: 2025
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/577/giai-bai-ky-truoc-573/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/573

**Đề bài.** *Tìm các số nguyên dương $$x, y$$ sao cho $$x^2y + x + y$$ chia hết cho $$xy^2 + y + 7$$.*

**Lời giải** *(Nguyễn Việt Hải).* Vì $$xy^2 + y + 7 \mid (x^2y + x + y)$$ nên $$xy^2 + y + 7$$ chia hết

$$y(x^2y + x + y) = x(xy^2 + y + 7) + y^2 - 7x,$$

suy ra $$xy^2 + y + 7 \mid (y^2 - 7x)$$ (*). Xét ba trường hợp:
- Nếu $$y^2 - 7x = 0$$: vì $$7$$ nguyên tố nên $$7 \mid y$$, đặt $$y = 7t$$ ($$t \in \mathbb{Z}^+$$) thì $$x = 7t^2$$.
- Nếu $$y^2 - 7x > 0$$: từ (*) có $$y^2 - 7x \ge xy^2 + y + 7 \Leftrightarrow y^2(x-1) + y + 7x + 7 \le 0$$, vô lý vì $$x, y \ge 1$$.
- Nếu $$y^2 - 7x < 0$$: có $$7x - y^2 \ge xy^2 + y + 7 \Leftrightarrow x(y^2 - 7) + y^2 + y + 7 \le 0$$, buộc $$y^2 < 7 \Rightarrow y \in \{1, 2\}$$.
  - Với $$y = 1$$: $$(x + 8) \mid (7x - 1) \Rightarrow (x + 8) \mid 57$$. Do $$x + 8 \ge 9$$ nên $$x + 8 \in \{19, 57\} \Rightarrow x \in \{11, 49\}$$.
  - Với $$y = 2$$: $$(4x + 9) \mid (7x - 4) \Rightarrow (4x + 9) \mid 79 \Rightarrow 4x + 9 = 79$$, vô nghiệm nguyên.

**Đáp số:** $$(11; 1)$$, $$(49; 1)$$ và $$(7t^2; 7t)$$ với $$t \in \mathbb{Z}^+$$. *(Giải đúng: Trần Văn Phụng, 6C, THCS Nguyễn Kim Vang, Quảng Ngãi).*

## Bài T2/573

**Đề bài.** *Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$. Gọi $$D, E, F$$ lần lượt là trung điểm của $$BC, AB, AH$$. Trên tia đối của tia $$DA$$ lấy điểm $$M$$ sao cho $$DM = DA$$. Gọi $$K$$ là trung điểm của $$MH$$; $$KE$$ cắt $$BC, BF$$ lần lượt tại $$G$$ và $$N$$. Biết $$\widehat{GHN} = 20^\circ$$, tính $$\widehat{NGF}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art06-fig01.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/573">
</figure>

**Lời giải** *(Trần Thị Kim Thanh).* Gọi $$I, J$$ lần lượt là trung điểm của $$HC$$ và $$GF$$. Ta có $$FI \parallel AC \Rightarrow FI \perp AB$$, suy ra $$F$$ là trực tâm tam giác $$ABI$$, nên $$BF \perp AI$$.

Lại có $$ABMC$$ là hình chữ nhật nên $$MC = AB$$, suy ra $$KI = \dfrac{MC}{2} = AE$$ và $$KI \parallel AE$$. Vậy $$KE \parallel AI$$, suy ra $$KI \perp IF$$ và $$KE \perp BF$$ tại $$N$$. Do đó các tam giác $$NJF, NJG, GJH, HJF$$ đều cân tại $$J$$ (vì $$N, H$$ thuộc đường tròn đường kính $$GF$$). Đặt $$\widehat{JFN} = a$$, $$\widehat{JFH} = b$$, $$\widehat{JNH} = c$$, ta có $$\widehat{NJG} = 2a$$, $$\widehat{GJH} = 2b$$ và trong $$\triangle NJH$$ cân tại $$J$$:

$$2a + 2b + 2c = 180^\circ \Leftrightarrow a + b + c = 90^\circ.$$

Suy ra $$\widehat{GHN} = a = 20^\circ = \widehat{JFN}$$, nên $$\widehat{NGF} = 90^\circ - \widehat{JFN} = 70^\circ$$.

## Bài T3/573

**Đề bài.** *Cho ba số dương $$a, b, c$$ thỏa mãn $$a + b + c = 2025$$ và $$a^2 + b^2 + c^2 = 2023(a + b + c)$$. Tính giá trị biểu thức*

$$K = a\sqrt{\frac{(2025+b^2)(2025+c^2)}{2025+a^2}} + b\sqrt{\frac{(2025+c^2)(2025+a^2)}{2025+b^2}} + c\sqrt{\frac{(2025+a^2)(2025+b^2)}{2025+c^2}}.$$

**Lời giải** *(Phạm Thị Bạch Ngọc).* Ta có

$$2(ab + bc + ca) = (a+b+c)^2 - (a^2+b^2+c^2) = 2025^2 - 2023 \cdot 2025 = 2 \cdot 2025 \Rightarrow ab + bc + ca = 2025.$$

Do đó $$2025 + a^2 = (a+b)(a+c)$$, $$2025 + b^2 = (b+c)(b+a)$$, $$2025 + c^2 = (c+a)(c+b)$$. Thay vào $$K$$:

$$K = a(b+c) + b(a+c) + c(a+b) = 2(ab + bc + ca) = 4050.$$

*(Nhiều bạn đọc ở Hưng Yên, Hà Nội, Nghệ An, Hà Tĩnh, Vĩnh Phúc, Phú Thọ, Hà Nam và Cộng hòa Áo gửi lời giải đúng).*

## Bài T4/573

**Đề bài.** *Cho tam giác $$ABC$$ có $$\widehat{B} = 60^\circ$$ và $$\widehat{C} = 10^\circ$$. Điểm $$D$$ thuộc cạnh $$AC$$ sao cho $$\widehat{ABD} = 20^\circ$$. Chứng minh $$\dfrac{1}{BA} = \dfrac{1}{BD} + \dfrac{1}{BC}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art06-fig02.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/573">
</figure>

**Lời giải** *(Nguyễn Thanh Hồng, theo ý tưởng của Hoàng Văn Duy — Nghệ An).* Kẻ phân giác trong $$BE$$ của $$\widehat{ABD}$$ ($$E \in AC$$), gọi $$F$$ là giao điểm của $$BE$$ với đường tròn ngoại tiếp tam giác $$ABD$$. Theo tính chất đường phân giác, $$\dfrac{EA}{ED} = \dfrac{BA}{BD}$$ (1). Vì $$BF$$ là phân giác $$\widehat{ABD}$$ nên $$FA = FD$$ (2).

Ta có $$\widehat{FED} = \widehat{EBC} + \widehat{ECB} = 50^\circ + 10^\circ = 60^\circ = \widehat{ABC}$$ và $$\widehat{FDE} = \widehat{FBD} = 10^\circ = \widehat{BCA}$$. Suy ra $$\triangle FED \sim \triangle ABC$$, nên $$\dfrac{EF}{ED} = \dfrac{BA}{BC}$$ (3).

Trên đoạn $$ED$$ lấy $$G$$ sao cho $$EG = EF$$. Vì $$\widehat{FEG} = 60^\circ$$ nên $$\triangle EFG$$ đều, suy ra $$FG = FE$$ (4). Từ (2) và (4) suy ra $$\triangle EFA = \triangle GFD$$ (c.g.c), nên $$AE = GD$$, hay $$AG = ED$$ (5). Từ (1), (3), (5):

$$\frac{AB}{DB} + \frac{AB}{BC} = \frac{EA + EF}{ED} = \frac{AG}{ED} = 1 \Leftrightarrow \frac{1}{BA} = \frac{1}{BD} + \frac{1}{BC}.$$

## Bài T5/573

**Đề bài.** *Giải hệ phương trình*

$$\begin{cases} \dfrac{1}{x+y} + \dfrac{1}{z} = \dfrac{6}{35} \\[6pt] \dfrac{1}{y+z} + \dfrac{1}{x} = \dfrac{2}{9} \\[6pt] \dfrac{1}{z+x} + \dfrac{1}{y} = \dfrac{3}{16}. \end{cases}$$

**Lời giải** *(Nguyễn Anh Dũng).* Điều kiện: $$x, y, z, x+y, y+z, z+x \neq 0$$. Quy đồng rồi lấy nghịch đảo từng phương trình, đặt $$a = \dfrac{yz}{x+y+z}$$, $$b = \dfrac{zx}{x+y+z}$$, $$c = \dfrac{xy}{x+y+z}$$, ta được

$$\begin{cases} a + b = \dfrac{35}{6} \\ b + c = \dfrac{9}{2} \\ c + a = \dfrac{16}{3}. \end{cases}$$

Giải hệ tuyến tính thu được $$a = \dfrac{10}{3}$$, $$b = \dfrac{5}{2}$$, $$c = 2$$. Từ $$\dfrac{a}{b} = \dfrac{y}{x} = \dfrac{4}{3}$$ và $$\dfrac{c}{a} = \dfrac{x}{z} = \dfrac{3}{5}$$ suy ra $$y = \dfrac{4x}{3}$$, $$z = \dfrac{5x}{3}$$. Thế vào phương trình đầu:

$$\frac{3}{7x} + \frac{3}{5x} = \frac{6}{35} \Leftrightarrow \frac{36}{35x} = \frac{6}{35} \Leftrightarrow x = 6.$$

Vậy nghiệm duy nhất của hệ là $$(x, y, z) = (6; 8; 10)$$.

## Bài T6/573

**Đề bài.** *Chứng minh rằng không tồn tại số nguyên dương $$n \ge 2$$ để $$2025^n - 2024^n$$ chia hết cho $$n$$.*

**Lời giải** *(Tạ Duy Phượng, dựa theo Nguyễn Bá Trung Khang và nhiều bạn đọc).* Khai triển theo nhị thức Newton:

$$T = 2025^n - 2024^n = (2024 + 1)^n - 2024^n = \sum_{k=1}^{n-1} C_n^k 2024^{n-k} + 1.$$

*(Lưu ý: với cách khai triển nhị thức, nếu $$p$$ là ước nguyên tố nhỏ nhất của $$n$$ thì $$2025^n \equiv 2024^n \pmod p$$ dẫn đến $$(2025 \cdot 2024^{-1})^n \equiv 1 \pmod p$$; gọi $$d$$ là cấp của $$2025 \cdot 2024^{-1}$$ modulo $$p$$ thì $$d \mid \gcd(n, p-1) = 1$$, suy ra $$2025 \equiv 2024 \pmod p \Rightarrow p \mid 1$$, mâu thuẫn! Một số bạn đọc đã giải chặt chẽ bằng định lý Fermat nhỏ và định lý Bézout).*

## Bài T7/573

**Đề bài.** *Cho $$x, y, z, t > 0$$. Tìm giá trị nhỏ nhất của*

$$A = (x+y+z+t)^2\left[\frac{1}{x(y+z+t)} + \frac{1}{y(z+t+x)} + \frac{1}{z(t+x+y)} + \frac{1}{t(x+y+z)}\right].$$

**Lời giải** *(Hoàng Ngọc Minh, theo Huỳnh Nguyễn Lê Minh — Lâm Đồng).* Áp dụng bất đẳng thức AM–GM:

$$\frac{1}{x(y+z+t)} + \frac{1}{y(z+t+x)} + \frac{1}{z(t+x+y)} + \frac{1}{t(x+y+z)} \ge \frac{4}{PQ},$$

với $$P = \sqrt[4]{xyzt} \le \dfrac{x+y+z+t}{4}$$ và $$Q = \sqrt[4]{(y+z+t)(z+t+x)(t+x+y)(x+y+z)} \le \dfrac{3(x+y+z+t)}{4}$$. Suy ra $$PQ \le \dfrac{3(x+y+z+t)^2}{16}$$, do đó $$A \ge \dfrac{64}{3}$$. Đẳng thức xảy ra khi $$x = y = z = t$$.

## Bài T8/573

**Đề bài.** *Cho tam giác đều $$ABC$$ tâm $$O$$, $$AB = 2$$; $$Ax \perp (ABC)$$, $$S$$ thay đổi trên $$Ax$$. Gọi $$N$$ là trung điểm $$BC$$, $$H$$ là trực tâm $$\triangle SBC$$. Tìm giá trị lớn nhất của $$T = OH + HN + NO$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art06-fig03.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/573">
</figure>

**Lời giải** *(Nguyễn Văn Linh, theo Bùi Hoàng Bảo Ngọc — Long An).* Vì $$AB = AC$$ và $$SA \perp (ABC)$$ nên $$SB = SC$$. Ta có $$BC \perp AN$$ và $$BC \perp SA \Rightarrow BC \perp (SAN) \Rightarrow BC \perp OH$$ (1). Tương tự $$CO \perp AB, CO \perp SA \Rightarrow CO \perp SB$$, kết hợp $$CH \perp SB$$ suy ra $$SB \perp (CHO) \Rightarrow SB \perp OH$$ (2). Từ (1) và (2) suy ra $$OH \perp (SBC)$$, nên $$\triangle OHN$$ vuông tại $$H$$. Do đó

$$T = OH + HN + ON \le \sqrt{2(OH^2 + HN^2)} + ON = (\sqrt{2} + 1)ON.$$

Với $$AB = 2$$ ta có $$ON = \dfrac{1}{3}AN = \dfrac{\sqrt{3}}{3}$$, nên $$T \le \dfrac{\sqrt{6} + \sqrt{3}}{3}$$. Đẳng thức khi $$HO = HN \Leftrightarrow \widehat{ANS} = 45^\circ \Leftrightarrow AS = AN = \sqrt{3}$$.

## Bài T9/573

**Đề bài.** *Cho tam giác $$ABC$$ không tù và mỗi góc không nhỏ hơn $$\dfrac{\pi}{4}$$. Chứng minh rằng*

$$\cot A + \cot B + \cot C + 3\cot A\cot B\cot C \le 4(2 - \sqrt{2}).$$

**Lời giải** *(Trần Hữu Nam, theo Huỳnh Trần Gia Huy — Phú Yên).* Đặt $$x = \cot A, y = \cot B, z = \cot C \in [0; 1]$$ với $$xy + yz + zx = 1$$. Cần chứng minh $$x + y + z + 3xyz \le 4(2 - \sqrt{2})$$. Giả sử $$x = \max\{x, y, z\} \in \left[\dfrac{1}{\sqrt{3}}; 1\right]$$. Từ $$1 = x(y+z) + yz \le x(y+z) + \dfrac{(y+z)^2}{4}$$ suy ra $$y + z \ge 2\sqrt{x^2+1} - 2x$$. Do $$1 - 3x^2 \le 0$$:

$$x + y + z + 3xyz = 4x + (y+z)(1 - 3x^2) \le 4x + (2\sqrt{x^2+1} - 2x)(1 - 3x^2).$$

Xét $$f(x) = (3x^2 - 1)(2\sqrt{x^2+1} - 2x) - 4x + 4(2 - \sqrt{2})$$ trên $$\left[\dfrac{1}{\sqrt{3}}; 1\right]$$. Tính đạo hàm:

$$f'(x) = (3x^2 - 1)^2 \cdot \frac{6x^2 - 6 - 6x\sqrt{x^2+1}}{\sqrt{x^2+1}(2x+\sqrt{x^2+1})(12x\sqrt{x^2+1}+15x^2+3)} \le 0$$

vì $$x^2 \le 1$$. Suy ra $$f(x) \ge f(1) = 0$$. Đẳng thức xảy ra khi $$\widehat{A} = \dfrac{\pi}{4}$$, $$\widehat{B} = \widehat{C} = \dfrac{3\pi}{8}$$.

## Bài T10/573

**Đề bài.** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 1$$, $$u_n = u_{n-1} + 2u_{n-2} + \dots + (n-1)u_1$$ ($$n \ge 2$$). Tìm*

$$\lim_{n\to\infty}\frac{u_n\left(1 - \{ 2^{n-2}\sqrt{5}\,u_n \}\right)}{2^{n-1}},$$

*trong đó $$\{x\} = x - [x]$$.*

**Lời giải** *(Đặng Hùng Thắng, theo Nguyễn Chánh Thiện — TP. Hồ Chí Minh).* Với mọi $$n \ge 2$$, lấy $$u_{n+1} - u_n$$ được $$u_{n+1} - u_n = u_n + u_{n-1} + \dots + u_1$$; lấy sai phân thêm một lần nữa thu được $$u_{n+2} - 3u_{n+1} + u_n = 0$$ ($$\forall n \ge 2$$) với $$u_2 = 1, u_3 = 3$$. Giải phương trình đặc trưng:

$$u_n = \frac{\left(\frac{3+\sqrt{5}}{2}\right)^{n-1} - \left(\frac{3-\sqrt{5}}{2}\right)^{n-1}}{\sqrt{5}}, \qquad \forall n \ge 2.$$

Do đó $$2^{n-2}u_n\sqrt{5} = \dfrac{(3+\sqrt{5})^{n-1} + (3-\sqrt{5})^{n-1}}{2} - (3-\sqrt{5})^{n-1}$$. Vì $$\dfrac{(3+\sqrt{5})^{n-1} + (3-\sqrt{5})^{n-1}}{2}$$ là số nguyên và $$0 < (3-\sqrt{5})^{n-1} < 1$$, ta có $$\{ 2^{n-2}u_n\sqrt{5} \} = 1 - (3-\sqrt{5})^{n-1}$$. Từ đó

$$\lim_{n\to\infty}\frac{u_n\left(1 - \{ 2^{n-2}u_n\sqrt{5} \}\right)}{2^{n-1}} = \lim_{n\to\infty} u_n\left(\frac{3-\sqrt{5}}{2}\right)^{n-1} = \lim_{n\to\infty}\frac{1 - \left(\frac{3-\sqrt{5}}{2}\right)^{2n-2}}{\sqrt{5}} = \frac{1}{\sqrt{5}}.$$

## Bài T11/573

**Đề bài.** *Tìm tất cả các hàm số $$f: \mathbb{R} \to \mathbb{R}$$ sao cho $$f^2(x) + 2yf(x) + f(y) = f(y + f(x))$$ với mọi $$x, y \in \mathbb{R}$$.*

**Lời giải** *(Nguyễn Văn Mậu).* Hàm hằng $$f(x) \equiv 0$$ thỏa mãn. Xét trường hợp tồn tại $$x_0$$ sao cho $$f(x_0) = b \neq 0$$. Thay $$x = x_0$$ vào (1):

$$f(y + b) - f(y) = b^2 + 2by \quad (2).$$

Vế phải là hàm bậc nhất nên nhận mọi giá trị thực; do đó mọi $$t \in \mathbb{R}$$ đều biểu diễn được dưới dạng $$t = f(u) - f(v)$$. Thay $$y = -f(x)$$ vào (1) được $$f(-f(x)) = f(0) + [f(x)]^2$$ (3). Thay $$y$$ bởi $$-f(y)$$ vào (1) được $$f^2(x) - 2f(x)f(y) + f(-f(y)) = f(f(x) - f(y))$$ (4). Kết hợp (3) và (4):

$$[f(x) - f(y)]^2 + f(0) = f(f(x) - f(y)), \quad \forall x, y \in \mathbb{R}.$$

Do $$f(x) - f(y)$$ quét toàn bộ $$\mathbb{R}$$, suy ra $$f(t) = t^2 + c$$ với $$c = f(0) \in \mathbb{R}$$. Thử lại thấy thỏa mãn.

**Kết luận:** $$f(x) \equiv 0$$ và $$f(x) = x^2 + c$$ ($$c \in \mathbb{R}$$ tùy ý).

## Bài T12/573

**Đề bài.** *Cho bốn điểm phân biệt $$A, B, C, D$$ theo thứ tự trên đường thẳng $$l$$. Đường tròn $$(P)$$ đi qua $$A, B$$; đường tròn $$(Q)$$ đi qua $$C, D$$. Các tiếp tuyến $$a, b$$ của $$(P)$$ tại $$A, B$$ và $$c, d$$ của $$(Q)$$ tại $$C, D$$ cắt nhau tạo thành $$K = a \cap c$$, $$L = a \cap d$$, $$M = b \cap c$$, $$N = b \cap d$$.*
*a) Chứng minh $$K, L, M, N$$ cùng thuộc một đường tròn $$(R)$$.*
*b) Chứng minh nếu $$AB = CD$$ thì các tiếp tuyến chung ngoài của $$(P)$$ và $$(Q)$$ cắt nhau trên $$(R)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art06-fig04.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/573">
</figure>

**Lời giải** *(Nguyễn Minh Hà).* Sử dụng bổ đề quen thuộc: với hai đường tròn không đồng tâm $$(O_1), (O_2)$$ và $$k \neq 1$$, tập hợp điểm $$M$$ thỏa $$\mathcal{P}_{M/(O_1)} = k\mathcal{P}_{M/(O_2)}$$ là đường tròn $$(O)$$ thuộc chùm đường tròn xác định bởi $$(O_1), (O_2)$$ với $$\overline{OO_1} = k\overline{OO_2}$$.

a) Vì $$KC, KA$$ tiếp xúc $$(Q), (P)$$ nên $$(CK, CA) \equiv \dfrac{1}{2}(\overrightarrow{QC}, \overrightarrow{QD}) \pmod{\pi}$$ và $$(AK, AC) \equiv \dfrac{1}{2}(\overrightarrow{PA}, \overrightarrow{PB}) \pmod{\pi}$$. Theo định lý sin trong $$\triangle KAC$$:

$$\frac{\mathcal{P}_{K/(P)}}{\mathcal{P}_{K/(Q)}} = \frac{KA^2}{KC^2} = \frac{\sin^2\widehat{KCA}}{\sin^2\widehat{KAC}} = \frac{\sin^2\frac{1}{2}\widehat{CQD}}{\sin^2\frac{1}{2}\widehat{APB}} = k.$$

Tương tự, tỉ số phương tích của $$L, M, N$$ đối với $$(P)$$ và $$(Q)$$ đều bằng $$k$$. Theo bổ đề, $$K, L, M, N$$ cùng thuộc một đường tròn $$(R)$$ trong chùm $$((P), (Q))$$.

b) Gọi $$UV$$ là tiếp tuyến chung ngoài của $$(P), (Q)$$ cắt $$PQ$$ tại $$S$$; $$P', Q'$$ là trung điểm $$AB, CD$$. Vì $$AP' = CQ'$$ nên

$$\frac{\mathcal{P}_{S/(P)}}{\mathcal{P}_{S/(Q)}} = \frac{SU^2}{SV^2} = \frac{PU^2}{QV^2} = \frac{PA^2 / AP'^2}{QC^2 / CQ'^2} = \frac{\sin^2\frac{1}{2}\widehat{APB}}{\sin^2\frac{1}{2}\widehat{CQD}} \quad \text{(hay nghịch đảo tương ứng } = k\text{)}.$$

*(Chú ý trong bản in tỉ số hai bình phương sin được đồng nhất với $$k$$, cho suy ra $$S \in (R)$$).*

## Bài L1/573

**Đề bài.** *Hai bình có thể tích $$V_1 = 40\text{ L}$$, $$V_2 = 10\text{ L}$$ thông nhau qua một van chỉ mở khi áp suất bình $$1$$ lớn hơn bình $$2$$ từ $$10^5\text{ Pa}$$ trở lên. Ban đầu bình $$1$$ chứa khí ở $$p_0 = 0{,}9 \cdot 10^5\text{ Pa}$$, $$T_0 = 300\text{ K}$$, bình $$2$$ chân không. Nung nóng đều cả hai bình từ $$T_0$$ lên $$T = 500\text{ K}$$.*
*a) Tới nhiệt độ nào thì van mở?*
*b) Tính áp suất cuối cùng trong mỗi bình.*

**Lời giải** *(Nguyễn Xuân Quang).*
a) Van mở khi áp suất bình $$1$$ đạt $$p_m = 10^5\text{ Pa}$$:

$$T_m = \frac{p_m}{p_0}T_0 = \frac{10^5}{0{,}9 \cdot 10^5} \cdot 300 \approx 333\text{ K}.$$

b) Tại $$T = 500\text{ K}$$, bảo toàn số mol khí và điều kiện chênh áp $$p_1 = p_2 + 10^5\text{ Pa}$$ với $$V_1 = 4V_2$$:

$$\frac{p_0 V_0}{T_0} = \frac{p_1 V_1 + p_2 V_2}{T} \Rightarrow p_1 = 1{,}4 \cdot 10^5\text{ Pa}, \qquad p_2 = 0{,}4 \cdot 10^5\text{ Pa}.$$

## Bài L2/573

**Đề bài.** *Một rađa phát xung sóng điện từ về phía máy bay đang bay thẳng đều về phía rađa và thu sóng phản xạ sau $$\Delta t = 2 \cdot 10^{-4}\text{ s}$$ ($$c = 3 \cdot 10^8\text{ m/s}$$, vận tốc máy bay rất nhỏ so với $$c$$).*
*a) Tính khoảng cách từ máy bay đến rađa lúc sóng phản xạ.*
*b) Đề nghị phương án xác định tốc độ máy bay.*

**Lời giải** *(Đinh Thị Thái Quỳnh).*
a) Khoảng cách từ máy bay đến rađa lúc sóng phản xạ: $$\Delta s = \dfrac{c\Delta t}{2} = \dfrac{3\cdot 10^8 \cdot 2\cdot 10^{-4}}{2} = 30\text{ km}$$.

b) Phát xung thứ nhất tại thời điểm $$t$$ đo được khoảng cách $$\Delta s_1$$; phát xung thứ hai tại thời điểm $$t + \Delta t$$ đo được $$\Delta s_2$$. Tốc độ máy bay là $$v = \dfrac{\Delta s_1 - \Delta s_2}{\Delta t}$$.
