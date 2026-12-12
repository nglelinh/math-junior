---
layout: thtt_article
title: "Giải bài kỳ trước (T1/490 – T12/490, L1/490 – L2/490)"
slug: 08-giai-bai-ky-truoc-490
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 494
month: "08"
year: 2018
magazine_pages: "20–29"
pages: [24, 25, 26, 27, 28, 29, 30, 31, 32, 33]
lang: vi
permalink: /thtt/494/08-giai-bai-ky-truoc-490/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/490

**Đề bài.** *Cho số tự nhiên $a$ nguyên tố cùng nhau với $210$. Biết rằng khi chia $a$ cho $210$ thì có số dư $r$ thỏa mãn $1 < r < 120$. Chứng minh rằng $r$ là số nguyên tố.*

**Lời giải.** Theo giả thiết có $a = 210k + r$ với $1 < r < 120$ và $(210, a) = 1$. Giả sử $r$ có ước số nguyên tố $p$ và $r = ps$ với số nguyên dương $s$, ta sẽ chứng minh rằng $p \ge 11$.

Nếu số nguyên tố $p < 11$ và là ước của $r$ thì $p$ chỉ có thể là một trong các số $2, 3, 5, 7$ mà $210 = 2 \cdot 3 \cdot 5 \cdot 7$ nên $p$ là ước của $210$, do đó $p$ là ước của $210k + r = a$, suy ra $p$ là ước số chung của $a$ và $210$, nhưng $(210, a) = 1$ nên điều này không xảy ra, suy ra $p \ge 11$. Từ đó và $r = ps$ thì $11s \le r < 120 < 121$ nên $1 \le s < 11$. Nếu $s$ có ước số nguyên tố $q \le s$ thì $q$ cũng là ước của $r$ nên theo chứng minh trên thì $q \ge 11$, điều này không xảy ra. Vậy $s = 1$ và $r = p$ là số nguyên tố với $11 \le r < 120$. $\blacksquare$

**Nhận xét.** Sau khi suy ra $p \ge 11$, một số bạn khác nêu ra đầy đủ các số $r$ không là bội của một trong các số $2, 3, 5, 7$ là $11; 13; 17; 19; 23; 29; 31; 37; 41; 43; 47; 53; 59; 61; 67; 71; 73; 79; 83; 89; 97; 101; 103; 107; 109; 113$ và các số này đều là số nguyên tố. Cách này dài hơn lập luận nêu trong lời giải trên. *(Nhiều bạn đọc từ Phú Thọ, Nghệ An, Quảng Ngãi có lời giải đúng, lập luận đầy đủ.)*

*VIỆT HẢI*

## Bài T2/490

**Đề bài.** *Cho $a, b, c, d$ khác $0$ thỏa mãn: $b^2 = ac$; $c^2 = bd$; $b^3 + 27c^3 + 8d^3 \neq 0$. Chứng minh rằng:*

$$\frac{a}{d} = \frac{a^3 + 27b^3 + 8c^3}{b^3 + 27c^3 + 8d^3}.$$

*(Lưu ý: Bản in ghi nhầm vế trái là $\dfrac{a}{b}$, trong lời giải chứng minh đúng là $\dfrac{a}{d}$.)*

**Lời giải.** Theo giả thiết $a, b, c, d \neq 0$ nên ta có

$$b^2 = ac \Leftrightarrow \frac{b}{c} = \frac{a}{b} \quad (1) \quad \text{và} \quad c^2 = bd \Leftrightarrow \frac{c}{d} = \frac{b}{c}. \quad (2)$$

Từ (1) và (2) $\Rightarrow \dfrac{a}{b} = \dfrac{b}{c} = \dfrac{c}{d} = \dfrac{3b}{3c} = \dfrac{2c}{2d}$. Suy ra

$$\frac{a}{b} \cdot \frac{b}{c} \cdot \frac{c}{d} = \left(\frac{a}{b}\right)^3 = \left(\frac{3b}{3c}\right)^3 = \left(\frac{2c}{2d}\right)^3 \Rightarrow \frac{a}{d} = \frac{a^3}{b^3} = \frac{27b^3}{27c^3} = \frac{8c^3}{8d^3} = \frac{a^3 + 27b^3 + 8c^3}{b^3 + 27c^3 + 8d^3}. \quad \blacksquare$$

**Nhận xét.** *(Nhiều bạn đọc từ Nghệ An, Thanh Hóa, Quảng Ngãi, Nam Định, Phú Thọ, Hà Nội có lời giải đúng gửi về Tòa soạn.)*

*NGUYỄN THỊ TRƯỜNG*

## Bài T3/490

**Đề bài.** *Tìm tất cả các nghiệm tự nhiên $x, y, z$ của phương trình $3xyz - 5yz + 3x + 3z = 5$.*

**Lời giải.** Ta có

$$\begin{aligned}
&3xyz - 5yz + 3x + 3z = 5 \\
&\Leftrightarrow yz(3x - 5) + (3x - 5) = -3z \\
&\Leftrightarrow (5 - 3x)(yz + 1) = 3z. \quad (1)
\end{aligned}$$

*Cách 1.* Do $x, y, z$ là số tự nhiên nên:

- Nếu $x \ge 2$ thì $5 - 3x < 0$, và $yz + 1 \ge 1$ nên vế trái của (1) là số âm, vế phải của (1) là số tự nhiên. Điều này vô lí. Vậy $x < 2$, mà $x \in \mathbb{N}$ nên $x = 0$ hoặc $x = 1$.
- Nếu $x = 0$ thì từ (1) suy ra

