---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/220 – Bài T10/220 và L1/220 – L2/220)"
slug: "02-giai-bai-ky-truoc-220"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 224
month: "02"
year: 1996
magazine_pages: "3–9"
pages: "3–9"
lang: vi
permalink: /thtt/224/02-giai-bai-ky-truoc-220/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 224">
</figure>

## Bài T1/220

**Đề bài.** Các số nguyên dương $a, b, c, d$ thỏa mãn hệ thức $ab = cd$. Chứng minh rằng số $a^{1994} + b^{1994} + c^{1994} + d^{1994}$ là hợp số.

**Lời giải.** Giả sử $q = (a, c)$. Ta có:
$$a = q a_1, \quad c = q c_1 \quad \text{với } (a_1, c_1) = 1.$$
Vì $ab = cd \Rightarrow q a_1 b = q c_1 d \Rightarrow a_1 b = c_1 d$.

Vì $(a_1, c_1) = 1 \Rightarrow b \;\vdots\; c_1$, tức là $b = c_1 k$ ($k \in \mathbb{N}^*$), do đó $d = a_1 k$. Ta có:
$$A = a^m + b^m + c^m + d^m = q^m a_1^m + c_1^m k^m + q^m c_1^m + a_1^m k^m = (a_1^m + c_1^m)(k^m + q^m).$$

Vì $a_1, c_1, k, q \in \mathbb{N}^*$ nên dễ thấy $A$ là hợp số với mọi $m \in \mathbb{N}^*$. Đặc biệt coi $m = 1994$.

**Nhận xét.**
a) Bài này được rất đông các bạn tham gia giải. Một số lời giải tốt tiêu biểu: Bùi Duy Hùng (8T Bỉm Sơn, Thanh Hóa), Nguyễn Thu Trang (9T Bắc Giang, Hà Bắc), Nguyễn Bá Vương (9A Tam Đảo, Vĩnh Phú), Hà Mạnh Hùng (9T Ý Yên, Nam Hà), Trần Tuấn Cường (9T Trần Đăng Ninh, Nam Định), Phạm Trung Kiên (9CT Tam Điệp, Ninh Bình), Lê Phú Thành (chuyên Lê Khiết, Quảng Ngãi), Đào Phương Bắc (8A Bế Văn Đàn, Hà Nội)...

b) Đáng tiếc có một số bạn mắc phải những sai lầm cơ bản. Chẳng hạn: từ $n \;\vdots\; c$, $n \;\vdots\; a$, $n \;\vdots\; c$ suy ra $n \;\vdots\; ac$. Hoặc có bạn đặt $\dfrac{a}{c} = \dfrac{d}{b} = k \in \mathbb{Q}$ và viết $A = a^{1994} + b^{1994} + c^{1994} + d^{1994} = (k^{1994} + 1)(c^{1994} + d^{1994})$, từ đó kết luận số $A$ là hợp số!

*Đặng Hùng Thắng*

## Bài T2/220

**Đề bài.** Có tồn tại hay không $3$ số khác nhau $a, b, c$ thỏa mãn đẳng thức:
$$(a - b)^5 + (b - c)^5 + (c - a)^5 = 0.$$

**Lời giải** *(của Đoàn Minh Khoa, 8T, NK Vũ Thư, Thái Bình)*.  
Đặt $x = a - b$, $y = b - c$, $z = c - a \Rightarrow x + y = -z$. Ta có:
$$\begin{aligned}
P &= (a - b)^5 + (b - c)^5 + (c - a)^5 = x^5 + y^5 - (x + y)^5 \\
  &= -5xy(x^3 + 2x^2 y + 2xy^2 + y^3) \\
  &= -5xy(x + y)(x^2 + xy + y^2) \\
  &= 5xyz(x^2 + xy + y^2) \\
  &= 5xyz\left[\left(x + \frac{y}{2}\right)^2 + \frac{3y^2}{4}\right]. \tag{1}
\end{aligned}$$

Với giả thiết $a, b, c$ là ba số khác nhau thì $x \ne 0, y \ne 0, z \ne 0$ nên từ $(1)$ ta thấy $P \ne 0$. Vậy không tồn tại ba số $a, b, c$ khác nhau để cho $(a - b)^5 + (b - c)^5 + (c - a)^5 = 0$.

**Nhận xét.** Rất nhiều bạn giải được bài này; các lời giải tốt tiêu biểu có Nguyễn Thu Hằng (9T NK Bắc Ninh), Phùng Đức Dũng (9T NK Bắc Giang), Bùi Đăng Quang (Chuyên Tam Đảo), Đào Thế Vũ (8A1 Giảng Võ, Hà Nội), Tạ Thành Định (9T NK Trần Phú, Hải Phòng), Đoàn Minh Khoa (8T NK Vũ Thư, Thái Bình), Nguyễn Văn Trung (8T Trần Đăng Ninh, Nam Định), Hồ Sỹ Ngọc (9T NK Vinh, Nghệ An), Đoàn Thị Xuân Vinh (9L Trưng Vương, Đà Nẵng), Trương Văn Viên (9T Lê Quý Đôn, Long Khánh, Đồng Nai)...

*Tổ Nguyên*

## Bài T3/220

**Đề bài.** Tìm bộ ba số nguyên không âm $x, y, z$ sao cho:
$$3x^2 + 54 = 2y^2 + 4z^2 \tag{1}$$
$$5x^2 + 74 = 3y^2 + 7z^2 \tag{2}$$
và tổng $x + y + z$ bé nhất.

