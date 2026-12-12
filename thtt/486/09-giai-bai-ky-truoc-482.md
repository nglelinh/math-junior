---
layout: thtt_article
title: "Giải bài kỳ trước (Số 482)"
slug: 09-giai-bai-ky-truoc-482
section: "Giải bài kỳ trước"
author: "Ban biên tập Toán học & Tuổi trẻ"
issue: 486
month: "12"
year: 2017
magazine_pages: "26-34"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/486/09-giai-bai-ky-truoc-482/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Biểu trưng chuyên mục Giải bài kỳ trước">
  <figcaption>Giải bài kỳ trước — Số 482 (8/2017)</figcaption>
</figure>

## Bài T1/482

*Đề bài.* Tùy theo giá trị của số tự nhiên $n$, hãy tìm chữ số tận cùng của $S_n = 1^n + 2^n + 3^n + 4^n$.

*Lời giải.* Đặt $n = 4k + r$ với số tự nhiên $k \ge 0$ và $r \in \{0, 1, 2, 3\}$.
- Với $n = 0$: $S_0 = 1^0 + 2^0 + 3^0 + 4^0 = 1 + 1 + 1 + 1 = 4$.
- Với $n > 0$: $S_n = 1 + 16^k \cdot 2^r + 81^k \cdot 3^r + 256^k \cdot 4^r$.
  - Khi $k = 0$ và $r = 1, 2, 3$, tính trực tiếp ta đều thấy $S_n = 1 + 2^r + 3^r + 4^r$ có tận cùng là $0$.
  - Khi $k \ge 1$, vì lũy thừa của số tận cùng $1$ luôn tận cùng là $1$ và lũy thừa số mũ nguyên dương của số tận cùng $6$ luôn tận cùng là $6$, chữ số tận cùng của $S_n$ trùng với chữ số tận cùng của $T_n = 1 + 6 \cdot 2^r + 1 \cdot 3^r + 6 \cdot 4^r$:
    - $r = 0 \Rightarrow T_n = 1 + 6 + 1 + 6 = 14$ (tận cùng là $4$).
    - $r = 1 \Rightarrow T_n = 1 + 6 \cdot 2 + 3 + 6 \cdot 4 = 40$ (tận cùng là $0$).
    - $r = 2 \Rightarrow T_n = 1 + 6 \cdot 2^2 + 3^2 + 6 \cdot 4^2 = 130$ (tận cùng là $0$).
    - $r = 3 \Rightarrow T_n = 1 + 6 \cdot 2^3 + 3^3 + 6 \cdot 4^3 = 460$ (tận cùng là $0$).

Vậy chữ số tận cùng của $S_n$ là $4$ khi $n$ chia hết cho $4$, và là $0$ khi $n$ không chia hết cho $4$.

*Nhận xét (Việt Hải):* Nhiều bạn quên xét trường hợp $k = 0$. Tuyên dương các bạn có lời giải đúng đến từ Thanh Hóa, Nghệ An và Quảng Ngãi.

## Bài T2/482

*Đề bài.* Cho tam giác $ABC$ vuông cân tại $B$ có $O$ là trung điểm của $AC$. Lấy điểm $J$ trên đoạn $OC$ sao cho $3AJ = 5JC$. Gọi $N$ là trung điểm của $OB$. Chứng minh $AN \perp NJ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-13-giai-t2-482.svg' | relative_url }}" alt="Hình vẽ Bài T2/482">
  <figcaption>Hình vẽ Bài T2/482</figcaption>
</figure>

*Lời giải.*

**Cách 1** *(Nguyễn Công Hải, 7A3, THCS Lâm Thao, Phú Thọ)*:
Xét $\triangle ABC$ vuông cân tại $B$ có $BO$ là đường trung tuyến nên $BO \perp AC$ và $OB = OC = OA = \dfrac{1}{2}AC$. Vì $N$ là trung điểm $OB$ nên $OB = 2ON$ (1). Từ $3AJ = 5JC \Rightarrow 3(OA + OJ) = 5(OC - OJ) \Rightarrow 3(OB + OJ) = 5(OB - OJ) \Rightarrow OB = 4OJ$ (2). Từ (1) và (2) suy ra $ON = 2OJ$. Áp dụng định lý Pythagore cho hai tam giác vuông $\triangle AON$ và $\triangle JON$ tại $O$:
$$AN^2 + JN^2 = (OA^2 + ON^2) + (ON^2 + OJ^2) = 25OJ^2 = (5OJ)^2 = (4OJ + OJ)^2 = (OA + OJ)^2 = AJ^2.$$
Theo định lý Pythagore đảo, $\triangle ANJ$ vuông tại $N$, hay $AN \perp NJ$.

