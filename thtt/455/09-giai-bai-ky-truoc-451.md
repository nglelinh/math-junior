---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 451)"
slug: "09-giai-bai-ky-truoc-451"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 455
month: "05"
year: 2015
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/455/09-giai-bai-ky-truoc-451/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/451
*Cho $a, b, c$ là các số nguyên dương thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} < 1$. Tìm giá trị lớn nhất có thể của $S = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$.*

**Lời giải.** Do vai trò như nhau, giả sử $a \ge b \ge c \ge 1$. Từ $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} < 1$ suy ra $a \ge b \ge c \ge 2$. Do đó $S \le \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{2} < 1 \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} < \dfrac{1}{2} \Rightarrow a \ge b \ge 3$. Khi đó $S \le \dfrac{1}{a} + \dfrac{1}{3} + \dfrac{1}{2} < 1 \Rightarrow \dfrac{1}{a} < \dfrac{1}{6} \Rightarrow a \ge 7$.

Suy ra $S \le \dfrac{1}{7} + \dfrac{1}{3} + \dfrac{1}{2} = \dfrac{41}{42}$. Giá trị lớn nhất của $S$ bằng $\dfrac{41}{42}$, đạt khi $(a; b; c) = (7; 3; 2)$ và các hoán vị. $\blacksquare$

*Nhận xét (Việt Hải).* Biểu dương các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hà Tĩnh, Kon Tum, Quảng Ngãi.

## Bài T2/451
*Cho tam giác $ABC$ cân tại $A$, $AH$ là đường cao. Gọi $D$ là trung điểm đoạn thẳng $AH$. Vẽ $HE \perp CD$ tại $E$. Chứng minh rằng $\widehat{AEB} = 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/giai451-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/451">
  <figcaption>Hình vẽ Bài T2/451</figcaption>
</figure>

**Lời giải.** Ta có $BH = HC$. Trên tia đối của tia $DC$ lấy $F$ sao cho $DF = DC$. Gọi $K = AB \cap HF$. Ta có $\triangle DAF = \triangle DHC$ (c.g.c) $\Rightarrow AF = HC, \widehat{DAF} = \widehat{DHC} = 90^\circ$, nên $AF \parallel BH$ và $AF = BH$. Suy ra $\triangle KAF = \triangle KBH$ (g.c.g) $\Rightarrow AK = BK, KF = KH$; $\triangle BAH = \triangle FHA$ (c.g.c) $\Rightarrow AB = HF$.

Xét $\triangle HEF$ vuông tại $E$ ($HE \perp CD$), đường trung tuyến $EK = \dfrac{HF}{2} = \dfrac{AB}{2}$. Xét $\triangle EAB$ có trung tuyến $EK = \dfrac{AB}{2}$ nên $\triangle EAB$ vuông tại $E$, tức $\widehat{AEB} = 90^\circ$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình).* Bài toán tương đối dễ, các bạn giải tốt đến từ Phú Thọ, Nghệ An, Quảng Ngãi, Cần Thơ.

## Bài T3/451
*Giải hệ phương trình:*
$$\begin{cases} \dfrac{x^2 - 1}{y} + \dfrac{y^2 - 1}{x} = 3 & (1) \\ x^2 - y^2 + \dfrac{12}{x} = 9 & (2). \end{cases}$$

**Lời giải.** ĐK: $xy \neq 0$. Ta có:
- PT (2) $\Leftrightarrow x^3 - xy^2 - 9x + 12 = 0$ (3).
- PT (1) $\Leftrightarrow x^3 + y^3 - x - y - 3xy = 0 \Leftrightarrow (x + y)^3 - (x + y) - 3xy(x + y + 1) = 0 \Leftrightarrow (x + y + 1)(x^2 + y^2 - xy - x - y) = 0$.