$$5(yz + 1) = 3z \Leftrightarrow z(3 - 5y) = 5. \quad (2)$$

Do $y, z \in \mathbb{N}$ nên $3 - 5y \in \mathbb{Z}$, kết hợp với (2) ta có $3 - 5y \in \mathbb{N}$. Nhận thấy $5 = 5 \cdot 1$ và $(3 - 5y)$ không chia hết cho $5$, nên chỉ xảy ra trường hợp

$$\begin{cases} z = 5 \\ 3 - 5y = 1 \end{cases} \Leftrightarrow \begin{cases} z = 5 \\ y = \dfrac{2}{5} \end{cases} \text{ (loại, vì } y \notin \mathbb{N}\text{).}$$

- Với $x = 1$, thì từ (1) suy ra

$$2(yz + 1) = 3z \Leftrightarrow z(3 - 2y) = 2. \quad (3)$$

Do $y, z \in \mathbb{N}$ nên $3 - 2y \in \mathbb{Z}$, kết hợp với (3) ta có $3 - 2y \in \mathbb{N}$. Nhận thấy $2 = 2 \cdot 1$ và $3 - 2y$ là số lẻ nên chỉ xảy ra trường hợp

$$\begin{cases} z = 2 \\ 3 - 2y = 1 \end{cases} \Leftrightarrow \begin{cases} z = 2 \\ y = 1 \end{cases} \text{ (thỏa mãn } y, z \in \mathbb{N}\text{).}$$

Vậy phương trình có nghiệm tự nhiên duy nhất là $(x; y; z) = (1; 1; 2)$.

*Cách 2.* Do $y, z \in \mathbb{N}$ nên $yz + 1 \in \mathbb{N}^*$, $3z \in \mathbb{N}$. Từ (1) suy ra $5 - 3x = \dfrac{3z}{yz + 1}$; do $5 - 3x \in \mathbb{Z}$ nên $3z \;\vdots\; (yz + 1) \Rightarrow 3yz \;\vdots\; (yz + 1)$, mà

$$3yz = 3(yz + 1) - 3 \Rightarrow 3 \;\vdots\; (yz + 1).$$

Vậy $yz + 1 \in \{1; 3\}$.

- Với $yz + 1 = 1 \Leftrightarrow yz = 0$ thì $y = 0$ hoặc $z = 0$.
  - Với $y = 0$ thì thay vào (1) ta có $3(x + z) = 5 \Rightarrow x + z = \dfrac{5}{3}$ (không thỏa mãn với $x, z \in \mathbb{N}$).
  - Với $z = 0$ thì thay vào (1) ta có $3x = 5 \Leftrightarrow x = \dfrac{5}{3}$ (loại, vì $x \notin \mathbb{N}$).
- Với $yz + 1 = 3 \Leftrightarrow yz = 2$ thì $y = 1; z = 2$ hoặc $y = 2, z = 1$.
  - Với $y = 1, z = 2$ thì thay vào (1) tìm được $x = 1$ (thỏa mãn).
  - Với $y = 2, z = 1$ thì thay vào (1) tìm được $x = \dfrac{4}{3}$ (loại, vì $x \notin \mathbb{N}$).

Vậy phương trình có nghiệm tự nhiên duy nhất là $(x; y; z) = (1; 1; 2)$. $\blacksquare$

**Nhận xét.** Đa số các bạn đều giải theo một trong hai cách trên. *(Tuyên dương các bạn đọc có lời giải đúng từ Hà Tĩnh, Nghệ An, Hà Nội, Phú Thọ, Thanh Hóa, Quảng Ngãi.)*

*PHẠM THỊ BẠCH NGỌC*

## Bài T4/490

**Đề bài.** *Cho nửa đường tròn tâm $O$, đường kính $AB$, bán kính $OD$ vuông góc với $AB$. $C$ là một điểm chạy trên cung $\wideparen{BD}$. $AC$ cắt $OD$ ở $M$. Chứng minh rằng tâm $I$ của đường tròn ngoại tiếp tam giác $DMC$ luôn nằm trên một đường thẳng cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-07-t4-490.svg' | relative_url }}" alt="Nửa đường tròn đường kính AB và tâm I của đường tròn ngoại tiếp tam giác DMC">
<figcaption>Hình vẽ Bài T4/490 (dạng tổng quát).</figcaption>
</figure>

**Lời giải.** Ta xét bài toán tổng quát hơn: *Cho nửa đường tròn tâm $O$ đường kính $AB$. $H$ là điểm cố định trên đoạn $OA$. Điểm $D$ trên nửa đường tròn sao cho $DH \perp AB$. $C$ là điểm di chuyển trên cung $\wideparen{DB}$. $AC$ cắt $DH$ tại $M$. Chứng minh tâm $I$ của đường tròn ngoại tiếp tam giác $DMC$ luôn nằm trên một đường thẳng cố định.*

Ta có:

$$\widehat{MDI} = 90^\circ - \widehat{DCM} = 90^\circ - \widehat{DCA} = 90^\circ - \widehat{DBA} = \widehat{MDB}. \quad (1)$$