**Lời giải.** Nhân hai vế của $(1)$ với $5$, của $(2)$ với $3$ rồi trừ chúng vế với vế, được:
$$48 = y^2 - z^2 = (y + z)(y - z). \tag{3}$$

Do hiệu $(y + z) - (y - z) = 2z$ là số chẵn theo $(3)$ tích của chúng chẵn nên cả hai đều chẵn. Do đó, từ $(3)$, ta có cặp số $(y + z; y - z)$ chỉ có thể là $(24; 2)$, $(12; 4)$, $(8; 6)$. Suy ra các giá trị tương ứng của $x$ là $16$; $\sqrt{16} = 4$; $4$ và bộ ba số thỏa mãn điều kiện của bài toán là $(4; 7; 1)$.

**Nhận xét.** Có 157 bài giải trong đó có 146 bài giải đúng. Một số lời giải tốt tiêu biểu: Bùi Đăng Quang (9A chuyên Tam Đảo, Vĩnh Phú), Hoàng Thị Hà (8 toán NK Bỉm Sơn, Thanh Hóa), Phạm Trung Kiên (9CT Đông Giao – Tam Điệp, Ninh Bình), Đinh Cao Cường (8 chuyên Quảng Trạch, Quảng Bình), Lương Tiến Thành (9 PTNK Marie Curie, Hà Nội), Đỗ Thị Hòa Nhã (PTNK Thái Nguyên, Bắc Thái), Trần Tất Đạt (8A Chu Văn An, Hà Nội), Đỗ Minh Châu (9T chuyên Đông Anh, Hà Nội)...

*Đặng Viễn*

## Bài T4/220

**Đề bài.** Cho đường tròn $(O)$ với hai đường kính $AB, CD$ vuông góc với nhau. $P$ là một điểm bất kì trên cung nhỏ $\overparen{AD}$. Nối $CP, BP$ cắt $OA, OD$ tương ứng tại các điểm $M, N$. Chứng minh rằng tích $\dfrac{OM}{MA} \cdot \dfrac{ON}{ND}$ là một hằng số.

**Lời giải.** Gọi $r$ là bán kính đường tròn $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-01-t4-220.svg' | relative_url }}" alt="Hình vẽ Bài T4/220 — Đường tròn (O) với hai đường kính vuông góc AB, CD">
  <figcaption>Hình vẽ Bài T4/220</figcaption>
</figure>

Từ các cặp tam giác đồng dạng (g.g): $\triangle CAM \sim \triangle CPA$ và $\triangle COM \sim \triangle CPD$, ta có:
$$AM = \frac{CA \cdot PA}{CP} \quad \text{và} \quad OM = \frac{PD \cdot CO}{CP},$$
do đó:
$$\frac{OM}{MA} = \frac{PD \cdot CO}{CA \cdot PA} = \frac{r \cdot PD}{CA \cdot PA}.$$

Chứng minh tương tự, ta cũng có:
$$\frac{ON}{ND} = \frac{r \cdot PA}{BD \cdot PD}.$$

Từ đó ta có:
$$\frac{OM}{AM} \cdot \frac{ON}{ND} = \frac{r \cdot PD}{CA \cdot PA} \cdot \frac{r \cdot PA}{BD \cdot PD} = \frac{r^2}{BD \cdot CA} = \frac{r^2}{BD^2} = \frac{r^2}{2r^2} = \frac{1}{2}.$$
Suy ra điều phải chứng minh.

**Nhận xét.** Có 108 bài giải, tất cả đều giải đúng. Các lời giải tốt tiêu biểu: Ngô Hồng Hải (9D NK TP Thanh Hóa), Nguyễn Khánh Hòa (9 Toán NK Kiến Xương, Thái Bình), Võ Trần Nguyên Lộc (9 Toán Chuyên Lê Khiết, Quảng Ngãi), Võ Trần Cương (8 Toán Trần Đăng Ninh, Nam Định), Mai Tùng Sơn (9 TNK Hà Tĩnh), Lê Huy Bình (9T Lam Sơn, Thanh Hóa), Nguyễn Long Khánh (9A Lương Văn Chánh, Phú Yên)...

*Đặng Viễn*

## Bài T5/220