Xét hai trường hợp:
- Nếu $x + y + 1 = 0 \Rightarrow y = -x - 1$, thế vào (3) được $x^2 + 5x - 6 = 0$, tìm được nghiệm $(1; -2)$ và $(-6; 5)$.
- Nếu $x^2 + y^2 - xy - x - y = 0$, kết hợp với (3): $(x^3 - xy^2 - 9x + 12) - 2(x^2 + y^2 - xy - x - y) = 0 \Leftrightarrow (x + y - 3)(x^2 - xy + x - 2y - 4) = 0$.
  - Với $x + y - 3 = 0$, kết hợp $x^2 + y^2 = xy + x + y$ thu được nghiệm $(1; 2)$ và $(2; 1)$.
  - Với $x^2 - xy + x - 2y - 4 = 0 \Rightarrow 2x = y^2 + y + 4$, thế vào $4(x^2 + y^2 - xy - x - y) = 0$ được $y^4 + (3y - 1)^2 + 7 = 0$ (vô nghiệm).

Vậy hệ có $4$ nghiệm $(x; y)$ là $(1; 2), (2; 1), (1; -2), (-6; 5)$. $\blacksquare$

*Nhận xét (Nguyễn Anh Quân).* Có 3 bạn giải đúng: Đặng Quang Anh (Thanh Hóa), Hoàng Khánh Trung (Hà Tĩnh), Nguyễn Nhật Đăng (Phú Thọ).

## Bài T4/451
*Cho hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A, B$. Trên tia đối của tia $AB$ lấy $M$ bất kì. Từ $M$ kẻ tới $(O'; R')$ hai tiếp tuyến $MC, MD$ ($D$ nằm trong $(O; R)$). Các đường thẳng $AD, AC$ lần lượt cắt $(O; R)$ tại $P, Q$ ($P, Q \neq A$). Chứng minh $PQ$ luôn đi qua một điểm cố định khi $M$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/giai451-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/451">
  <figcaption>Hình vẽ Bài T4/451</figcaption>
</figure>

**Lời giải.** Gọi $E, F$ lần lượt là trung điểm $CD, AB$; $N = O'F \cap CD$. Dễ thấy $\triangle O'EN \sim \triangle O'FM \Rightarrow O'E \cdot O'M = O'F \cdot O'N$. Mặt khác $O'E \cdot O'M = O'D^2 = O'A^2$, suy ra $NA \perp O'A$, do đó $NA, NB$ là các tiếp tuyến của $(O')$.

Gọi $K$ là giao điểm của $PQ$ với tiếp tuyến tại $B$ của $(O)$. Ta có $\widehat{KQB} = \widehat{PAB} = \widehat{NCB}$ và $\widehat{QKB} = \widehat{QPB} - \widehat{PBK} = \widehat{BAC} - \widehat{KQB} = \widehat{BDC} - \widehat{DBN} = \widehat{CNB}$, suy ra $\triangle KQB \sim \triangle NCB$, nên

$$\frac{BQ}{BC} = \frac{BK}{BN} \Rightarrow BK = \frac{BQ}{BC}\cdot BN. \tag{1}$$

Lại có $\triangle DBC \sim \triangle PBQ$ mà $\triangle PBQ, \triangle DBC$ lần lượt nội tiếp $(O; R)$ và $(O'; R')$, suy ra $\dfrac{BQ}{BC} = \dfrac{R}{R'}$ (2). Từ (1) và (2) suy ra $BK = \dfrac{R}{R'}\cdot BN$ không đổi, nên $K$ cố định. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng).* Hai bạn giải đúng: Đặng Quang Anh (Thanh Hóa), Hoàng Văn Hiếu (Vĩnh Phúc).

## Bài T5/451
*Tìm giá trị nhỏ nhất của $A = \dfrac{2}{3xy} + \sqrt{\dfrac{3}{y + 1}}$ với $x, y > 0$ thỏa mãn $x + y \le 3$.*

**Lời giải.** Áp dụng bất đẳng thức AM–GM $a + b \ge 2\sqrt{ab}$:

$$A = \frac{2}{3xy} + \frac{3}{\sqrt{3(y + 1)}} \ge \frac{2}{3xy} + \frac{6}{4 + y} = \left(\frac{2}{3xy} + \frac{xy}{6}\right) + \left(\frac{6}{4 + y} + \frac{4 + y}{6}\right) - \frac{xy + 4 + y}{6}$$

$$\ge 2\sqrt{\frac{2}{3xy}\cdot\frac{xy}{6}} + 2\sqrt{\frac{6}{4+y}\cdot\frac{4+y}{6}} - \frac{y(x + 1) + 4}{6} = \frac{2}{3} + 2 - \frac{y(x + 1) + 4}{6}.$$