**Cách 2** *(Văn Quang Tuệ, 7A, THCS Phạm Văn Đồng, Nghĩa Hành, Quảng Ngãi)*:
Từ $3AJ = 5JC$ suy ra $\dfrac{JC}{3} = \dfrac{AJ}{5} = \dfrac{AC}{8}$, nên $JC = \dfrac{3}{8}AC$, $AJ = \dfrac{5}{8}AC$, $OJ = \dfrac{1}{8}AC$. Với $ON = \dfrac{1}{4}AC$, định lý Pythagore cho:
$$NJ^2 = OJ^2 + ON^2 = \frac{5AC^2}{64}, \qquad NA^2 = NO^2 + AO^2 = \frac{5AC^2}{16} \implies NJ^2 + NA^2 = \frac{25AC^2}{64} = AJ^2,$$
suy ra $NJ \perp NA$.

*Nhận xét (Nguyễn Thị Trường):* Biểu dương các bạn có lời giải tốt từ Quảng Ngãi, Nghệ An, Thanh Hóa, Vĩnh Phúc.

## Bài T3/482

*Đề bài.* Giải hệ phương trình
$$\begin{cases} 2(y^2 - x^2) = \dfrac{14}{x} - \dfrac{13}{y} & (1) \\ 4(x^2 + y^2) = \dfrac{14}{x} + \dfrac{13}{y}. & (2) \end{cases}$$

*Lời giải.* Điều kiện: $xy \ne 0$. Cộng và trừ theo vế (1) và (2), ta được
$$\begin{cases} 2(y^2 - x^2) + 4(x^2 + y^2) = \dfrac{28}{x} \\ 4(x^2 + y^2) - 2(y^2 - x^2) = \dfrac{26}{y} \end{cases} \iff \begin{cases} x^3 + 3xy^2 = 14 & (3) \\ y^3 + 3x^2 y = 13. & (4) \end{cases}$$

**Cách 1.** Cộng và trừ (3), (4) theo vế:
$$\begin{cases} (x + y)^3 = 27 = 3^3 \\ (x - y)^3 = 1 = 1^3 \end{cases} \iff \begin{cases} x + y = 3 \\ x - y = 1 \end{cases} \iff \begin{cases} x = 2 \\ y = 1. \end{cases}$$
Thử lại $(x; y) = (2; 1)$ thỏa mãn hệ ban đầu.

**Cách 2.** Từ (3) và (4) suy ra $13(x^3 + 3xy^2) = 14(y^3 + 3x^2 y) \Leftrightarrow 13x^3 - 42x^2 y + 39xy^2 - 14y^3 = 0$ (5). Chia hai vế cho $y^3$ ($y \ne 0$) và đặt $t = \dfrac{x}{y}$ ($t \ne 0$), ta có:
$$13t^3 - 42t^2 + 39t - 14 = 0 \iff (t - 2)(13t^2 - 16t + 7) = 0.$$
Vì $13t^2 - 16t + 7 = 13\left(t - \dfrac{8}{13}\right)^2 + \dfrac{27}{13} > 0, \forall t$, nên $t = 2 \Rightarrow x = 2y$. Thay vào (4) được $y^3 + 12y^3 = 13 \Rightarrow y = 1, x = 2$.

Vậy hệ phương trình có nghiệm duy nhất $(x; y) = (2; 1)$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Một số bạn quên điều kiện $xy \ne 0$. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Vĩnh Phúc, Nghệ An, Quảng Ngãi, Bình Phước, Bến Tre.

## Bài T4/482

*Đề bài.* Cho tam giác $ABC$ có $\widehat{BAC} = 120^\circ$. Giả sử trên cạnh $BC$ có điểm $D$ sao cho $\widehat{BAD} = 90^\circ$ và $AB = DC = 1$. Tính độ dài đoạn thẳng $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-14-giai-t4-482.svg' | relative_url }}" alt="Hình vẽ Bài T4/482">
  <figcaption>Hình vẽ Bài T4/482</figcaption>
</figure>