**Đề bài.** Cho tam giác $ABC$, ba đường phân giác trong của các góc $A, B, C$ cắt các cạnh $BC, CA, AB$ của tam giác lần lượt ở $D, E, F$. Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ đều là $S_{DEF} = \dfrac{1}{4} S_{ABC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-02-t5-220.svg' | relative_url }}" alt="Hình vẽ Bài T5/220 — Tam giác ABC và tam giác DEF tạo bởi chân ba đường phân giác">
  <figcaption>Hình vẽ Bài T5/220</figcaption>
</figure>

**Lời giải.** Ta có:
$$\frac{S_{AEF}}{S_{AEB}} = \frac{AF}{AB}; \qquad \frac{S_{AEB}}{S_{ABC}} = \frac{AE}{AC}.$$
Suy ra:
$$\frac{S_{AEF}}{S_{ABC}} = \frac{AE \cdot AF}{AB \cdot AC} = \frac{AE \cdot AF}{bc}.$$

Mặt khác $BE$ là phân giác nên $\dfrac{AE}{EC} = \dfrac{AB}{BC}$ hay $\dfrac{AE}{AE + EC} = \dfrac{AB}{AB + BC} \Rightarrow \dfrac{AE}{AC} = \dfrac{AB}{AB + BC} \Rightarrow AE = \dfrac{bc}{a + c}$. Tương tự $AF = \dfrac{bc}{a + b}$. Do đó:
$$\frac{S_{AEF}}{S_{ABC}} = \frac{AE \cdot AF}{bc} = \frac{b^2 c^2}{(c + a)(a + b)bc} = \frac{bc}{(a + c)(a + b)}.$$

Tương tự có:
$$\frac{S_{DEC}}{S_{ABC}} = \frac{ab}{(b + c)(c + a)}; \qquad \frac{S_{BDF}}{S_{ABC}} = \frac{ac}{(a + b)(b + c)}.$$

Do đó:
$$\frac{S_{AEF} + S_{BDF} + S_{DEC}}{S_{ABC}} = \frac{ab(a + b) + bc(b + c) + ac(a + c)}{(a + b)(b + c)(c + a)}.$$

Như vậy $S_{DEF} = \dfrac{1}{4} S_{ABC}$ khi và chỉ khi:
$$\begin{aligned}
\frac{ab(a + b) + bc(b + c) + ac(a + c)}{(a + b)(b + c)(c + a)} &= \frac{3}{4} \\
\Leftrightarrow 4\bigl[ab(a + b) + bc(b + c) + ac(a + c)\bigr] &= 3(a + b)(a + c)(b + c) \\
\Leftrightarrow b(a - c)^2 + a(b - c)^2 + c(a - b)^2 &= 0 \Leftrightarrow a = b = c \quad (\text{đpcm}).
\end{aligned}$$

**Nhận xét.** Rất nhiều bạn có lời giải tốt, tiêu biểu như Bùi Văn Huấn (9T Chuyên Lạc Sơn, Hòa Bình), Đỗ Thị Hòa Nhã (PTNK Thái Nguyên), Đào Mạnh Thắng (9B Chuyên Việt Trì), Khúc Tuấn Việt (8A1 Hải Phòng), Trần Đại Nghĩa (9 NK Phù Tiên), Nguyễn Kim Cương (9T NK Kiến Xương), Nguyễn Hoài (8A1 Chu Văn An, Hà Nội), Đàm Mạnh Tuấn (8A NK Hà Trung), Nguyễn Hoàng Lộc (THPT Lê Hồng Phong, TP Hồ Chí Minh)...

*Vũ Kim Thủy*

## Bài T6/220

**Đề bài.** Cho trước số nguyên tố $p$ và số nguyên dương $a$ với $a \le p - 1$. Giả sử $A = \displaystyle\sum_{k=0}^{p-1} a^k$. Chứng minh rằng với mọi ước nguyên tố $q$ của $A$ ta đều có $q - 1 \;\vdots\; p$.

**Lời giải.** Hầu hết các bạn đều nhận thấy nếu $a = 1$ thì $A = p$, do đó kết luận trên không đúng. Vậy cần giả thiết $a > 1$.

**Cách 1** *(của bạn Cao Thế Anh, 11CT Quốc học Huế)*.  
Ta có $A = \dfrac{a^p - 1}{a - 1}$. Giả sử $q$ là ước nguyên tố của $A$. Khi đó:
$$a^p \equiv 1 \pmod{q}, \tag{1}$$
$$a^{q-1} \equiv 1 \pmod{q} \quad (\text{định lí Fecma}). \tag{2}$$

Gọi $h$ là số nguyên dương bé nhất để $a^h \equiv 1 \pmod{q}$. Nếu $m \in \mathbb{N}^*$ mà $a^m \equiv 1 \pmod{q}$ thì $m \;\vdots\; h$ (thật vậy, nếu $m = ht + s$ với $0 < s < h$ thì $a^s \equiv a^m \equiv 1 \pmod{q}$, trái với cách chọn $h$). Từ điều này và $(1), (2)$ ta suy ra:
$$\begin{cases} p \;\vdots\; h \\ q - 1 \;\vdots\; h. \end{cases}$$

Bài toán được chứng minh nếu ta chỉ ra $p = h$. Thật vậy, vì $p \;\vdots\; h$ nên $p = h$ hoặc $h = 1$. Nếu $h = 1$ suy ra $a \equiv 1 \pmod{q} \Rightarrow A \equiv p \pmod{q}$. Mà $A \equiv 0 \pmod{q}$ nên $p \;\vdots\; q \Rightarrow q = p$, suy ra $a - 1 \;\vdots\; p$. Điều này không xảy ra vì $0 < a - 1 < p$.

**Cách 2** *(của bạn Đoàn Xuân Vinh, 11CT Quốc học Huế)*.  
Trước hết ta chứng minh rằng với $a > 1$ thì $(a^m - 1, \, a^n - 1) = a^{(m, n)} - 1$. Áp dụng điều này ta có:
$$(a^p - 1, \, a^{q-1} - 1) = a^{(p, \, q-1)} - 1.$$
Từ $(1)$ và $(2)$ suy ra $a^{(p, \, q-1)} \equiv 1 \pmod{q}$. Nếu $(q - 1, p) = 1$ thì $a \equiv 1 \pmod{q}$; lí luận như ở Cách 1 ta thấy điều này không xảy ra. Vậy $(q - 1, p) = p$ hay $q - 1 \;\vdots\; p$.

**Nhận xét.** Các bạn có lời giải tốt: Lê Huy Tuệ (10H Vĩnh Phú), Phan Đức Linh (11T Phan Bội Châu, Nghệ An), Hà Duy Hưng (11 Trần Phú, Hải Phòng — giải cả hai cách như trên), Viên Ngọc Quang (10T Lam Sơn, Thanh Hóa), Võ Thị Ly (11T Phú Yên), Phan Linh (10T Amsterdam), Phạm Văn Quốc (10T Lê Hồng Phong, Nam Hà), Nguyễn Chí Dũng (10A ĐHTH), Vũ Duy Tuấn (10A Hà Bắc).

*Đặng Hùng Thắng*

## Bài T7/220

**Đề bài.** Cho $\{a_0, a_2, a_4, a_6, a_8\} = \{1, 3, 5, 7, 9\}$ và $\{a_1, a_3, a_5, a_7, a_9\} = \{-2, -4, -6, -8, -10\}$. Chứng minh rằng phương trình $a_0 x^9 + a_1 x^8 + a_2 x^7 + a_3 x^6 + a_4 x^5 + a_5 x^4 + a_6 x^3 + a_7 x^2 + a_8 x + a_9 = 0$ không thể có $9$ nghiệm thực thuộc đoạn $[-1, 1]$.

**Lời giải** *(của Lưu Đức Cảnh, 9A THCSNK Hà Trung, Thanh Hóa; Phạm Minh Đức, 10T Lam Sơn, Thanh Hóa; Kiều Văn Tỵ, 12A CT ĐHSP Vinh và Nguyễn Anh Hoa, 10A THPT Lê Hồng Phong, Nam Hà)*.  
Giả sử phương trình $P(x) = \displaystyle\sum_{i=0}^{9} a_i x^{9-i} = 0$ có $9$ nghiệm thực $x_1, x_2, \dots, x_9$. Khi đó $P(x)$ có thể được viết dưới dạng:
$$P(x) = a_0 \prod_{i=1}^{9} (x - x_i). \tag{1}$$

Vì $a_0 > 0$ (suy ra từ giả thiết) nên nếu giả sử $x_i \in [-1, 1]\; \forall i = \overline{1, 9}$ thì từ $(1)$ ta sẽ có:
$$P(1) = a_0 \prod_{i=1}^{9} (1 - x_i) \ge 0. \tag{2}$$

Mặt khác, lại có:
$$P(1) = \sum_{i=0}^{9} a_i = (1 + 3 + 5 + 7 + 9) - (2 + 4 + 6 + 8 + 10) = -5 < 0. \tag{3}$$

Mâu thuẫn giữa $(2)$ và $(3)$ cho ta điều phải chứng minh.

**Nhận xét.**
1. Có rất nhiều bạn gửi lời giải cho bài toán. Không ít bạn cho lời giải sai do đã mắc phải một trong các sai lầm sau: hiểu không đúng khái niệm "hai tập hợp bằng nhau" (cho rằng bắt buộc $a_{2i} = 2i + 1$ và $a_{2i+1} = -2(i + 1)$); nêu ra và giải quyết một bài toán khái quát mà bài đã ra không phải là trường hợp riêng; quan niệm không đúng về cách tính số nghiệm của một đa thức (cho rằng $n$ nghiệm phải đôi một khác nhau); nắm không vững tính chất bất đẳng thức.
2. Đa phần trong số các bạn cho lời giải đúng đã giải bằng bất đẳng thức Cauchy kết hợp định lí Vi-ét, hoặc sử dụng định lí cơ bản về số nghiệm của đa thức và định lí Rolle.
3. Nhiều bạn khác cũng có lời giải tốt như Ngô Đức Duy (12CT Trần Phú, Hải Phòng), Phan Linh (10T Amsterdam, Hà Nội), Lê Tuấn Anh (11B CT ĐHTH Hà Nội), Phùng Thanh Tùng (10CT Thị xã Thái Bình), Cao Thế Anh (11CT Quốc học Huế), Lê Quang Nắm (10CT ĐHTH TP Hồ Chí Minh)...
4. Bằng phương pháp của Lời giải đã trình bày ở trên, dễ dàng chứng minh được *khẳng định khái quát sau*: "Cho $n \in \mathbb{N}^*$ và $n + 1$ số thực $a_i$ ($i = \overline{0, n}$) thỏa mãn điều kiện $a_0 \displaystyle\sum_{i=0}^{n} a_i < 0$. Khi đó phương trình $\displaystyle\sum_{i=0}^{n} a_i x^{n-i} = 0$ không thể có $n$ nghiệm thực $\in (-\infty, 1]$." *(Bạn Phùng Thanh Tùng đã đặt ra bài toán trên và giải bằng định lí Rolle).*
5. Có một bạn đã đặt ra bài toán khái quát: "Cho $n \in \mathbb{N}^*$ và $2n$ số thực $a_i$ ($i = \overline{1, 2n}$) thỏa mãn đồng thời: (i) $\sum_{i=1}^{2n} a_i \ne 0$, $a_{2j-1} > 0$ và $a_{2j} < 0 \; \forall j = \overline{1, n}$; (ii) $a_1 \ge 1, a_{2n-1} \le 2n$ và $a_{2n} \le -1$. Chứng minh phương trình $\sum_{i=1}^{2n} a_i x^{2n-i} = 0$ không thể có $2n - 1$ nghiệm thực." Dễ thấy bài toán đặt ra là sai (chẳng hạn với $n = 1, a_1 = 1, a_2 = -5$); tuy nhiên bài toán sẽ trở thành đúng nếu thay các điều kiện "$n \in \mathbb{N}^*$", "$a_{2n-1} \le 2n$" tương ứng bởi "$n \in \mathbb{N}^* \setminus \{1\}$", "$a_{2n-1} \le 2n - 1$".

*Nguyễn Khắc Minh*

## Bài T8/220

**Đề bài.** Cho số nguyên dương $n$. Xét các số dương $x, y, z$ thỏa mãn điều kiện $x^2 + y^2 + z^2 = 1$. Tìm giá trị nhỏ nhất của biểu thức:
$$\frac{x}{1 - x^{2n}} + \frac{y}{1 - y^{2n}} + \frac{z}{1 - z^{2n}}. \tag{1}$$

**Lời giải** *(của đa số các bạn)*.  
Xét hàm số $f(t) = t(1 - t^{2n})$, $t \in (0, 1)$. Khi đó:
$$f'(t) = -(2n + 1)t^{2n} + 1; \qquad f'(t) = 0 \Leftrightarrow t = \frac{1}{\sqrt[2n]{2n + 1}}.$$
$f'(t)$ đổi dấu từ $(+)$ sang $(-)$ qua nghiệm này, vậy với $0 < x, y, z < 1$ thì:
$$\frac{1}{x(1 - x^{2n})} \ge \frac{(2n + 1)\sqrt[2n]{2n + 1}}{2n}, \quad \frac{1}{y(1 - y^{2n})} \ge \frac{(2n + 1)\sqrt[2n]{2n + 1}}{2n}, \quad \frac{1}{z(1 - z^{2n})} \ge \frac{(2n + 1)\sqrt[2n]{2n + 1}}{2n}.$$

Do đó:
$$\begin{aligned}
\frac{x}{1 - x^{2n}} + \frac{y}{1 - y^{2n}} + \frac{z}{1 - z^{2n}}
&= \frac{x^2}{x(1 - x^{2n})} + \frac{y^2}{y(1 - y^{2n})} + \frac{z^2}{z(1 - z^{2n})} \\
&\ge \frac{(x^2 + y^2 + z^2)\cdot (2n + 1)\sqrt[2n]{2n + 1}}{2n} = \frac{(2n + 1)\sqrt[2n]{2n + 1}}{2n}.
\end{aligned}$$

Dấu "=" xảy ra khi và chỉ khi $n = 1$, $x = y = z = \dfrac{1}{\sqrt{3}}$.

**Nhận xét.** Như vậy, tất cả các lời giải gửi về tòa soạn đều mới chỉ giải quyết được một phần của bài ra: tìm giá trị nhỏ nhất của biểu thức $(1)$ ứng với $n = 1$. Tòa soạn mong nhận được các lời giải hoàn chỉnh của các bạn cho các trường hợp $n > 1$. Đó là một vấn đề khó, đòi hỏi biết vận dụng thành thạo các kĩ thuật so sánh đối với hàm lồi và hàm lõm trong một khoảng cho trước. Trình tự giải đó có thể mô tả ngắn gọn theo các bước sau đây:

1. *Tuyến tính hóa:* Phát biểu lại bài toán: Cho số nguyên $n > 1$. Xét các số dương $x, y, z$ thỏa mãn điều kiện $x + y + z = 1$. Tìm giá trị nhỏ nhất của biểu thức:
$$T = \frac{\sqrt{x}}{1 - x^n} + \frac{\sqrt{y}}{1 - y^n} + \frac{\sqrt{z}}{1 - z^n}. \tag{2}$$
2. Xét hàm số $f(t) = \dfrac{\sqrt{t}}{1 - t^n}$, $t \in (0, 1)$. Khi đó:
$$f'(t) = (1 - t^n)^{-2}\left(\frac{1}{2}t^{-\frac{1}{2}} + \left(n - \frac{1}{2}\right)t^{n - \frac{1}{2}}\right),$$
$$f''(t) = (1 - t^n)^{-3} t^{-\frac{3}{2}}(t^n + 1)\left(\left(n^2 - \frac{1}{4}\right)t^n - \frac{1}{4}\right).$$
3. *Tính đối xứng:* Không mất tính tổng quát, có thể coi $1 > x \ge y \ge z > 0$. Vậy $x \ge \dfrac{1}{3} \ge z$.
4. Với $f''\left(\dfrac{1}{3}\right) < 0$ thì giá trị nhỏ nhất của $T$ chỉ có thể đạt ở vị trí cực biên (có ít nhất $1$ giá trị bằng $0$, chẳng hạn $z = 0$). Khi đó, bài toán đã cho sẽ không có giá trị nhỏ nhất.

Hi vọng các bạn sẽ cho được lời giải chính xác của bài toán trên ứng với $n > 1$. Chúc các bạn thành công.

*Nguyễn Văn Mậu*

## Bài T9/220

**Đề bài.** Kí hiệu $l_a, l_b, l_c$; $m_a, m_b, m_c$ và $h_a, h_b, h_c$ tương ứng là độ dài các đường phân giác trong, các đường trung tuyến và các đường cao được kẻ tới các cạnh $a, b, c$ của một tam giác. Chứng minh rằng:
$$\frac{m_a}{h_b + l_b} + \frac{m_b}{h_c + l_c} + \frac{m_c}{h_a + l_a} \ge \frac{3}{2}.$$

**Lời giải** *(của đa số các bạn)*.  
Trước hết, ta chứng minh nhận xét sau đây: Trong mọi tam giác, đường phân giác của mỗi góc nằm trong góc tạo bởi đường cao và đường trung tuyến phát xuất từ cùng một đỉnh. Điều đó có nghĩa là chân đường phân giác (trong) của một góc nằm trong đoạn nối chân đường cao và chân đường trung tuyến phát xuất từ cùng một đỉnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-03-t9-220.svg' | relative_url }}" alt="Hình vẽ Bài T9/220 — Đường cao AH, phân giác AP và trung tuyến AM trong tam giác ABC nội tiếp đường tròn">
  <figcaption>Hình vẽ Bài T9/220</figcaption>
</figure>

Dựng đường tròn ngoại tiếp tam giác $ABC$, kéo đường phân giác $AP$ gặp đường tròn ở $N$, thế thì $N$ là trung điểm của cung $\overparen{BC}$ và do đó $MN \perp BC$ ở trung điểm $M$ của cạnh $BC$, hay là $AH \parallel MN$. Suy ra $P$ nằm trong đoạn $HM$ và do đó $AH \le AP \le AM$, nghĩa là $h_a \le l_a \le m_a$.

Từ đó ta được $h_a + l_a \le 2m_a$. Chứng minh tương tự: $h_b + l_b \le 2m_b$, $h_c + l_c \le 2m_c$. (Để ý rằng $h_i + l_i = 2m_i \Leftrightarrow h_i = l_i = m_i \Leftrightarrow \triangle A_1 A_2 A_3$ cân ở đỉnh $A_i$).

Suy ra $\dfrac{m_a}{h_b + l_b} \ge \dfrac{m_a}{2m_b}$ và hai bất đẳng thức nữa tương tự. Cộng vế đối vế các bất đẳng thức đó, ta được:
$$\frac{m_a}{h_b + l_b} + \frac{m_b}{h_c + l_c} + \frac{m_c}{h_a + l_a} \ge \frac{1}{2}\left(\frac{m_a}{m_b} + \frac{m_b}{m_c} + \frac{m_c}{m_a}\right) \ge \frac{1}{2} \cdot 3\sqrt[3]{\frac{m_a}{m_b} \cdot \frac{m_b}{m_c} \cdot \frac{m_c}{m_a}} = \frac{3}{2}$$
(áp dụng bất đẳng thức Côsi cho ba số dương). Dấu đẳng thức xảy ra khi và chỉ khi tam giác là đều.

**Nhận xét.**
1) Cũng có nhiều bạn sử dụng công thức tính đường trung tuyến và đường phân giác theo các cạnh của tam giác:
$$m_a = \frac{1}{2}\sqrt{2(b^2 + c^2) - a^2} \ge \sqrt{p(p - a)}, \qquad l_a = \frac{2}{b + c}\sqrt{p(p - a)bc} \le \sqrt{p(p - a)}.$$
2) Cách giải nào cũng đều phải sử dụng bất đẳng thức Côsi cho ba số dương, tuy nhiên cách giải nêu trên chỉ sử dụng tính chất (định tính) của các đường cao, phân giác và trung tuyến mà thôi ($h_i \le l_i \le m_i$).
3) Một số lời giải tốt tiêu biểu: Đào Mạnh Thắng (9B chuyên Việt Trì), Nguyễn Quang Hải (12 chuyên toán PTTH Hùng Vương, Vĩnh Phú), Nguyễn Thu Thủy (10 chuyên toán Lê Hồng Phong, Nam Hà), Đỗ Hồng Sơn (10T Lam Sơn), Đoàn Xuân Vinh (11 toán Quốc học Huế), Lê Tuấn Anh và Trần Hải Sơn (11 chuyên toán ĐHTH Hà Nội), Nguyễn Ngọc Tùng (11 chuyên lí Đào Duy Từ, Quảng Bình)...