Do $0 < x + y \le 3$ nên $y(x + 1) \le \left(\dfrac{x + y + 1}{2}\right)^2 \le 4$. Do đó $A \ge \dfrac{2}{3} + 2 - \dfrac{4 + 4}{6} = \dfrac{4}{3}$. Dấu bằng xảy ra khi $x = 1, y = 2$. Vậy $\min A = \dfrac{4}{3}$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc).* Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Kon Tum.

## Bài T6/451
*Cho các số thực $a, b, c$ ($a \neq 0$) thỏa mãn $145a + 144b + 144c = 0$. Chứng minh nghịch đảo của hai số chính phương khác $0$ liên tiếp không thể cùng là nghiệm của phương trình $ax^2 + bx + c = 0$.*

**Lời giải.** Giả sử phương trình có hai nghiệm $\dfrac{1}{n^2}$ và $\dfrac{1}{(n + 1)^2}$ ($n \in \mathbb{N}^*$). Theo định lí Viète:

$$\frac{1}{n^2} + \frac{1}{(n+1)^2} = -\frac{b}{a} \quad (1), \qquad \frac{1}{n^2(n+1)^2} = \frac{c}{a} \quad (2).$$

Từ (1): $\left(\dfrac{1}{n} - \dfrac{1}{n+1}\right)^2 + \dfrac{2}{n(n+1)} = -\dfrac{b}{a} \Rightarrow \dfrac{1}{n^2(n+1)^2} + \dfrac{2}{n(n+1)} = -\dfrac{b}{a}$. Kết hợp (2) được $\dfrac{2}{n(n+1)} = -\dfrac{b + c}{a}$ (3). Mặt khác $145a + 144(b + c) = 0 \Rightarrow \dfrac{b + c}{a} = -\dfrac{145}{144}$ (4). Từ (3), (4) suy ra $n(n + 1) = \dfrac{288}{145} \notin \mathbb{N}$ (vô lí). $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng).* Cách khác ngắn gọn hơn: $\left(\dfrac{1}{n^2} - 1\right)\left(\dfrac{1}{(n+1)^2} - 1\right) = \dfrac{b + c}{a} + 1 = -\dfrac{1}{144}$, vô lí vì vế trái $\ge 0$. Bạn Hồ Xuân Hùng (Nghệ An) còn đề xuất bài toán tổng quát với $ka + b + c = 0$ ($k > 1$). Nhiều bạn giải tốt từ Hà Nội, Yên Bái, Thanh Hóa, Hà Tĩnh, Nghệ An, Hưng Yên, Đồng Nai, Vĩnh Phúc.