*Lời giải.* Đặt $BD = x$ ($x > 0$). Gọi $E$ là điểm trên cạnh $AC$ sao cho $DE \parallel AB$, suy ra $DE \perp AD$. Theo định lí Thales trong $\triangle ABC$:
$$\frac{DE}{AB} = \frac{DC}{BC} \implies DE = \frac{1}{x + 1}.$$
Trong $\triangle ADE$ vuông tại $D$ có $\widehat{DAE} = 120^\circ - 90^\circ = 30^\circ$, nên $AD = DE\sqrt{3} = \dfrac{\sqrt{3}}{x + 1}$. Áp dụng định lí Pythagore cho $\triangle ABD$ vuông tại $A$:
$$AB^2 + AD^2 = BD^2 \iff 1 + \frac{3}{(x + 1)^2} = x^2 \iff x^4 + 2x^3 - 2x - 4 = 0 \iff (x + 2)(x^3 - 2) = 0.$$
Vì $x > 0$ nên $x = \sqrt[3]{2}$. Vậy $BD = \sqrt[3]{2}$.

*Nhận xét (Nguyễn Thanh Hồng):* Biểu dương các bạn có lời giải tốt đến từ Quảng Ngãi, Hà Nội, Thanh Hóa, Cần Thơ.

## Bài T5/482

*Đề bài.* Cho ba số dương $a, b, c$ thỏa mãn $a + b + c = \sqrt{6051}$. Tìm giá trị lớn nhất của biểu thức
$$P = \frac{2a}{\sqrt{a^2 + 2017}} + \frac{2b}{\sqrt{b^2 + 2017}} + \frac{2c}{\sqrt{c^2 + 2017}}.$$

*Lời giải.* Vì $(a + b + c)^2 - 3(ab + bc + ca) = \dfrac{1}{2}\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] \ge 0$, nên
$$ab + bc + ca \le \frac{1}{3}(a + b + c)^2 = \frac{1}{3} \cdot 6051 = 2017.$$
Do đó:
$$\frac{2a}{\sqrt{a^2 + 2017}} \le \frac{2a}{\sqrt{a^2 + ab + bc + ca}} = \frac{2a}{\sqrt{(a + b)(a + c)}}. \tag{1}$$
Áp dụng bất đẳng thức Cauchy cho hai số dương $\dfrac{1}{a + b}$ và $\dfrac{1}{a + c}$:
$$\frac{2a}{\sqrt{(a + b)(a + c)}} \le \frac{a}{a + b} + \frac{a}{a + c}. \tag{2}$$
Từ (1) và (2) suy ra $\dfrac{2a}{\sqrt{a^2 + 2017}} \le \dfrac{a}{a + b} + \dfrac{a}{a + c}$. Thiết lập hai bất đẳng thức tương tự cho $b$ và $c$ rồi cộng theo vế:
$$P \le \left(\frac{a}{a + b} + \frac{a}{a + c}\right) + \left(\frac{b}{b + c} + \frac{b}{b + a}\right) + \left(\frac{c}{c + a} + \frac{c}{c + b}\right) = 3.$$
Dấu bằng xảy ra khi và chỉ khi $a = b = c = \dfrac{\sqrt{6051}}{3}$. Vậy $\max P = 3$.

*Nhận xét (Trần Hữu Nam):* Đa số các bạn giải theo cách trên. Tuyên dương các bạn có lời giải đúng từ Hà Nội, Vĩnh Phúc, Thanh Hóa, Bình Phước, Quảng Ngãi.

## Bài T6/482

*Đề bài.* Giải phương trình $\dfrac{1}{\sqrt[3]{x}} + \dfrac{1}{\sqrt[3]{3x + 1}} = \dfrac{1}{\sqrt[3]{2x - 1}} + \dfrac{1}{\sqrt[3]{2x + 2}}$ với $x > \dfrac{1}{2}$.