Hơn nữa, $\widehat{DCM} < 90^\circ$ nên $I$ và $C$ nằm cùng phía so với $DM$. Kết hợp với (1), suy ra $D, I, B$ thẳng hàng. Vậy $I$ luôn thuộc đường thẳng $DB$ cố định. Bài toán ban đầu là trường hợp riêng của bài toán trên khi $H$ trùng $O$. $\blacksquare$

**Nhận xét.** Ta có $\widehat{DCM} = \widehat{DBA} = \widehat{ADH}$ suy ra $AD$ là tiếp tuyến của đường tròn $(I)$. Mà $DB \perp AD$, nên $I \in DB$. Đây là bài toán không khó và khá quen thuộc. *(Nhiều bạn đọc từ Hà Nội, TP. Hồ Chí Minh, Bắc Ninh, Nghệ An, Ninh Thuận, Bình Phước có lời giải tốt.)*

*NGUYỄN THANH HỒNG*

## Bài T5/490

**Đề bài.** *Cho các số thực $x, y$ thỏa mãn $x^3 + y^3 = 2$. Tìm giá trị nhỏ nhất của biểu thức:*

$$P = x^2 + y^2 + \frac{9}{x + y}.$$

**Lời giải.** ĐK: $x + y \neq 0$.

Vì $x, y$ không thể đồng thời bằng $0$, nên

$$x^2 - xy + y^2 = \left(x - \frac{y}{2}\right)^2 + \frac{3y^2}{4} > 0.$$

Do đó $x^3 + y^3 = (x + y)(x^2 - xy + y^2) = 2 \Rightarrow x + y > 0$.

Mặt khác áp dụng bất đẳng thức Cauchy cho ba số dương, ta có:

- $x^3 + 1 + 1 \ge 3\sqrt[3]{x^3 \cdot 1 \cdot 1} = 3x$, dấu đẳng thức xảy ra khi và chỉ khi $x = 1$;
- $y^3 + 1 + 1 \ge 3\sqrt[3]{y^3 \cdot 1 \cdot 1} = 3y$, dấu đẳng thức xảy ra khi và chỉ khi $y = 1$.

Cộng theo vế của hai bất đẳng thức trên và lưu ý giả thiết $x^3 + y^3 = 2$, ta được

$$6 = x^3 + y^3 + 4 \ge 3(x + y) \Rightarrow 0 < x + y \le 2. \quad (1)$$

Mặt khác ta luôn có $x^2 + y^2 \ge \dfrac{(x + y)^2}{2}$ (2) (dễ thấy bất đẳng thức này tương đương với $(x - y)^2 \ge 0$). Sử dụng (1), (2) và áp dụng bất đẳng thức Cauchy cho ba số dương, ta có:

$$P = x^2 + y^2 + \frac{9}{x + y} \ge \frac{(x + y)^2}{2} + \frac{4}{x + y} + \frac{4}{x + y} + \frac{1}{x + y} \ge 3\sqrt[3]{\frac{(x + y)^2}{2} \cdot \frac{4}{x + y} \cdot \frac{4}{x + y}} + \frac{1}{2} = \frac{13}{2}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $x = y = 1$. Vậy $\min P = \dfrac{13}{2}$ khi $x = y = 1$. $\blacksquare$

**Nhận xét.** Điều quan trọng của bài toán là từ giả thiết $x^3 + y^3 = 2$ suy ra $0 < x + y \le 2$; sau đó tách $P$ và sử dụng bất đẳng thức Cauchy cho ba số dương để suy ra kết quả. Có thể áp dụng bất đẳng thức $4(x^3 + y^3) \ge (x + y)^3$ (bạn đọc tự chứng minh) để có $x + y \le 2$. *(Nhiều bạn đọc từ Bình Phước, Quảng Trị, Bắc Ninh, Thanh Hóa, Phú Thọ, Hà Nội có bài giải tốt.)*

*NGUYỄN ANH DŨNG*

## Bài T6/490

**Đề bài.** *Cho $a, b, c$ là ba số dương thỏa mãn $abc = 1$. Chứng minh rằng:*

$$\frac{1}{a^5 + b^5 + c^2} + \frac{1}{b^5 + c^5 + a^2} + \frac{1}{c^5 + a^5 + b^2} \le 1.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy ta có

$$4a^5 + b^5 \ge 5\sqrt[5]{(a^5)^4 \cdot b^5} = 5a^4b. \quad (1)$$

Tương tự: $a^5 + 4b^5 \ge 5ab^4$. (2)

Cộng theo vế (1) với (2) và sử dụng $abc = 1$ ta có

$$\begin{aligned}
a^5 + b^5 &\ge ab(a^3 + b^3) \\
\Leftrightarrow a^5 + b^5 &\ge \frac{a^3 + b^3}{c} \\
\Leftrightarrow a^5 + b^5 + c^2 &\ge \frac{a^3 + b^3 + c^3}{c} \\
\Leftrightarrow \frac{1}{a^5 + b^5 + c^2} &\le \frac{c}{a^3 + b^3 + c^3}. \quad (3)
\end{aligned}$$

Ta thu được các bất đẳng thức tương tự (3) bằng cách hoán vị $a, b, c$ với nhau và cộng lại theo vế, ta thu được bất đẳng thức sau:

$$\frac{1}{a^5 + b^5 + c^2} + \frac{1}{b^5 + c^5 + a^2} + \frac{1}{c^5 + a^5 + b^2} \le \frac{a + b + c}{a^3 + b^3 + c^3}.$$