## Bài T7/451
*Xét tứ diện $ABCD$ nội tiếp mặt cầu $(S)$. Gọi $A_1, B_1, C_1, D_1$ là trọng tâm các mặt đối diện; các đường thẳng $AA_1, BB_1, CC_1, DD_1$ cắt $(S)$ tại $A_2, B_2, C_2, D_2$. Tìm giá trị nhỏ nhất của $P = \dfrac{AA_2^2 + BB_2^2 + CC_2^2 + DD_2^2}{AB \cdot CD + AC \cdot BD + AD \cdot BC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/giai451-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/451">
  <figcaption>Hình vẽ Bài T7/451</figcaption>
</figure>

**Lời giải.** Gọi $E = DA_1 \cap (S)$ và $M$ là trung điểm $BC$. Vì $ADA_2E$ và $BECD$ nội tiếp nên:

$$AA_1 \cdot A_1 A_2 = A_1 D \cdot A_1 E = \frac{2}{3}DM\left(\frac{1}{3}DM + ME\right) = \frac{2}{9}DM^2 + \frac{2}{3}DM \cdot ME.$$

Dùng công thức đường trung tuyến $DM^2 = \dfrac{DB^2 + DC^2}{2} - \dfrac{BC^2}{4}$ và $MD \cdot ME = MB \cdot MC = \dfrac{BC^2}{4}$ suy ra:

$$AA_1 \cdot A_1 A_2 = \frac{DB^2 + DC^2 + BC^2}{9}. \tag{1}$$

Theo công thức Leibnitz, $AA_1^2 = \dfrac{AB^2 + AC^2 + AD^2}{3} - \dfrac{BC^2 + CD^2 + DB^2}{9}$ (2). Cộng (1) và (2) được $AA_1 \cdot AA_2 = \dfrac{AB^2 + AC^2 + AD^2}{3}$. Thiết lập tương tự cho $B, C, D$ rồi cộng lại:

$$\sum AA_1 \cdot AA_2 = \frac{2}{3}\left(AB^2 + AC^2 + AD^2 + BC^2 + CD^2 + BD^2\right), \qquad \sum AA_1^2 = \frac{4}{9}\sum AB^2.$$

Theo BĐT Bunyakovsky, $\left(\sum AA_1 \cdot AA_2\right)^2 \le \left(\sum AA_1^2\right)\left(\sum AA_2^2\right)$, suy ra:

$$\sum AA_2^2 \ge AB^2 + AC^2 + AD^2 + BC^2 + CD^2 + BD^2 \ge 2(AB \cdot CD + AC \cdot BD + AD \cdot BC).$$

Do đó $P \ge 2$. Đẳng thức xảy ra khi và chỉ khi $ABCD$ là tứ diện gần đều. Vậy $\min P = 2$. $\blacksquare$

*Nhận xét (Hồ Quang Vinh).* Rất tiếc không có bạn nào gửi lời giải cho bài toán này.

## Bài T8/451
*Cho các số thực dương $a, b, c$ và $n \in \mathbb{N}, n \ge 2$. Chứng minh:*
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{a^2 + nb^2}{a^3 + nb^3} + \frac{b^2 + nc^2}{b^3 + nc^3} + \frac{c^2 + na^2}{c^3 + na^3}. \tag{1}$$

**Lời giải.** Ta chứng minh bất đẳng thức phụ $\dfrac{1}{(n+1)a} + \dfrac{n}{(n+1)b} \ge \dfrac{a^2 + nb^2}{a^3 + nb^3}$ (2). Biến đổi tương đương:

$$(2) \Leftrightarrow \frac{b + na}{(n+1)ab} \ge \frac{a^2 + nb^2}{a^3 + nb^3} \Leftrightarrow n(a - b)^2(a^2 + ab + b^2) \ge 0 \quad (\text{đúng}).$$

Viết hai bất đẳng thức tương tự rồi cộng vế theo vế thu được (1). Đẳng thức xảy ra khi $a = b = c$. $\blacksquare$

*Nhận xét (Trần Hữu Nam).* Có thể chứng minh (2) bằng Bunyakovsky và Schwarz. Rất nhiều bạn ở các tỉnh thành trên cả nước có lời giải ngắn gọn, chính xác.

## Bài T9/451
*Tìm các bộ số nguyên dương $(x, y, z, p)$ với $p$ nguyên tố sao cho $p^x + (p - 1)^{2y} = (2p - 1)^z$.*

**Lời giải** *(theo Trần Quang Huy – Nghệ An và Võ Duy Khánh – Hà Tĩnh).*
- **Trường hợp 1 ($z$ lẻ):** Xét theo modulo $p$: $1 \equiv -1 \pmod p \Rightarrow p = 2$. Phương trình thành $2^x + 1 = 3^z \Leftrightarrow 2^{x-1} = 3^{z-1} + \dots + 3 + 1$. Nếu $x > 1$, vế trái chẵn còn vế phải là tổng $z$ số lẻ (lẻ), vô lí. Do đó $x = 1 \Rightarrow z = 1$, thu được họ nghiệm $(1, k, 1, 2)$ với $k \in \mathbb{N}^*$.
- **Trường hợp 2 ($z = 2t$ chẵn, $t \in \mathbb{N}^*$):** Phương trình thành $p^x = [(2p - 1)^t - (p - 1)^y][(2p - 1)^t + (p - 1)^y]$, nên:
  $$\begin{cases} (2p - 1)^t - (p - 1)^y = p^a \\ (2p - 1)^t + (p - 1)^y = p^b \end{cases} \quad (b > a \ge 0,\; a + b = x).$$
  - *i) Nếu $a \ge 1 \Rightarrow b \ge 2$:* Cộng hai vế được $2(2p - 1)^t = p^a + p^b \Rightarrow p \mid 2 \Rightarrow p = 2$. Khi đó $2 = 2^b - 2^a \Rightarrow a = 1, b = 2 \Rightarrow x = 3, t = 1, z = 2$, cho họ nghiệm $(3, k, 2, 2)$.
  - *ii) Nếu $a = 0, b \ge 1$:* $2(2p - 1)^t = p^b + 1 \Rightarrow 2(-1)^t \equiv 1 \pmod p$. Nếu $t$ chẵn $\Rightarrow 2 \equiv 1 \pmod p$ (vô lí). Vậy $t$ lẻ $\Rightarrow -2 \equiv 1 \pmod p \Rightarrow p = 3$. Hệ thành $3^b + 1 = 2 \cdot 5^t$ và $3^b - 1 = 2^{y+1}$. Từ $3^b \equiv 4 \pmod 5 \Rightarrow b = 4k + 2$, suy ra $3^{4k+2} - 1 = 81^k \cdot 9 - 1 \equiv 8 \pmod{16}$, nên $2^{y+1} \equiv 8 \pmod{16} \Rightarrow y = 2$, suy ra $3^b = 9 \Rightarrow b = 2, t = 1, x = 2, z = 2$, cho nghiệm $(2, 2, 2, 3)$.