*Lời giải.* Phương trình tương đương với
$$\frac{1}{\sqrt[3]{x}} - \frac{1}{\sqrt[3]{2x - 1}} = \frac{1}{\sqrt[3]{2x + 2}} - \frac{1}{\sqrt[3]{3x + 1}} \iff \frac{\sqrt[3]{2x - 1} - \sqrt[3]{x}}{\sqrt[3]{x(2x - 1)}} = \frac{\sqrt[3]{3x + 1} - \sqrt[3]{2x + 2}}{\sqrt[3]{(2x + 2)(3x + 1)}}. \tag{1}$$
Đặt $a = \sqrt[3]{2x - 1}$, $b = \sqrt[3]{x}$, $c = \sqrt[3]{3x + 1}$, $d = \sqrt[3]{2x + 2}$. Ta có $a, b, c, d > 0$ và $a^3 - b^3 = c^3 - d^3 = x - 1$. Phương trình (1) trở thành:
$$\frac{a - b}{ab} = \frac{c - d}{cd} \iff \frac{a^3 - b^3}{ab(a^2 + ab + b^2)} = \frac{c^3 - d^3}{cd(c^2 + cd + d^2)} \iff (x - 1)\left[\frac{1}{ab(a^2 + ab + b^2)} - \frac{1}{cd(c^2 + cd + d^2)}\right] = 0. \tag{2}$$
Vì $x > \dfrac{1}{2}$ nên $a = \sqrt[3]{2x - 1} < c = \sqrt[3]{3x + 1}$ và $b = \sqrt[3]{x} < d = \sqrt[3]{2x + 2}$. Suy ra $ab(a^2 + ab + b^2) < cd(c^2 + cd + d^2)$, nên thừa số trong ngoặc vuông ở (2) luôn dương. Do đó (2) $\Leftrightarrow x - 1 = 0 \Leftrightarrow x = 1$ (thỏa mãn). Vậy phương trình có nghiệm duy nhất $x = 1$.

*Nhận xét (Nguyễn Anh Dũng):* Hầu hết các bạn đưa về dạng tích có nhân tử $(x - 1)$. Khen ngợi các bạn có bài giải tốt đến từ Vĩnh Phúc, Vĩnh Long, Quảng Nam, Lâm Đồng, Nam Định, Nghệ An, TP. Hồ Chí Minh, Thái Bình, Bắc Giang, Quảng Ngãi.

## Bài T7/482

*Đề bài.* Cho $p, q, r$ là ba nghiệm nguyên phân biệt của đa thức với hệ số nguyên $x^3 + ax^2 + bx + c$, trong đó $16a + c = 0$. Chứng minh rằng $\dfrac{p + 4}{p - 4} \cdot \dfrac{q + 4}{q - 4} \cdot \dfrac{r + 4}{r - 4}$ cũng là một số nguyên.

*Lời giải.* Ta có $x^3 + ax^2 + bx + c = (x - p)(x - q)(x - r) = x^3 - (p + q + r)x^2 + (pq + qr + rp)x - pqr$. Theo định lí Viète:
$$\begin{cases} p + q + r = -a \\ pq + qr + rp = b \\ pqr = -c. \end{cases} \tag{1}$$
Theo giả thiết $0 = 16a + c = -\big[16(p + q + r) + pqr\big]$. Do đó:
$$\frac{p + 4}{p - 4} \cdot \frac{q + 4}{q - 4} \cdot \frac{r + 4}{r - 4} = \frac{pqr + 4(pq + qr + rp) + 16(p + q + r) + 64}{pqr - 4(pq + qr + rp) + 16(p + q + r) - 64} = \frac{4(pq + qr + rp) + 64}{-4(pq + qr + rp) - 64} = -1$$
là số nguyên (đpcm).

*Nhận xét (Nguyễn Minh Đức):* Đây là bài toán đa thức cơ bản. Hoan nghênh các bạn THCS từ Thanh Hóa và Quảng Ngãi đã tham gia và có lời giải đúng.

## Bài T8/482