Để kết thúc chứng minh, ta chỉ cần chứng minh $a + b + c \le a^3 + b^3 + c^3$ khi $abc = 1$. Thật vậy, áp dụng bất đẳng thức Cauchy, ta có $a^3 + 1 + 1 \ge 3a$, và tương tự $b^3 + 1 + 1 \ge 3b$, $c^3 + 1 + 1 \ge 3c$. Cộng theo vế các bất đẳng thức này, ta có $a^3 + b^3 + c^3 + 6 \ge 3(a + b + c)$. Mặt khác, cũng từ BĐT Cauchy ta có

$$a + b + c \ge 3 \Rightarrow 2(a + b + c) \ge 6,$$

và từ đó suy ra $a + b + c \le a^3 + b^3 + c^3$. $\blacksquare$

**Nhận xét.** *(Đông đảo bạn đọc từ khắp các tỉnh thành trên cả nước có lời giải tốt gửi tới Tạp chí.)*

*VŨ ĐÌNH HÒA*

## Bài T7/490

**Đề bài.** *Xác định số nguyên dương $a, b$ sao cho*

$$\sqrt{8 + \sqrt{32 + \sqrt{768}}} = a\cos\frac{\pi}{b}. \quad (1)$$

**Lời giải.**

*Cách 1.* Đặt $u = \sqrt{8 + \sqrt{32 + \sqrt{768}}}$. Khi đó ta có: $\bigl[(u^2 - 8)^2 - 32\bigr]^2 = 768$.

Đặt $x = \dfrac{u}{4}$, khi đó: $\bigl[(16x^2 - 8)^2 - 32\bigr]^2 = 768$

$$\Leftrightarrow 2\bigl[2(2x^2 - 1)^2 - 1\bigr]^2 - 1 = \frac{1}{2}. \quad (2)$$

Từ (2) suy ra $x^2 < 1$. Đặt $x = \cos t$, khi đó (2) trở thành: $\cos 8t = \cos\dfrac{\pi}{3} \Rightarrow x = \cos\left(\dfrac{\pi}{24} + k\dfrac{\pi}{4}\right)$.

Do đó $\text{VT}(1) = u = 4x = 4\cos\left(\dfrac{\pi}{24} + k\dfrac{\pi}{4}\right)$ với giá trị $k$ nguyên nào đó ta cần tìm.

Gọi $c_k = \cos\left(\dfrac{\pi}{24} + k\dfrac{\pi}{4}\right)$. Dễ thấy rằng:

- Với $k = 1$ suy ra $c_1 < \cos\dfrac{\pi}{4}$, do đó $u = 4c_1 < 2\sqrt{2} = \sqrt{8} < u$: vô lý.
- Với $k \in \{2, 3, 4, 5\}$ suy ra $c_k < 0$. Do đó $u = 4c_k < 0 < u$: vô lý.
- Với $k = 6$ suy ra $c_6 < \cos\dfrac{\pi}{4}$, do đó $u = 4c_6 < 2\sqrt{2} = \sqrt{8} < u$: vô lý.
- Với $k = 7$ suy ra $c_7 < \cos\dfrac{\pi}{6}$, do đó $u = 4c_7 < 2\sqrt{3} = \sqrt{8 + \sqrt{16}} < u$: vô lý.

Vậy $k = 0$ và $\sqrt{8 + \sqrt{32 + \sqrt{768}}} = 4\cos\dfrac{\pi}{24}$ hay $(a, b) = (4, 24)$.

*Cách 2.* Ta có:

$$\begin{aligned}
\sqrt{8 + \sqrt{32 + \sqrt{768}}} &= \sqrt{8 + \sqrt{32 + 16\sqrt{3}}} = \sqrt{8 + 4\sqrt{2\left(1 + \frac{\sqrt{3}}{2}\right)}} = \sqrt{8 + 4\sqrt{2\left(1 + \cos\frac{\pi}{6}\right)}} \\
&= 2\sqrt{2 + \sqrt{2 \cdot 2\cos^2\frac{\pi}{12}}} = 2\sqrt{2\left(1 + \cos\frac{\pi}{12}\right)} = 2\sqrt{2 \cdot 2\cos^2\frac{\pi}{24}} = 4\cos\frac{\pi}{24}.
\end{aligned}$$

Từ đó có: $a\cos\dfrac{\pi}{b} = 4\cos\dfrac{\pi}{24} \quad (3) \Rightarrow \begin{cases} a = 4 \\ b = 24. \end{cases}$

Ta sẽ chứng minh cặp số $(a; b) = (4; 24)$ là duy nhất thỏa mãn bài toán. Thật vậy, giả sử tồn tại cặp $(a_0, b_0)$ khác cặp $(a, b) = (4, 24)$ thỏa mãn bài toán. Ta suy ra $a_0 \neq 4$, $b_0 \neq 24$.

- *TH1:* $a_0 \le 3, a_0 \in \mathbb{Z}^+$. Suy ra $\cos\dfrac{\pi}{b_0} = \dfrac{4\cos\frac{\pi}{24}}{a_0} \ge \dfrac{4\cos\frac{\pi}{24}}{3} > 1$: vô lý.
- *TH2:* $a_0 \ge 5, a_0 \in \mathbb{Z}^+$. Suy ra $\cos\dfrac{\pi}{b_0} = \dfrac{4\cos\frac{\pi}{24}}{a_0} \le \dfrac{4\cos\frac{\pi}{24}}{5} < \cos\dfrac{\pi}{5}$.