**Đáp số:** $(1, k, 1, 2)$, $(3, k, 2, 2)$ ($k \in \mathbb{N}^*$) và $(2, 2, 2, 3)$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng).* Nhiều bạn từ Hà Tĩnh, Đồng Nai, Hà Nội, Vĩnh Phúc, Quảng Bình, Bình Định, Tiền Giang giải trọn vẹn.

## Bài T10/451
*Tìm hằng số $K$ lớn nhất sao cho với mọi $\alpha \ge 1$ và mọi $a, b, c \ge 0$ có $a + b + c = 1$:*
$$\sqrt{a + K|b - c|^\alpha} + \sqrt{b + K|c - a|^\alpha} + \sqrt{c + K|a - b|^\alpha} \le 2.$$

**Lời giải.**
- *Điều kiện cần:* Chọn $a = 1, b = c = 0, \alpha = 1 \Rightarrow 1 + 2\sqrt{K} \le 2 \Rightarrow 0 \le K \le \dfrac{1}{4}$.
- *Điều kiện đủ:* Với $K = \dfrac{1}{4}$, vì $0 \le |b - c|, |c - a|, |a - b| \le 1$ và $\alpha \ge 1$ nên $|x|^\alpha \le |x|$. Giả sử $a \ge b \ge c$, dùng $2\sqrt{xy} \le x + y$:

$$\sqrt{a + \frac{b - c}{4}} + 2\sqrt{\left(b + \frac{a - c}{4}\right)\cdot\frac{1}{4}} + 2\sqrt{\left(c + \frac{a - b}{4}\right)\cdot\frac{1}{4}}$$

$$\le \frac{1}{2}\left(a + \frac{b - c}{4} + 1\right) + \left(b + \frac{a - c}{4} + \frac{1}{4}\right) + \left(c + \frac{a - b}{4} + \frac{1}{4}\right) = a + b + c + 1 - \frac{b}{8} - \frac{3c}{8} \le 2.$$

Đẳng thức xảy ra khi trong $a, b, c$ có hai số bằng $0$ và một số bằng $1$. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức).* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Giang, Hà Nội, Hưng Yên, Thái Bình, Nghệ An, Hà Tĩnh, Long An, Phú Yên.

## Bài T11/451
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x^2 + f(y)) = 4y + \dfrac{1}{2}f^2(x)$ với mọi $x, y \in \mathbb{R}$ (1).*

**Lời giải.** Thay $x = 0$ vào (1): $f(f(y)) = 4y + \dfrac{1}{2}a^2$ (2) với $a = f(0)$, suy ra $f$ là song ánh. Thay $y = 0$: $f(x^2 + a) = \dfrac{1}{2}f^2(x)$ (3), nên $f^2(x) = f^2(-x)$. Vì $f$ song ánh nên $f(-x) = -f(x)$ với mọi $x \neq 0$. Nếu $f(b) = 0$ với $b \neq 0$ thì $f(-b) = -f(b) = 0 = f(b)$, vô lí; suy ra $f(0) = 0$ và $f$ là hàm lẻ.