*Đề bài.* Cho đường tròn $(O)$ ngoại tiếp tam giác đều $ABC$ cạnh $a$. Trên cung nhỏ $\widehat{BC}$ không chứa điểm $A$ lấy điểm $P$ bất kỳ ($P \ne B, P \ne C$). Các đoạn $AP$ và $BC$ cắt nhau tại $Q$. Chứng minh $PQ \le \dfrac{a}{2\sqrt{3}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-15-giai-t8-482.svg' | relative_url }}" alt="Hình vẽ Bài T8/482">
  <figcaption>Hình vẽ Bài T8/482</figcaption>
</figure>

*Lời giải.* Kẻ $AH \perp BC$ ($H \in BC$). Gọi $R$ là bán kính đường tròn $(O)$. Khi đó $AH = \dfrac{a\sqrt{3}}{2}$ và $R = OA = \dfrac{2}{3}AH = \dfrac{a\sqrt{3}}{3}$. Ta có:
$$PQ = AP - AQ \le 2R - AH = \frac{2a\sqrt{3}}{3} - \frac{a\sqrt{3}}{2} = \frac{a\sqrt{3}}{6} = \frac{a}{2\sqrt{3}}.$$
Đẳng thức xảy ra khi $Q \equiv H$, tức $P$ là điểm chính giữa cung $\widehat{BC}$ không chứa $A$.

*Nhận xét (Hồ Quang Vinh):* Một số bạn dùng định lý Ptolemy ($PA = PB + PC$) kết hợp $\triangle PBQ \sim \triangle PAC$ dẫn đến $\dfrac{1}{PQ} = \dfrac{1}{PB} + \dfrac{1}{PC} \ge \dfrac{4}{PB + PC}$, cũng đi tới kết quả. Rất nhiều bạn trên cả nước có lời giải gọn đẹp.

## Bài T9/482

*Đề bài.* Cho $a, b, c$ là các số thực dương. Chứng minh rằng
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{9\sqrt[3]{abc}}{a + b + c} \ge 6.$$

*Lời giải.* Áp dụng bất đẳng thức Cauchy cho ba số dương:
$$\frac{a}{b} + \frac{a}{b} + \frac{b}{c} \ge 3\sqrt[3]{\frac{a^2}{bc}} = \frac{3a}{\sqrt[3]{abc}}. \tag{1}$$
Tương tự:
$$\frac{b}{c} + \frac{b}{c} + \frac{c}{a} \ge \frac{3b}{\sqrt[3]{abc}}, \qquad \frac{c}{a} + \frac{c}{a} + \frac{a}{b} \ge \frac{3c}{\sqrt[3]{abc}}. \tag{2, 3}$$
Cộng theo vế (1)–(3) và chia cho $3$, ta thu được $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a + b + c}{\sqrt[3]{abc}}$. Suy ra
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{9\sqrt[3]{abc}}{a + b + c} \ge \frac{a + b + c}{\sqrt[3]{abc}} + \frac{9\sqrt[3]{abc}}{a + b + c} \ge 2\sqrt{\frac{a + b + c}{\sqrt[3]{abc}} \cdot \frac{9\sqrt[3]{abc}}{a + b + c}} = 6.$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nhận xét (Nguyễn Văn Mậu):* Rất nhiều bạn trên cả nước đã tham gia và đều có lời giải đúng.

## Bài T10/482

*Đề bài.* Với mỗi số nguyên $n > 2$, gọi $u_n$ là số các chữ số $0$ đứng tận cùng của $n!$ viết trong hệ cơ số $n$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{u_n}{n - 1}$.

*Lời giải.* Nhắc lại công thức Polignac (xem TH&TT số 474, tháng 12/2016): kí hiệu $v_p(x)$ là số mũ của số nguyên tố $p$ trong phân tích tiêu chuẩn của $x$, ta có:
1) $v_p(n!) = \displaystyle\sum_{i=1}^{\infty} \left[\dfrac{n}{p^i}\right]$;
2) $v_p(n!) \le \dfrac{n - 1}{p - 1}$.

Giả sử $u_n = s \in \mathbb{N}$. Khi đó biểu diễn của $n!$ trong hệ cơ số $n$ có dạng
$$n! = a_k n^k + a_{k-1} n^{k-1} + \ldots + a_s n^s \tag{1}$$
với $k \ge s$, $0 \le a_{s+1}, \ldots, a_{k-1} < n$, $1 \le a_s, a_k < n$. Giả sử $n = p^t m$ với $(m, p) = 1$ và $p$ là ước nguyên tố bất kỳ của $n$. Thay vào (1) ta được $n! = p^{st} \cdot M$ ($M \in \mathbb{N}$), vậy $v_p(n!) \ge st$. Từ tính chất 2 suy ra
$$st \le \frac{n - 1}{p - 1} \implies u_n = s \le \frac{n - 1}{t(p - 1)}. \tag{2}$$
Vì $n > 2$ nên hoặc $n = 2^t$ ($t \ge 2$) hoặc $n$ có một ước nguyên tố lẻ $p \ge 3$. Cả hai trường hợp đều dẫn đến $t(p - 1) \ge 2$. Vậy $u_n \le \dfrac{n - 1}{2} \Rightarrow P \le \dfrac{1}{2}$. Dấu bằng xảy ra chẳng hạn tại $n = 3$ (khi đó $3! = 6 = \overline{20}_3$, nên $u_3 = 1$ và $P = \dfrac{1}{2}$).