Trong khoảng $(k2\pi; \pi + k2\pi)$ hàm $y = \cos x$ nghịch biến nên $\dfrac{\pi}{b_0} > \dfrac{\pi}{5} \Leftrightarrow b_0 < 5 \Rightarrow b_0 \in \{1; 2; 3; 4\}$. Thử với: $b_0 = 1$ thì $a_0 < 0$; $b_0 = 2$ không thỏa mãn (3); $b_0 = 3$ và $b_0 = 4$ thì $a_0 \notin \mathbb{Z}^+$. Vậy chỉ tồn tại duy nhất cặp nghiệm $(a; b) = (4; 24)$ thỏa mãn bài toán. $\blacksquare$

**Nhận xét.** Cách thứ nhất thuộc về tác giả bài toán. Đa số các bạn đều giải theo cách thứ hai nhưng chỉ biến đổi đến đẳng thức (3) rồi kết luận ngay $a = 4, b = 24$. Kết luận như vậy là đúng song chưa đủ, bởi vì (3) có thể có các cặp nghiệm $(a; b)$ khác! Chỉ một số ít các bạn chứng minh chặt chẽ là (3) chỉ có nghiệm duy nhất là cặp số $(a; b) = (4; 24)$. *(Nhiều bạn đọc từ Vĩnh Phúc, Hưng Yên, Hà Nội, Quảng Bình, Gia Lai, Phú Yên, Đồng Tháp có lời giải tương đối đầy đủ.)*

*TRẦN HỮU NAM*

## Bài T8/490

**Đề bài.** *Cho tam giác $ABC$ có đường tròn $(K)$ đi qua $A, C$ tiếp xúc với $AB$; đường tròn $(L)$ đi qua $A, B$ và tiếp xúc với $AC$. $(K)$ cắt $(L)$ tại $D$ khác $A$. $AK, AL$ lần lượt cắt $DB, DC$ tại $E, F$. Gọi $M, N$ thứ tự là trung điểm của $BE, CF$. Chứng minh rằng ba điểm $A, M, N$ thẳng hàng.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-08-t8-490-c1.svg' | relative_url }}" alt="Hình vẽ Bài T8/490 Cách 1">
<figcaption>Hình vẽ Bài T8/490 – Cách 1.</figcaption>
</figure>

**Lời giải.**

*Cách 1.* Từ giả thiết của đề bài ta thấy $AB$ tiếp xúc với đường tròn $(K)$ tại $A$, $AC$ tiếp xúc với đường tròn $(L)$ tại $A$. Trong tam giác vuông $FAC$ có

$$NA = NC = \frac{CF}{2} \Rightarrow \widehat{NAC} = \widehat{NCA}. \quad (1)$$

Mặt khác, do $AB$ tiếp xúc với đường tròn $(K)$ tại $A$, nên $\widehat{NCA} = \widehat{DCA} = \widehat{BAD}$ (cùng chắn cung $\wideparen{AD}$ của đường tròn $(K)$) (2).

Từ (1) và (2) suy ra $\widehat{BAD} = \widehat{NAC}$, hay $AD$ và $AN$ là hai đường đẳng giác đối với góc $\widehat{BAC}$ (3).

Tương tự, ta cũng chứng minh được $\widehat{BAM} = \widehat{CAD} \Rightarrow \widehat{BAD} = \widehat{CAM}$, hay $AD$ và $AM$ là hai đường đẳng giác đối với góc $\widehat{BAC}$ (4).

Từ (3) và (4) suy ra ba điểm $A, M, N$ thẳng hàng.

*Cách 2.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-09-t8-490-c2.svg' | relative_url }}" alt="Hình vẽ Bài T8/490 Cách 2">
<figcaption>Hình vẽ Bài T8/490 – Cách 2.</figcaption>
</figure>

Giả sử đường tròn $(L)$ cắt $BC$ tại $P$ khác $B$. $PD$ cắt $AC$ tại $Q$ thì $\widehat{QPC} = \widehat{DAB} = \widehat{DCA}$. Do đó $\triangle QCD \backsim \triangle QPC$, nên $QC^2 = QD \cdot QP = QA^2$.

Gọi $J$ là điểm đối xứng với $B$ qua $A$ và $R$ là điểm đối xứng với $A$ qua $P$. Do hai tam giác $CPA$ và $CAB$ đồng dạng, nên hai tam giác $CRA$ và $CJB$ đồng dạng. Từ đó chú ý tam giác $JBE$ cân tại $E$ nên $\widehat{BJC} = \widehat{ARC} = \widehat{APQ} = \widehat{ABD} = \widehat{BJE}$.

Suy ra $C, E, J$ thẳng hàng, mà $A$ là trung điểm $BJ$ do đó $AM \parallel CE$. Tương tự $AN \parallel BF$. Lại có

$$\widehat{CFA} = 90^\circ - \widehat{ACF} = 90^\circ - \widehat{BAD} = \widehat{DAE}.$$

Tương tự có $\widehat{AED} = \widehat{DAF}$. Từ đó hai tam giác $AFD$ và $EAD$ đồng dạng (g.g). Vậy $DF \cdot DE = DA^2 = DB \cdot DC$ ($\triangle BAD \backsim \triangle ACD$ (g.g)).