Khi đó $f(f(x)) = 4x$ $(*)$ và $f(x^2) = \dfrac{1}{2}f^2(x) \ge 0$, tức $f(x) \ge 0$ với mọi $x \ge 0$. Thay vào (1) được $f(x^2 + f(y)) = f(f(y)) + f(x^2)$, suy ra $f(u + v) = f(u) + f(v)$ với mọi $u \ge 0, v \in \mathbb{R}$. Nhờ tính lẻ, đẳng thức đúng với mọi $u, v \in \mathbb{R}$. Do $f(x) \ge 0$ khi $x \ge 0$ và $f$ song ánh, $f$ đồng biến trên $\mathbb{R}$.

Nếu tồn tại $x_0$ sao cho $f(x_0) > 2x_0$ thì $4x_0 = f(f(x_0)) > f(2x_0) = 2f(x_0) > 4x_0$ (vô lí); tương tự loại $f(x_0) < 2x_0$. Vậy $f(x) = 2x$ là nghiệm duy nhất. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu).* Rất nhiều bạn từ các trường THPT chuyên trên cả nước giải đúng.

## Bài T12/451
*Cho $\triangle ABC$ nhọn nội tiếp $(O)$ cố định, $B, C$ cố định, $A$ di chuyển trên $(O)$. Tiếp tuyến tại $A$ của $(O)$ cắt $BC$ tại $S$; $K$ là hình chiếu của $A$ lên $OS$; $BK, CK$ lần lượt cắt $CA, AB$ tại $E, F$. Chứng minh đường thẳng qua $A$ vuông góc với $EF$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/giai451-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/451">
  <figcaption>Hình vẽ Bài T12/451</figcaption>
</figure>

**Lời giải** *(theo Đỗ Văn Quyết, THPT chuyên Vĩnh Phúc).* Gọi $T$ là giao điểm hai tiếp tuyến tại $B, C$ của $(O)$; $I$ là trung điểm $OT$; $(A, 0)$ là đường tròn tâm $A$ bán kính $0$. Do $\widehat{OBT} = \widehat{OCT} = 90^\circ$ nên $B, C, O, T$ thuộc đường tròn $(I)$ đường kính $OT$ (1).

Vì $SA$ tiếp xúc $(O)$ và $AK \perp SO$ nên $\overline{SB}\cdot\overline{SC} = \overline{SA}^2 = \overline{SO}\cdot\overline{SK}$, suy ra $B, C, O, K$ đồng viên (2). Từ (1) và (2) suy ra $K \in (I)$. Kết hợp $AK \perp SO$, suy ra $A, K, T$ thẳng hàng. Do đó:

$$(KA, KB) \equiv (KT, KB) \equiv (OT, OB) \equiv \frac{1}{2}(\overrightarrow{OC}, \overrightarrow{OB}) \equiv (AC, AB) \equiv (AE, AB) \pmod\pi.$$

Suy ra $EA$ tiếp xúc với $(AKB)$, do đó $\mathcal{P}_{E/(A, 0)} = \overline{EA}^2 = \overline{EK}\cdot\overline{EB} = \mathcal{P}_{E/(I)}$. Tương tự $\mathcal{P}_{F/(A, 0)} = \mathcal{P}_{F/(I)}$. Vậy $EF$ là trục đẳng phương của $(A, 0)$ và $(I)$, suy ra $AI \perp EF$, tức đường thẳng qua $A$ vuông góc với $EF$ luôn đi qua điểm cố định $I$. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà).* Không cần giả thiết $\triangle ABC$ nhọn, và có thể thấy $S, E, F$ thẳng hàng. Nhiều bạn từ Hà Nội, Yên Bái, Thanh Hóa, Nghệ An, Đồng Nai, Hà Tĩnh, Quảng Bình, Đà Nẵng, Bình Phước giải đúng.

## Bài L1/451
*Ba quả cầu nhỏ bán kính $r$, khối lượng như nhau, đặt trong cái bát hình bán cầu cố định. Đặt thêm quả cầu thứ tư giống hệt lên trên chúng. Để $4$ quả cầu đứng yên thì bán kính $R$ của bát phải thỏa mãn điều kiện gì? Bỏ qua mọi ma sát.*