*Nguyễn Đăng Phát*

## Bài T10/220

**Đề bài.** Tìm điều kiện mà tứ diện trực tâm $ABCD$ phải thỏa mãn để $A'B'C'D'$ là một tứ diện đều, trong đó $A', B', C'$ và $D'$ lần lượt là các điểm đối xứng của $A, B, C$ và $D$ qua các mặt $(BCD), (CDA), (DAB)$ và $(ABC)$.

**Lời giải.**

**1) Điều kiện cần.** Gọi $H$ là trực tâm của tứ diện $ABCD \Rightarrow DC \perp (HAB) \Rightarrow DC \perp A'B'$ (do $A'B' \subset (HAB)$), mà $A'B' \perp C'D'$ nên nếu $DC \cap C'D' \ne \emptyset$ thì $A'B' \perp (DC, C'D') \Rightarrow A'B' \perp (HDC)$, mà $AB \perp (HDC) \Rightarrow A'B' \parallel AB$.

Vậy ta có:
$$DC \parallel D'C' \quad \text{hoặc} \quad AB \parallel A'B'. \tag{1}$$
Tương tự:
$$DA \parallel D'A' \quad \text{hoặc} \quad BC \parallel B'C', \tag{2}$$
$$DB \parallel D'B' \quad \text{hoặc} \quad CA \parallel C'A'. \tag{3}$$