Từ đây ta thấy $\dfrac{DB}{DE} = \dfrac{DF}{DC}$ nên $BF \parallel CE$, suy ra $A, M, N$ thẳng hàng. $\blacksquare$

**Nhận xét.** Dễ thấy $\triangle ABD \backsim \triangle CAD$ (g.g) suy ra $\dfrac{d(D, AB)}{d(D, AC)} = \dfrac{AB}{AC}$, nên $AD$ chứa đường đối trung của $\triangle ABC$. Từ đó đường thẳng qua ba điểm $A, M, N$ sẽ chia đôi đoạn thẳng $BC$. *(Số bài gửi về Tòa soạn khá nhiều, nhiều bạn đọc trên cả nước có lời giải tốt.)*

*HỒ QUANG VINH*

## Bài T9/490

**Đề bài.** *Cho $a, b, c$ là các số thực thỏa mãn: $2(a^2b^2 + b^2c^2 + c^2a^2) \ge a^4 + b^4 + c^4$. Chứng minh rằng:*

$$|b + c - a| + |c + a - b| + |a + b - c| + |a + b + c| = 2(|a| + |b| + |c|).$$

*(Lưu ý: Bản in thiếu hệ số $2$ ở vế phải đề bài, trong lời giải ghi đầy đủ $2(|a| + |b| + |c|)$.)*

**Lời giải.** Nếu ta thay bộ ba số $(a, b, c)$ bằng một trong các bộ ba số $(\pm a, \pm b, \pm c)$ thì cả hai giả thiết, kết luận của bài toán không thay đổi và vai trò của các số $a, b, c$ trong bài toán là như nhau. Do đó không mất tính tổng quát ta giả sử $a \ge b \ge c \ge 0$. Từ giả thiết ta có

$$0 \ge a^4 + b^4 + c^4 - 2a^2b^2 - 2b^2c^2 - 2c^2a^2 = (a^2 + b^2 - c^2)^2 - (2ab)^2 = (a^2 + b^2 + 2ab - c^2)(a^2 + b^2 - 2ab - c^2).$$

Kết hợp với $a \ge b \ge c \ge 0$ ta suy ra $c \ge a - b$ hay $b + c \ge a$. Do đó

$$\begin{aligned}
|b + c - a| + |c + a - b| + |a + b - c| + |a + b + c| &= b + c - a + c + a - b + a + b - c + a + b + c \\
&= 2(a + b + c) = 2(|a| + |b| + |c|). \quad \blacksquare
\end{aligned}$$

**Nhận xét.** Bài toán giá trị tuyệt đối trên thuộc loại cơ bản, nhưng có những ý hay. *(Nhiều bạn học sinh lớp 10 từ Vĩnh Phúc, Hưng Yên, Nghệ An, Quảng Bình, Thừa Thiên Huế, Phú Yên có lời giải đúng.)*

*NGUYỄN MINH ĐỨC*

## Bài T10/490

**Đề bài.** *Tìm tất cả các bộ ba số nguyên dương $(a, b, c)$ thỏa mãn $2^a + 5^b = 7^c$. (1)*

**Lời giải** *(Dựa trên lời giải của bạn Chu Ngọc Chiến, 10 Toán 1, THPT chuyên Hưng Yên)*.

- **Xét $a = 1$:**
  - Nếu $b = 1$ thì (1) trở thành $7^c = 7 \Rightarrow c = 1$. Vậy $(a; b; c) = (1; 1; 1)$ là nghiệm của (1).
  - Nếu $b > 1$ thì (1) trở thành $2 + 5^b = 7^c$ (2). Vì $5^b \equiv 1 \pmod{4} \Rightarrow 7^c \equiv 3 \pmod{4} \Leftrightarrow (-1)^c \equiv -1 \pmod{4}$. Vậy $c$ lẻ. Đặt $c = 2k + 1$ ($k \ge 0$). Khi đó (2) trở thành $2 + 5^b = 7 \cdot 49^k \equiv 7(-1)^k \pmod{25}$. Vì $b > 1$ nên $5^b \equiv 0 \pmod{25}$. Vậy $7(-1)^k \equiv 2 \pmod{25}$, không xảy ra với mọi $k$ (chẵn hay lẻ).
- **Xét $a > 1$:** Ta có $2^a + 5^b = 7^c \Rightarrow 7^c \equiv 1 \pmod{4}$ (vì $2^a \equiv 0 \pmod{4}$) $\Rightarrow (-1)^c \equiv 1 \pmod{4} \Rightarrow c$ chẵn. Đặt $c = 2k$ ($k \ge 1$); khi đó (1) trở thành

$$2^a + 5^b = 49^k. \quad (3)$$

Suy ra $(-1)^a + (-1)^b \equiv 1 \pmod{3}$. Vậy $a, b$ đều lẻ. Vì $a > 1$ nên $a \ge 3$, vậy $2^a \equiv 0 \pmod{8}$. Khi đó (3) trở thành

$$5^b \equiv 49^k \pmod{8} \Rightarrow 5^b \equiv 1 \pmod{8}.$$

Do $b$ lẻ nên $5^b \equiv 5 \pmod{8}$. Vậy ta có mâu thuẫn.

Vậy $(a; b; c) = (1; 1; 1)$ là bộ số duy nhất thỏa mãn đề bài. $\blacksquare$