*Nhận xét (Đặng Hùng Thắng):* Bài toán khó; có 4 bạn tham gia giải, trong đó 2 bạn nêu đúng đáp số nhưng chứng minh còn thiếu chặt chẽ.

## Bài T11/482

*Đề bài.* Cho thập giác lồi $A_1 A_2 \ldots A_{10}$. Ta thực hiện phép toán tô màu các cạnh và đường chéo nằm trong thập giác bởi $5$ màu khác nhau theo quy tắc sau:
a) Mỗi cạnh hoặc đường chéo được tô nhiều nhất $1$ màu.
b) Các cạnh và các đường chéo được tô màu không có đỉnh chung và không cắt nhau.
Hỏi có thể thực hiện được bao nhiêu cách tô màu khác nhau?

*Lời giải.* Xét bài toán tổng quát: tô màu các cạnh và đường chéo của $(2n)$-giác lồi $A_1 A_2 \ldots A_{2n}$ bởi $n$ màu thỏa mãn yêu cầu đề bài. Kí hiệu $K_n$ là số cách chọn tập $n$ đoạn thẳng thỏa mãn điều kiện (chưa kể hoán vị màu), khi đó số cách tô màu là $n! K_n$.

Đặt $K_0 = K_1 = 1$. Với $n \ge 2$, $2n$ đỉnh của đa giác được chia thành $n$ cặp, mỗi đoạn thẳng nối một cặp được tô một màu. Giả sử $A_1 A_k$ ($2 \le k \le 2n$) là đoạn thẳng được tô màu. Đoạn này chia đa giác thành hai đa giác lồi $A_2 A_3 \ldots A_{k-1}$ và $A_{k+1} \ldots A_{2n}$, và mọi đoạn tô màu khác chỉ nối các đỉnh thuộc cùng một trong hai đa giác nhỏ này. Do đó số đỉnh mỗi đa giác nhỏ phải chẵn, dẫn đến công thức truy hồi (số Catalan):
$$K_n = K_0 K_{n-1} + K_1 K_{n-2} + \ldots + K_{n-1} K_0.$$
Tính trực tiếp:
$$K_2 = 2, \quad K_3 = 5, \quad K_4 = 14, \quad K_5 = 42.$$
Vậy số cách tô màu cần tìm là $5! K_5 = 120 \cdot 42 = 5040$.

*Nhận xét (Vũ Đình Hòa):* Bài toán này không có bạn nào gửi lời giải.

## Bài T12/482

*Đề bài.* Cho tam giác $ABC$ vuông tại $A$ ngoại tiếp đường tròn $(I, r)$. Đường tròn $(I, r)$ tiếp xúc với $AB, BC, CA$ lần lượt tại $P, Q, R$. Gọi $K$ là trung điểm $AC$, đường thẳng $IK$ cắt $AB$ tại $M$. Đoạn thẳng $PQ$ cắt đường cao $AH$ của tam giác $ABC$ tại $N$. Chứng minh $N$ là trực tâm tam giác $MQR$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-16-giai-t12-482.svg' | relative_url }}" alt="Hình vẽ Bài T12/482">
  <figcaption>Hình vẽ Bài T12/482</figcaption>
</figure>

*Lời giải* *(Võ Minh Quân, THPT chuyên Thăng Long, Đà Lạt, Lâm Đồng)*:
Gọi $D, T, L$ theo thứ tự là giao điểm của $CI$ với $AB$, $MR$, $RQ$. Dễ thấy $AR = AP$, $BP = BQ$, $CQ = CR$ nên $\dfrac{QB}{QC} \cdot \dfrac{RC}{RA} \cdot \dfrac{PA}{PB} = 1$. Theo định lí Ceva, $AQ, BR, CP$ đồng quy. Vậy $T(ALRQ) = T(ACRP) = -1$ (1).

Kết hợp với $LR = LQ$, suy ra $AT \parallel QR$. Kết hợp với $QR \perp TC$, suy ra $\widehat{ATI} = 90^\circ$. Do $\widehat{API} = \widehat{ARI} = 90^\circ$, năm điểm $A, P, T, I, R$ cùng thuộc một đường tròn (2). Vậy $\widehat{RTA} = \widehat{RAP} = 90^\circ$ (3).