Kết hợp $(1), (2), (3)$ ta được hai trường hợp đại diện (6 khả năng nữa thực chất cũng tương tự):
$$DC \parallel D'C', \; DA \parallel D'A', \; DB \parallel D'B' \tag{*}$$
hoặc
$$AB \parallel A'B', \; BC \parallel B'C', \; CA \parallel C'A'. \tag{*'}$$

Từ $(*)$ suy ra $(\widehat{ADB}, \widehat{BDC}, \widehat{CDA}) \in \{(60^\circ, 60^\circ, 60^\circ); (60^\circ, 120^\circ, 120^\circ); (120^\circ, 60^\circ, 120^\circ); (120^\circ, 120^\circ, 60^\circ)\}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-04-t10-220-h12.svg' | relative_url }}" alt="Hình 1 và Hình 2 Bài T10/220 — Xét các trường hợp của tứ diện trực tâm ABCD">
  <figcaption>Hình 1 và Hình 2 — Minh họa lời giải Bài T10/220</figcaption>
</figure>

- **TH1.** $(\widehat{ADB}, \widehat{BDC}, \widehat{CDA}) = (60^\circ, 60^\circ, 60^\circ)$ *(xem Hình 1)*. Gọi $K$ là hình chiếu vuông góc của $C$ xuống mặt phẳng $(DAB)$. Vì $\widehat{ADC} = \widehat{BDC}$ nên $DK$ là phân giác góc $\widehat{ADB}$, mà $DK \perp AB \Rightarrow \triangle DAB$ cân tại $D$, lại có $\widehat{ADB} = 60^\circ \Rightarrow \triangle DAB$ đều. Tương tự với các tam giác $DBC, DCA$, ta kết luận $DABC$ là tứ diện đều.
- **TH2.** $\widehat{ADB} = 60^\circ$, $\widehat{BDC} = \widehat{CDA} = 120^\circ$ *(xem Hình 2)*. Tương tự TH1 ta cũng suy ra $\triangle DAB$ đều $\Rightarrow$ trung tuyến $BM$ của $\triangle DBA$ cũng là đường cao của tam giác ấy $\Rightarrow BM \perp DA$, mà $DA \perp BC \Rightarrow AD \perp (BCM) \Rightarrow CM \perp DA$. Điều này mâu thuẫn với sự kiện $\widehat{CDA} = 120^\circ > 90^\circ$. Hai trường hợp còn lại cũng dẫn đến mâu thuẫn.

Từ $(*') \Rightarrow \triangle ABC$ đều, mà hình chiếu của $D$ xuống mặt phẳng $(ABC)$ chính là trực tâm của $\triangle ABC$ (và cũng là tâm đường tròn ngoại tiếp) nên $D.ABC$ là hình chóp tam giác đều $\Rightarrow \triangle ABC$ và $\triangle A'B'C'$ có cùng trục là $DD'$ *(xem Hình 3)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-05-t10-220-h3.svg' | relative_url }}" alt="Hình 3 Bài T10/220 — Hệ trục tọa độ Oxy cho hình chóp tam giác đều D.ABC">
  <figcaption>Hình 3 — Hệ trục tọa độ Oxy cho trường hợp (*')</figcaption>
</figure>

Gọi $O$ là tâm của $\triangle ABC$, dựng hệ trục tọa độ $Oxy$ như Hình 3. Gọi $N$ là trung điểm của $BC$. Đặt $ON = 1$, $OA = 2$, $OD = x > 0 \Rightarrow A(-2, 0)$, $D(0, x)$, $D'(0, -x)$, $N(1, 0)$, suy ra:
$$A'\left(\frac{4x^2 - 2}{1 + x^2}, \; \frac{6x}{1 + x^2}\right).$$

Vì $D'A'B'C'$ là tứ diện đều có trục là $Oy$ nên ta có $D'O' = \sqrt{2}\,A'O'$ (trong đó $O'$ là tâm của $\triangle A'B'C'$). Mà:
$$D'O' = x + \frac{6x}{1 + x^2} = \frac{x(x^2 + 7)}{1 + x^2}, \qquad A'O' = \left|\frac{4x^2 - 2}{1 + x^2}\right|.$$
Do đó:
$$\frac{x(x^2 + 7)}{x^2 + 1} = \sqrt{2}\left|\frac{4x^2 - 2}{x^2 + 1}\right| \Leftrightarrow x^2(x^4 + 14x^2 + 49) = 2(16x^4 - 16x^2 + 4).$$

Đặt $t = x^2 > 0$, ta có:
$$t^3 - 18t^2 + 81t - 8 = 0.$$
Giải ra $t_1 = 8$, $t_2 = 5 + \sqrt{24}$, $t_3 = 5 - \sqrt{24}$, suy ra $x_1 = 2\sqrt{2}$, $x_2 = \sqrt{5 + \sqrt{24}}$, $x_3 = \sqrt{5 - \sqrt{24}}$.

Vậy tứ diện $DABC$ phải là một trong ba loại tứ diện sau đây:
- Tứ diện đều;
- Hình chóp tam giác đều mà tỉ số giữa đường cao $h$ và bán kính $R$ của đường tròn ngoại tiếp đáy bằng:
$$\frac{h}{R} = k = \frac{1}{2}\sqrt{5 \pm 2\sqrt{6}}.$$

**2) Điều kiện đủ.** Thử trực tiếp dễ thấy điều kiện vừa nói trên đây (điều kiện cần) cũng là điều kiện đủ.