**Nhận xét.** Bài này được khá nhiều bạn tham gia giải. Tất cả đều có lời giải đúng với nhiều cách giải (dài hay ngắn) khác nhau. *(Nhiều bạn đọc từ Bến Tre, Hưng Yên, Vĩnh Phúc, Đà Nẵng, Thừa Thiên Huế, Phú Yên, Đồng Tháp, Quảng Bình có lời giải tốt.)*

*ĐẶNG HÙNG THẮNG*

## Bài T11/490

**Đề bài.** *Cho dãy số $(u_n)$ xác định bởi: $u_1 = 14$, $u_2 = 20$, $u_3 = 32$, $u_{n+2} = 4u_{n+1} - 8u_n + 8u_{n-1}$ với $n \ge 2$. Chứng minh rằng: $u_{2018} = 5 \cdot 2^{2018}$.*

**Lời giải** *(Dựa theo ý tưởng của đa số các bạn đã học lý thuyết phương trình sai phân tuyến tính)*.

*Cách 1.* Nhận xét rằng, từ giả thiết ta thấy dãy đã cho có phương trình đặc trưng

$$\lambda^3 - 4\lambda^2 + 8\lambda - 8 = 0. \quad (1)$$

Phương trình (1) có $3$ nghiệm

$$\lambda_1 = 2, \qquad \lambda_{2,3} = 1 \mp \sqrt{3}i = 2\left(\cos\frac{\pi}{3} \mp i\sin\frac{\pi}{3}\right).$$

Vậy dãy đã cho có dạng

$$u_n = A \cdot 2^n + 2^n\left(B\cos\frac{n\pi}{3} + C\sin\frac{n\pi}{3}\right), \quad A, B, C \in \mathbb{R}, \; n \in \mathbb{N}^*. \quad (2)$$

Kết hợp (2) với giả thiết, ta thu được hệ phương trình

$$\begin{cases} A + \dfrac{B}{2} + \dfrac{\sqrt{3}}{2}C = 7 \\ A - \dfrac{B}{2} + \dfrac{\sqrt{3}}{2}C = 5 \\ A - B = 4 \end{cases} \Leftrightarrow \begin{cases} A = 6 \\ B = 2 \\ C = 0. \end{cases}$$

Do đó $u_n = 6 \cdot 2^n + 2^n \cdot 2\cos\dfrac{n\pi}{3}$. Suy ra

$$u_{2018} = 6 \cdot 2^{2018} + 2^{2018} \cdot 2\cos\frac{2018\pi}{3} = 6 \cdot 2^{2018} - 2^{2018} = 5 \cdot 2^{2018}.$$

*Cách 2 (phương pháp quy nạp).* Xét $u_n = 2^n v_n$, ta có $v_1 = 7, v_2 = 5, v_3 = 4$. Thế vào hệ thức đã cho, ta thu được

$$v_{n+2} = 2v_{n+1} - 2v_n + v_{n-1}$$

$$v_{n+2} - v_{n+1} + v_n = v_{n+1} - v_n + v_{n-1} = \ldots = v_3 - v_2 + v_1 = 6.$$

Từ đây, bằng phương pháp quy nạp, ta chứng minh được dãy $(v_n)$ tuần hoàn chu kỳ $6$ nên $v_{2016+2} = v_2 = 5$. Do đó

$$u_{2018} = v_{2018} \cdot 2^{2018} = v_2 \cdot 2^{2018} = 5 \cdot 2^{2018}. \quad \blacksquare$$

**Nhận xét.** Đây là dạng toán quen thuộc tính toán dãy sai phân tuyến tính bậc 3. Các bạn gửi đến đều cho lời giải đúng. *(Đông đảo bạn đọc từ khắp các tỉnh thành có lời giải đúng.)*

*NGUYỄN VĂN MẬU*

## Bài T12/490

**Đề bài.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $I$ là tâm đường tròn nội tiếp. $D$ là giao điểm thứ hai của $AI$ và $(O)$. $E$ là giao điểm của $BC$ và đường thẳng đi qua $I$ vuông góc với $AI$. $K, L$ theo thứ tự là giao điểm của $BC, DE$ và đường thẳng đi qua $I$ vuông góc với $OI$. Chứng minh rằng: $KI = KL$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-10-t12-490.svg' | relative_url }}" alt="Hình vẽ Bài T12/490 với đường tròn ngoại tiếp (O) và tâm nội tiếp I">
<figcaption>Hình vẽ Bài T12/490.</figcaption>
</figure>

**Lời giải.** Gọi $G, P$ theo thứ tự là giao điểm thứ hai của $DE, GI$ với đường tròn $(O)$. Kẻ $Ex \parallel IK$, $IT \perp BC$ ($T \in BC$). Ta có

$$\widehat{EIB} = \widehat{AIB} - 90^\circ = 90^\circ + \frac{\widehat{ACB}}{2} - 90^\circ = \widehat{BCI}.$$

Suy ra $EI$ tiếp xúc với đường tròn ngoại tiếp $\triangle BIC \Rightarrow EI^2 = EB \cdot EC = EG \cdot ED$. Lại vì $\triangle EID$ vuông tại $I$, nên $IG \perp ED$, suy ra $D, O, P$ thẳng hàng, dẫn đến $DP \perp BC \Rightarrow DP \parallel IT$.