Vì $AC \perp AB$ và $IP \perp AB$ nên $AC \parallel IP$. Chú ý $KA = KC$, ta có:
$$T(ACMP) = T(AIMP) = I(ATMP) = I(ATKP) = -1. \tag{4}$$
Từ (1) và (4) suy ra $T(ACRP) = T(ACMP)$, nghĩa là $T, R, M$ thẳng hàng (5). Từ (1) và (5) suy ra $QN \equiv QT \perp MR \equiv TR$ (6).

Từ (2), chú ý $AC \parallel IP$, $AB \perp AC$, $AH \perp BC$, suy ra:
$$\widehat{TAM} = \widehat{TAP} = \widehat{TIP} = \widehat{TCA} = \frac{1}{2}\widehat{BCA} = \frac{1}{2}\widehat{BAH} = \frac{1}{2}\widehat{MAN},$$
do đó $\widehat{TAM} = \widehat{TAN}$. Từ (1) và (6) suy ra $\widehat{ATM} = \widehat{ATN}$. Vậy $\triangle ATM = \triangle ATN$, kéo theo $AM = AN$ và $TM = TN$, do đó $AT \perp MN$. Kết hợp với $AT \parallel QR$, suy ra $MN \perp QR$ (7). Từ (6) và (7) suy ra $N$ là trực tâm $\triangle MQR$.

*Nhận xét (Nguyễn Minh Hà):* Khá nhiều bạn tham gia giải, nhiều bạn dùng kết quả $MBIR$ là hình bình hành. Biểu dương các bạn có lời giải tốt từ Bắc Giang, Bắc Ninh, Thái Bình, Thừa Thiên Huế, TP. Hồ Chí Minh, Lâm Đồng.

## Bài L1/482

*Đề bài.* Cho đoạn mạch có $R, L$ mắc nối tiếp, điện trở $R = 100\,\Omega$, cuộn cảm thuần có độ tự cảm $L = \dfrac{\sqrt{3}}{\pi}$ (H). Giả sử điện áp giữa hai đầu đoạn mạch là $u = 400\cos^2(50\pi t + \pi)$ (V). Xác định cường độ dòng điện hiệu dụng đoạn mạch.

*Lời giải.* Ta có $u = 400\cos^2(50\pi t + \pi) = 200 + 200\cos(100\pi t)$. Điện áp hai đầu mạch gồm hai thành phần: một chiều và xoay chiều.
- Cường độ dòng điện do điện áp một chiều gây ra: $I_1 = \dfrac{200}{R} = 2$ (A).
- Cường độ dòng điện hiệu dụng do điện áp xoay chiều gây ra: $I_2 = \dfrac{200/\sqrt{2}}{\sqrt{R^2 + (L\omega)^2}} = \dfrac{1}{\sqrt{2}}$ (A).

Vì công suất tỏa nhiệt $P = I^2 R = I_1^2 R + I_2^2 R$, cường độ dòng điện hiệu dụng qua mạch bằng:
$$I = \sqrt{I_1^2 + I_2^2} = \frac{3\sqrt{2}}{2}\text{ (A)}.$$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải đúng đến từ THPT chuyên Quốc học Huế (Thừa Thiên Huế).

## Bài L2/482

*Đề bài.* Hai điểm $M, N$ nằm trên một phương truyền sóng, cách nhau một khoảng bằng một phần ba bước sóng $\dfrac{\lambda}{3}$. Biết sóng truyền đi với biên độ không đổi. Tại thời điểm $t$ nào đó, khi li độ dao động tại $M$ là $u_M = 3\text{ cm}$ thì li độ dao động tại $N$ là $u_N = 2\text{ cm}$. Xác định biên độ.

*Lời giải.* Hai điểm $M, N$ cách nhau $\dfrac{\lambda}{3}$ nên dao động lệch pha nhau $\dfrac{2\pi}{3}$. Nếu $u_M = a\cos\omega t = 3$ (1) thì $u_N = a\cos\left(\omega t - \dfrac{2\pi}{3}\right) = 2$ (2). Từ (1) và (2) suy ra $a\sin\omega t = \dfrac{7}{\sqrt{3}}$, do đó:
$$a = \sqrt{(a\cos\omega t)^2 + (a\sin\omega t)^2} = \sqrt{\frac{76}{3}} \approx 5{,}03\text{ cm}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng ba bạn có lời giải đúng đến từ Thừa Thiên Huế và Hải Dương.