**Nhận xét.**
1) Chưa có bạn nào giải được trọn vẹn; hầu hết chỉ tìm được một điều kiện đủ: $ABCD$ là tứ diện đều!
2) Bài toán trên đây là bài toán tương tự trong hình học không gian của một trong 6 bài toán trong kì thi chọn học sinh giỏi toán lớp 12 toàn quốc, tháng 3/1994 (tam giác được thay bằng tứ diện trực tâm). Nếu không giới hạn $ABCD$ là tứ diện trực tâm thì bài toán trở nên phức tạp hơn rất nhiều.

## Bài L1/220

**Đề bài.** Hệ vật được bố trí như hình vẽ. Các vật $A, B, C$ lần lượt có khối lượng là $m_1 = 0{,}4\text{ kg}$; $m_2 = 1\text{ kg}$; $m_3 = 1\text{ kg}$. Hệ số ma sát giữa $B$ và $C$: $k = 0{,}3$. Ma sát giữa $C$ và sàn, ma sát ở các ròng rọc được bỏ qua. Dây nối không giãn. Thả tay khỏi $A$ cho hệ vật chuyển động. Tìm gia tốc mỗi vật.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-06-l1-220.svg' | relative_url }}" alt="Hình vẽ Bài L1/220 — Hệ vật A, B, C với ròng rọc">
  <figcaption>Hình vẽ Bài L1/220</figcaption>