Kết hợp với $OD = OP$ ta thấy $I(TODP) = -1$ (tính chất của chùm điều hòa). Mặt khác $EK, Ex, EI, EL$ lần lượt vuông góc với $IT, IO, ID, IP$, suy ra $E(KxIL) = I(TODP) = -1$, mà $IL \parallel Ex$, nên $KI = KL$. $\blacksquare$

**Nhận xét.** Hầu hết các lời giải gửi về Tòa soạn đều sử dụng tính chất của chùm điều hòa để chứng minh $KI = KL$, tương tự như lời giải trên. *(Nhiều bạn đọc từ Hà Nội, Vĩnh Phúc, Bắc Ninh, Quảng Bình, Quảng Trị, Đà Nẵng, Lâm Đồng, Bình Phước, Bến Tre, TP. Hồ Chí Minh có lời giải tốt.)*

*HỒ QUANG VINH*

## Bài L1/490

**Đề bài.** *Một con lắc lò xo gồm vật nhỏ có khối lượng $m = 0,03\text{ kg}$ và lò xo có độ cứng $k = 1,5\text{ N/m}$. Vật nhỏ được đặt trên giá đỡ cố định nằm ngang dọc theo trục của lò xo. Hệ số ma sát trượt giữa giá đỡ và vật nhỏ là $\mu = 0,2$. Ban đầu giữ vật ở vị trí lò xo bị dãn một đoạn $\Delta l_0 = 15\text{ cm}$ rồi buông nhẹ để con lắc dao động tắt dần. Lấy $g = 10\text{ m/s}^2$. Xác định tốc độ lớn nhất vật nhỏ đạt được trong quá trình dao động.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-11-l1-490.svg' | relative_url }}" alt="Sơ đồ con lắc lò xo nằm ngang có ma sát với các vị trí N và O">
<figcaption>Hình vẽ Bài L1/490 ($O$ là vị trí cân bằng, $N$ là vị trí mà lò xo không biến dạng).</figcaption>
</figure>

**Lời giải.** Vật đạt vận tốc lớn nhất tại vị trí $O$ mà lực ma sát cân bằng với lực đàn hồi của lò xo, khi đó vật còn cách vị trí mà lò xo không biến dạng một đoạn $\Delta l$ xác định bởi: $\mu mg = k\Delta l$

$$\Rightarrow \Delta l = \frac{\mu mg}{k} = \frac{0,2 \cdot 0,03 \cdot 10}{1,5} = 0,04\text{ m}.$$

Công của lực ma sát trên đoạn $\Delta l_0 - \Delta l$ đo bằng độ giảm cơ năng khi vật đi từ vị trí ban đầu tới vị trí cân bằng nói trên:

$$-\mu mg(\Delta l_0 - \Delta l) = \frac{mv_{\max}^2}{2} + \frac{k\Delta l^2}{2} - \frac{k\Delta l_0^2}{2}.$$

Thay số:

$$-0,2 \cdot 0,03 \cdot 10(0,15 - 0,04) = \frac{0,03 v_{\max}^2}{2} + \frac{1,5 \cdot 0,04^2}{2} - \frac{1,5 \cdot 0,15^2}{2}.$$

Suy ra: $v_{\max} = 0,7778\text{ m/s} = 77,78\text{ cm/s}$. $\blacksquare$

**Nhận xét.** *(Chúc mừng các bạn đọc ở Hưng Yên đã có lời giải đúng bài ra kì này.)*

*ĐINH THỊ THÁI QUỲNH*

## Bài L2/490

**Đề bài.** *Điện năng từ một trạm phát điện được đưa đến một khu dân cư bằng đường dây truyền tải một pha. Nếu điện áp tại nơi truyền tải tăng từ $U$ lên $2U$ thì số hộ dân được trạm cung cấp đủ công suất điện tăng từ $93$ hộ lên $120$ hộ. Coi rằng công suất điện truyền đi từ trạm phát không đổi, công suất tiêu thụ điện của mỗi hộ dân như nhau và không đổi. Hệ số công suất trên đường truyền tải không đổi. Khi tăng điện áp tại nơi truyền tải lên $3U$ thì số hộ dân được trạm phát cung cấp đủ công suất điện là bao nhiêu?*

**Lời giải.** Gọi công suất tiêu thụ điện của mỗi hộ dân là $\mathcal{P}_1$. Công suất hao phí khi truyền tải: $\Delta \mathcal{P} = R\dfrac{\mathcal{P}^2}{U^2}$.

- Lúc đầu, điện áp $U$: $\mathcal{P} = \Delta \mathcal{P} + 93\mathcal{P}_1$. (1)
- Khi điện áp tăng $2U$: $\mathcal{P} = \dfrac{\Delta \mathcal{P}}{4} + 120\mathcal{P}_1$. (2)
- Khi điện áp tăng $3U$, số hộ dân được trạm phát cung cấp đủ công suất điện là $x$: $\mathcal{P} = \dfrac{\Delta \mathcal{P}}{9} + x\mathcal{P}_1$. (3)

Từ (1), (2) và (3) suy ra $\Delta \mathcal{P} = 36\mathcal{P}_1$ và $x = 125$. Vậy khi điện áp truyền đi là $3U$, trạm cung cấp đủ điện năng cho $125$ hộ. $\blacksquare$

**Nhận xét.** Rất tiếc không có bạn nào gửi lời giải bài Vật lý này về Tòa soạn.

*NGUYỄN XUÂN QUANG*