**Lời giải.** Gọi quả cầu trên là $A$, ba quả dưới là $B, C, D$; tâm của chúng lập thành tứ diện đều cạnh $2r$. Gọi $\alpha$ là góc giữa $AB$ và phương thẳng đứng, $\beta$ là góc giữa $OB$ ($O$ là tâm bát) và phương thẳng đứng, $F$ là phản lực của mặt bát lên mỗi quả cầu dưới.

Cân bằng cả hệ theo phương thẳng đứng: $3F\cos\beta = 4mg$ (1). Cân bằng quả cầu $B$:

$$\begin{cases} F\cos\beta = mg + F_N \cos\alpha \\ F\sin\beta = F_N \sin\alpha. \end{cases}$$

Khử $F_N$ được $\tan\alpha = \dfrac{F\sin\beta}{F\cos\beta - mg}$ (2). Từ (1), (2) khử $F$ thu được $\tan\beta = \dfrac{\tan\alpha}{4}$ (3). Vì tứ diện đều cạnh $2r$ nên $\tan\alpha = \dfrac{\frac{2}{3}\cdot\frac{\sqrt{3}}{2}\cdot 2r}{\sqrt{(2r)^2 - \left(\frac{2\sqrt{3}}{3}r\right)^2}} = 0{,}5$, suy ra $\tan\beta = \dfrac{1}{4\sqrt{2}}$ *(theo đáp số trên báo; với $\tan\alpha = \frac{1}{\sqrt{2}}$ thì $\tan\beta = \frac{1}{4\sqrt{2}}$)*.

Khi đó bán kính bát thỏa mãn $R = BO + r = BO'\sqrt{1 + \cot^2\beta} + r \approx 7{,}633r$. Vậy $R \le 7{,}633r$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang).* Các bạn giải đúng: Nguyễn Đắc Nam (Bắc Ninh), Phùng Văn Lượng, Nguyễn Mạnh Dân (Vĩnh Phúc), Phạm Ngọc Nam (Nam Định).

## Bài L2/451
*Đặt điện áp $u = 400\cos(100\pi t)\text{ (V)}$ vào đoạn mạch $AB$ gồm $R = 50\,\Omega$ nối tiếp đoạn mạch $X$ (gồm $r, L$ và $C = \dfrac{10^{-4}}{\pi}\text{ F}$). Biết $I = 2\text{ A}$; ở thời điểm $t$ có $u = 400\text{ V}$, còn ở thời điểm $t + \dfrac{1}{400}\text{ s}$ thì $i = 0$ và đang giảm. 1) Tính $P_X$. 2) Tính $r, L, U_X$.*

**Lời giải.**
1) $P_R = RI^2 = 200\text{ W}$. Lúc $u = 400\text{ V}$ chọn $t = 0$. Ở $t + \dfrac{1}{400}\text{ s}$, $i = I\cos(\omega t + \varphi) = 0$ và đang giảm nên $\omega t + \varphi = \dfrac{\pi}{2} \Rightarrow \varphi = \dfrac{\pi}{2} - 100\pi\cdot\dfrac{1}{400} = \dfrac{\pi}{4}$. Suy ra $P_{AB} = UI\cos\varphi = \dfrac{400}{\sqrt{2}}\cdot 2\cdot\dfrac{\sqrt{2}}{2} = 400\text{ W}$, do đó $P_X = P_{AB} - P_R = 200\text{ W}$.
2) $r = \dfrac{P_X}{I^2} = 50\,\Omega$. Vì $\tan\varphi = \dfrac{Z_L - Z_C}{R + r} = 1$ và $Z_C = 100\,\Omega$ nên $Z_L = 200\,\Omega \Rightarrow L = \dfrac{2}{\pi}\text{ H}$. Điện áp hiệu dụng $U_X = I\sqrt{r^2 + (Z_L - Z_C)^2} = 2\sqrt{50^2 + 100^2} = 100\sqrt{5}\text{ V}$. $\blacksquare$

*Nhận xét (Đinh Thị Thái Quỳnh).* Các bạn giải đúng và chặt chẽ đến từ Vĩnh Phúc, Bắc Ninh, Nam Định, Thái Bình, Quảng Ninh, Nghệ An, Bình Phước.