</figure>

**Hướng dẫn giải.** Khi hệ vật chuyển động, vật $A$ vừa bị tụt xuống, vừa bị $C$ kéo theo phương nằm ngang, vì thế dây treo vật $A$ bị lệch về phía sau một góc $\alpha$. Viết phương trình của định luật Niutơn II cho từng vật, và chiếu lên phương nằm ngang và phương thẳng đứng, ta có:

- Với vật $A$ ($T$ là lực căng của dây):
$$T\sin\alpha = m_1 a_{1x}, \tag{1}$$
$$T\cos\alpha - m_1 g = -m_1 a_{1y}. \tag{2}$$
- Với vật $B$:
$$T - k m_2 g = m_2 a_2. \tag{3}$$
- Với vật $C$:
$$k m_2 g = m_3 a_3 \Rightarrow a_3 = 3\text{ m/s}^2.$$

Ngoài ra $\vec{a}_1 = \vec{a}_2 + \vec{a}_3$ (4). Chiếu $(4)$ lên hai phương, chú ý đến $(1), (2), (3)$ và thay số, rút ra $\tan\alpha = 0{,}3 \Rightarrow \alpha = 16^\circ 32'$. Từ đó suy ra:
$$a_1 = \sqrt{a_{1x}^2 + a_{1y}^2} = 2{,}87\text{ m/s}^2 = a_2.$$

**Nhận xét.** Bài giải của các em gửi đến đều không có đầy đủ đáp số đúng, nguyên nhân là không phân tích đủ lực tác dụng lên mỗi vật và có nhầm lẫn trong phép tính số.

*Mai Anh*

## Bài L2/220

**Đề bài.** Cho mạch điện như hình vẽ, trong đó $E_1 = 15\text{ V}$, $r_1 = 4\,\Omega$, $R_A = 0$, $R_V = \infty$. Trong hộp kín có một điện trở $R = 1\,\Omega$ và một nguồn điện có suất điện động $E_2$, điện trở trong $r_2 = 3\,\Omega$. Ampe kế chỉ $2\text{ A}$. Tính $E_2$ và số chỉ vôn kế.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-07-l2-220-de.svg' | relative_url }}" alt="Sơ đồ mạch điện đề bài L2/220">
  <figcaption>Sơ đồ mạch điện Bài L2/220</figcaption>
</figure>

**Hướng dẫn giải.** Vì đã khẳng định trong hộp kín có nguồn $E_2$ và điện trở $R$, nên (chú ý rằng $E_2$ không thể có suất điện động quá lớn) có thể có các trường hợp: $E_2$ mắc nối tiếp với $R$ và $E_2$ mắc song song với $R$. Áp dụng định luật Ôm sẽ thấy có $3$ trường hợp như hình vẽ dưới đây:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-08-l2-220-giai.svg' | relative_url }}" alt="Ba trường hợp sơ đồ mạch điện lời giải Bài L2/220">
  <figcaption>Ba trường hợp cấu tạo mạch trong hộp kín (Bài L2/220)</figcaption>
</figure>

1. **$E_2$ mắc nối tiếp với $R$, dòng điện $2\text{ A}$ đi ra từ cực dương của $E_1$:** $E_2 = 1\text{ V}$, vôn kế chỉ $7\text{ V}$.
2. **$E_2$ mắc nối tiếp với $R$, dòng điện $2\text{ A}$ đi vào cực dương của $E_1$:** $E_2 = 31\text{ V}$, vôn kế chỉ $23\text{ V}$.
3. **$E_2$ mắc song song với $R$:** dòng qua $E_1$ là $2\text{ A}$, dòng qua $E_2$ là $5\text{ A}$, dòng qua $R$ là $7\text{ A}$; thu được $E_2 = 22\text{ V}$, vôn kế chỉ $7\text{ V}$.

*Mai Anh*
