---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 267)"
slug: "12-giai-bai-ky-truoc-267"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 271
month: "01"
year: 2000
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/271/12-giai-bai-ky-truoc-267/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/267

**Đề bài.** Có thể thêm bao nhiêu chữ số $0$ xen giữa chữ số $6$ và $8$ của số $1681$ ($1681 = 41^2$) để số mới tạo thành cũng là số chính phương?

**Lời giải.**

*Cách 1* (của Trần Thanh Hải, 9C, THCS Việt Trì, Phú Thọ). Gọi số chữ số $0$ có thể viết để thỏa mãn đề bài là $n$ ($n \in \mathbb{N}^*$), ta có:
$$16\cdot 10^{n+2} + 81 = k^2 \quad (k \in \mathbb{N}^*). \tag{1}$$
Ta thấy ngay $k$ là số lẻ. Đặt $k = 2a + 1$ ($a \in \mathbb{N}$). Từ (1) ta có:
$$2^{n+6}\cdot 5^{n+2} = (2a - 8)(2a + 10) \iff 2^{n+4}\cdot 5^{n+2} = (a - 4)(a + 5). \tag{2}$$
Dễ thấy $(a - 4)$ và $(a + 5)$ không cùng tính chẵn lẻ và $(a + 5) > (a - 4)$. Vậy từ (2) có thể suy ra các trường hợp:
$$(*)\;\begin{cases} a - 4 = 1 \\ a + 5 = 2^{n+4}\cdot 5^{n+2} \end{cases} \quad \text{hoặc} \quad (**)\;\begin{cases} a - 4 = 2^{n+4} \\ a + 5 = 5^{n+2}. \end{cases}$$
Ta thấy ngay hệ $(*)$ vô nghiệm. Từ $(**)$ ta có:
$$(a + 5) - (a - 4) = 9 = 5^{n+2} - 2^{n+4} \implies n = 0.$$
Vậy ta không thể viết thêm một chữ số không nào vào giữa chữ số $6$ và $8$ của số $1681$ để số mới tạo thành là một số chính phương.

*Cách 2* (của Phùng Văn Doanh, 9D, THCS Ngô Đồng, Giao Thủy, Nam Định). Giả sử có thể thêm $n$ ($n \in \mathbb{N}$) chữ số $0$ xen giữa chữ số $6$ và $8$ của số $1681$ để số mới cũng là số chính phương, ta có:
$$\begin{aligned}
16\cdot 10^{n+2} + 81 = a^2 &\implies a^2 > 16\cdot 10^{n+2} \implies a \ge 4\sqrt{10^{n+2}} + 1 \\
&\implies 16\cdot 10^{n+2} + 81 \ge 16\cdot 10^{n+2} + 8\sqrt{10^{n+2}} + 1 \\
&\implies 80 \ge 8\sqrt{10^{n+2}}.
\end{aligned}$$
Dấu bằng xảy ra khi và chỉ khi $n = 0$.

*Nhận xét:* Hầu hết các lời giải gửi đến đều đúng nhưng hơi dài. Nhiều bạn ở Bắc Ninh, Phú Thọ, Vĩnh Phúc, Hà Nội, Hưng Yên, Thanh Hóa, Quảng Ngãi, Khánh Hòa, Bà Rịa – Vũng Tàu có lời giải tốt. — **Tố Nguyên**

## Bài T2/267

**Đề bài.** Giải phương trình:
$$\sqrt{5x^2 + 14x + 9} - \sqrt{x^2 - x - 20} = 5\sqrt{x + 1}.$$

**Lời giải.** Từ $x + 1 \ge 0$, $5x^2 + 14x + 9 = (x + 1)(5x + 9) \ge 0$, $x^2 - x - 20 = (x + 4)(x - 5) \ge 0$ suy ra điều kiện để phương trình có nghĩa là $x \ge 5$.

Chuyển vế rồi bình phương $2$ vế của phương trình mới được:
$$(x + 1)(5x + 9) = x^2 + 24x + 5 + 10\sqrt{(x + 4)(x - 5)(x + 1)}. \tag{1}$$

*Cách 1* (của bạn Vũ Mỹ Hoa).
$$(1) \iff (x + 1)\bigl[2(x - 5) + 3\bigr] + 9 = 5\sqrt{(x + 4)(x - 5)(x + 1)}. \tag{2}$$
Đặt $x + 1 = a$ và $x - 5 = b$ thì:
$$(2) \iff 2ab + 3(a + 3) - 5\sqrt{ab(a + 3)} = 0 \iff \bigl(\sqrt{ab} - \sqrt{a + 3}\bigr)\bigl(2\sqrt{ab} - 3\sqrt{a + 3}\bigr) = 0.$$
- a) $\sqrt{ab} = \sqrt{a + 3} \iff x^2 - 5x - 9 = 0$. Kết hợp với $x \ge 5$ được nghiệm $x_1 = \dfrac{5 + \sqrt{61}}{2}$.
- b) $2\sqrt{ab} = 3\sqrt{a + 3} \iff 4x^2 - 25x - 56 = 0$. Kết hợp với $x \ge 5$ được nghiệm $x_2 = 8$.

Thử lại thấy $2$ nghiệm trên thỏa mãn đề bài.

*Cách 2.*
$$(1) \iff 2(x^2 - 4x - 5) + 3(x + 4) - 5\sqrt{(x^2 - 4x - 5)(x + 4)} = 0. \tag{3}$$
Đặt $\sqrt{x^2 - 4x - 5} = u$ và $\sqrt{x + 4} = v$ với $u, v \ge 0$ thì:
$$(3) \iff 2u^2 + 3v^2 - 5uv = 0 \iff (u - v)(2u - 3v) = 0.$$
- a) $u = v \iff x^2 - 5x - 9 = 0$.
- b) $2u = 3v \iff 4x^2 - 25x - 56 = 0$.

Giải tương tự trên được hai nghiệm thỏa mãn đề bài là $x_1 = \dfrac{5 + \sqrt{61}}{2},\; x_2 = 8$.

*Nhận xét:* Đông đảo các bạn học sinh THCS ở Phú Yên, Hải Dương, Thái Bình, Hà Tĩnh, Bắc Giang, Hà Tây, Phú Thọ, Hà Nội, Nghệ An, Khánh Hòa, Hải Phòng, Hưng Yên, Quảng Ngãi có lời giải đúng và đầy đủ. — **Vũ Đình Hòa**

## Bài T3/267

**Đề bài.** Chứng minh rằng:
$$\frac{1}{a + 3b} + \frac{1}{b + 3c} + \frac{1}{c + 3a} \ge \frac{1}{a + 2b + c} + \frac{1}{b + 2c + a} + \frac{1}{c + 2a + b}$$
trong đó $a, b, c$ là các số dương. Đẳng thức xảy ra khi nào?

**Lời giải.** Với $x, y > 0$ ta có:
$$(x - y)^2 \ge 0 \implies (x + y)^2 \ge 4xy \implies \frac{x + y}{xy} \ge \frac{4}{x + y} \implies \frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y$.

Vì $a, b, c > 0$ nên áp dụng kết quả trên ta lần lượt có:
$$\frac{1}{a + 3b} + \frac{1}{b + 2c + a} \ge \frac{4}{(a + 3b) + (b + 2c + a)} = \frac{2}{a + 2b + c} \tag{1}$$
$$\frac{1}{b + 3c} + \frac{1}{c + 2a + b} \ge \frac{2}{b + 2c + a} \tag{2}$$
$$\frac{1}{c + 3a} + \frac{1}{a + 2b + c} \ge \frac{2}{c + 2a + b}. \tag{3}$$
Cộng từng vế của (1), (2), (3) ta được điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} a + 3b = b + 2c + a \\ b + 3c = c + 2a + b \\ c + 3a = a + 2b + c \end{cases} \iff a = b = c.$$

*Nhận xét:* Hầu hết các bạn đều có lời giải như trên; một vài bạn giải hơi phức tạp vì chia trường hợp và biến đổi dài dòng. Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Hải Dương, Nghệ An, Hà Nội, Quảng Ngãi, Khánh Hòa, Đồng Tháp, Hải Phòng, Bắc Giang, Hà Tây, Ninh Bình, Hà Nam, Đồng Nai trình bày tốt. — **Lê Thống Nhất**

## Bài T4/267

**Đề bài.** Các trung tuyến $AM, CN$ của $\triangle ABC$ cắt nhau tại $G$. Chứng minh rằng tứ giác $BMGN$ ngoại tiếp khi và chỉ khi $\triangle ABC$ cân tại $B$.

**Lời giải.**
- Giả sử tứ giác $BMGN$ là ngoại tiếp. Giả sử $\widehat{A} > \widehat{C}$, suy ra $AM < CN$ và $AB < BC$. Từ đó:
  $$NG + BM = \frac{1}{3}NC + \frac{1}{2}BC > \frac{1}{3}AM + \frac{1}{2}AB = GM + NB.$$
  Mâu thuẫn. Tương tự $\widehat{A} < \widehat{C}$ cũng mâu thuẫn với giả thiết. Vậy $\widehat{A} = \widehat{C}$ tức $\triangle ABC$ cân tại $B$.
- Đảo lại, giả sử $\triangle ABC$ cân tại $B$ suy ra $NC = AM$ và $AB = BC$, nên $NG = MG$ và $BM = BN$. Do đó $NG + BM = MG + BN$ tức tứ giác $BMGN$ ngoại tiếp.

*Nhận xét:* Nhiều bạn ở Quảng Ninh, Hải Phòng, Hà Tây, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Dương, Hà Nội, Nam Định, Nghệ An, Quảng Nam, Tây Ninh giải đúng và gọn bài này. — **Vũ Kim Thủy**

## Bài T5/267

**Đề bài.** Cho tam giác $ABC$ với độ dài các cạnh là $a, b, c$ và diện tích $S$. Chứng minh rằng:
$$S \le \frac{1}{16}(3a^2 + 2b^2 + 2c^2).$$
Đẳng thức xảy ra khi nào? Có thể tìm được các hệ số khác của $a, b, c$ để bất đẳng thức vẫn xảy ra không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/figures/giai-t5-267.svg' | relative_url }}" alt="Hình 1 bài T5/267: Tam giác ABC với đường cao AH">
  <figcaption>Hình 1: Tam giác $ABC$ với hình chiếu $H$ của $A$ trên $BC$</figcaption>
</figure>

**Lời giải** (của bạn Đỗ Thị Hải Yến, 9B, THCS Hải Hậu, Nam Định). Đặt $BC = a,\; CA = b,\; AB = c$. Gọi $H$ là hình chiếu của $A$ trên $BC$ (h.1). Ta có:
$$\begin{aligned}
3a^2 + 2b^2 + 2c^2 &= 3a^2 + 2(HC^2 + HA^2) + 2(HB^2 + HA^2) \\
&= 3a^2 + 2(HC^2 + HB^2) + 4HA^2 \\
&\ge 3a^2 + (HC + HB)^2 + 4HA^2 \\
&\ge 3a^2 + a^2 + 4HA^2 = 4(a^2 + HA^2) \ge 8a\cdot HA = 16S.
\end{aligned}$$
Vậy $3a^2 + 2b^2 + 2c^2 \ge 16S$, tức $S \le \dfrac{1}{16}(3a^2 + 2b^2 + 2c^2)$ *(bản in ghi nhầm $3a^2 + 2b^2 + 2c^2 \ge \frac{1}{16}S$)*.

Đẳng thức xảy ra $\iff \begin{cases} HB = HC \\ H \in \text{đoạn } BC \\ HA = a \end{cases} \iff \triangle ABC$ cân tại $A$ và đường cao $HA = a \iff \dfrac{a}{2} = \dfrac{b}{\sqrt{5}} = \dfrac{c}{\sqrt{5}}$ (định lí Pitago).

Để giải quyết câu hỏi cuối cùng của bài toán, ta phát biểu và giải bài toán tổng quát sau:

**Bài toán.** Cho tam giác $ABC$ với độ dài $3$ cạnh là $a, b, c$ và diện tích $S$. Với ba số $x, y, z$ thỏa mãn điều kiện $\sqrt{y + z},\; \sqrt{z + x},\; \sqrt{x + y}$ có nghĩa và là độ dài ba cạnh của một tam giác nào đó, chứng minh rằng:
$$xa^2 + yb^2 + zc^2 \ge 4\sqrt{yz + zx + xy}\, S.$$
Khi nào xảy ra đẳng thức?

**Giải.** Trước hết ta chứng minh một nhận xét:

*Nhận xét.* Nếu $\sqrt{y + z},\; \sqrt{z + x},\; \sqrt{x + y}$ có nghĩa và là độ dài ba cạnh của một tam giác thì $yz + zx + xy > 0$.

*Chứng minh.* Nếu $x, y, z$ dương thì ta có ngay $yz + zx + xy > 0$. Nếu trong ba số $x, y, z$ có một số không dương, giả sử $x \le 0$ thì theo giả thiết:
$$\begin{aligned}
\sqrt{z + x} + \sqrt{x + y} > \sqrt{z + y} &\implies 2x + z + y + 2\sqrt{(z + x)(x + y)} > z + y \\
&\implies \sqrt{(z + x)(x + y)} > -x \implies x^2 + yz + zx + xy > x^2 \\
&\implies yz + zx + xy > 0.
\end{aligned}$$
Nhận xét đã được chứng minh.

Trở lại bài toán của ta. Vì $y + z > 0;\; z + x > 0;\; x + y > 0$ nên trong ba số $x, y, z$ không thể có hai số không dương. Vậy, không mất tính tổng quát giả sử $y > 0,\; z > 0$ và $y + z = \max\{y + z,\; z + x,\; x + y\}$. Gọi $H$ là hình chiếu của $A$ trên $BC$ thì $HB + HC \ge BC$. Ta có:
$$xa^2 + yb^2 + zc^2 = xBC^2 + y(HC^2 + HA^2) + z(HB^2 + HA^2) = xBC^2 + (y + z)AH^2 + (yHC^2 + zHB^2). \tag{*}$$
Áp dụng BĐT Bunhiacốpxki, ta có:
$$yHC^2 + zHB^2 = \frac{yz}{y + z}\left(\left(\frac{1}{\sqrt{y}}\right)^2 + \left(\frac{1}{\sqrt{z}}\right)^2\right)\Bigl((\sqrt{y}HC)^2 + (\sqrt{z}HB)^2\Bigr) \ge \frac{yz}{y + z}(HC + HB)^2 \ge \frac{yz}{y + z}BC^2.$$
Thay vào $(*)$ được:
$$xa^2 + yb^2 + zc^2 \ge \left(x + \frac{yz}{y + z}\right)BC^2 + (y + z)AH^2 = \frac{yz + zx + xy}{y + z}BC^2 + (y + z)AH^2 \ge 2\sqrt{yz + zx + xy}\, BC\cdot AH = 4\sqrt{yz + zx + xy}\, S.$$
Vậy $xa^2 + yb^2 + zc^2 \ge 4\sqrt{yz + zx + xy}\, S$.

Đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} yHC = zHB \\ H \text{ thuộc đoạn } BC \\ \dfrac{\sqrt{yz + zx + xy}}{y + z}BC = \sqrt{y + z}\, AH \end{cases} \iff \begin{cases} HC = \dfrac{z}{y + z}BC \\ HB = \dfrac{y}{y + z}BC \\ HA = \dfrac{\sqrt{yz + zx + xy}}{y + z}BC \end{cases} \tag{**}$$
$$\implies \begin{cases} HC^2 + HA^2 = \dfrac{x + z}{y + z}BC^2 \\[6pt] HB^2 + HA^2 = \dfrac{x + y}{y + z}BC^2. \end{cases} \tag{***}$$
Chú ý rằng $y + z = \max\{y + z,\; z + x,\; x + y\}$ nên từ hệ $(***)$ suy ra $HC < BC,\; HB < BC \implies H$ thuộc đoạn $BC$, do đó $HB + HC = BC$ nên $(***) \implies (**)$. Vậy đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} AC^2 = \dfrac{x + z}{y + z}BC^2 \\[6pt] AB^2 = \dfrac{x + y}{y + z}BC^2 \end{cases} \iff \frac{a}{\sqrt{y + z}} = \frac{b}{\sqrt{z + x}} = \frac{c}{\sqrt{x + y}}.$$

*Nhận xét:* Bài này có 36 bạn tham gia giải (2 bạn giải sai), chưa có bạn nào trả lời triệt để câu hỏi cuối cùng. Các bạn có lời giải tốt đến từ TP Hồ Chí Minh, Hải Phòng, Nghệ An, Ninh Bình, Hải Dương, Phú Thọ, Vĩnh Phúc. — **Nguyễn Minh Hà**

## Bài T6/267

**Đề bài.** Giải phương trình:
$$(1 + \cos x)(2 + 4^{\cos x}) = 3\cdot 4^{\cos x}.$$

**Lời giải** (của đa số các bạn). Đặt $\cos x = y$, $-1 \le y \le 1$. Theo bài ra ta có phương trình:
$$(1 + y)(2 + 4^y) = 3\cdot 4^y, \quad \text{hay } f(y) = 0 \text{ với } f(y) = \frac{3\cdot 4^y}{2 + 4^y} - y - 1.$$
Ta có:
$$f'(y) = \frac{6\ln 4\cdot 4^y}{(2 + 4^y)^2} - 1.$$
$f'(y) = 0 \iff 6\ln 4\cdot 4^y = (2 + 4^y)^2$. Đây là phương trình bậc hai theo $4^y$, nên có không quá $2$ nghiệm. Vậy theo Định lí Rolle thì phương trình $f(y) = 0$ có không quá $3$ nghiệm. Mặt khác ta thấy $y = 0,\; y = \dfrac{1}{2},\; y = 1$ là $3$ nghiệm của $f(y) = 0$. Suy ra phương trình đã cho có các nghiệm tương ứng:
$$x = 2k\pi,\quad x = \frac{\pi}{2} + k\pi,\quad x = \pm\frac{\pi}{3} + 2k\pi \quad (k \in \mathbb{Z}).$$

*Nhận xét:* Nhiều bạn ở An Giang, Bình Dương, Đắc Lắc, Kon Tum, Hà Nam, Hải Dương, Hà Nội, Hà Tĩnh, Ninh Bình, Huế, Quảng Nam, Quảng Ngãi, Quảng Trị có lời giải tốt. — **Nguyễn Văn Mậu**

## Bài T7/267

**Đề bài.** Cho các số thực $x, y, z$ thỏa mãn:
$$\begin{cases} x^2 + z^2 = 1 \\ y^2 + 2y(x + z) = 6. \end{cases}$$
Chứng minh rằng: $y(z - x) \le 4$. Đẳng thức xảy ra khi nào?

**Lời giải.**

*Cách 1* (của bạn Hoàng Thị Phượng, 9A, THCS Vĩnh Tường, Vĩnh Phúc và một số bạn). Áp dụng bất đẳng thức Bunhiacốpxki ta có:
$$\begin{aligned}
\bigl(y(z - x)\bigr)^2 &= \bigl((-x)(y + 2z) + z(2x + y)\bigr)^2 \\
&\le \bigl((-x)^2 + z^2\bigr)\bigl((y + 2z)^2 + (2x + y)^2\bigr) \\
&= 2(x^2 + z^2)\bigl(y^2 + 2y(x + z) + 2(x^2 + z^2)\bigr) \\
&= 2\cdot 1\cdot(6 + 2) = 16.
\end{aligned}$$
Do đó $y(z - x) \le 4$. Đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} x^2 + z^2 = 1 \\ z(y + 2z) + x(2x + y) = 0 \\ y(z - x) = 4 \end{cases} \iff \begin{cases} x^2 + z^2 = 1 \\ y(z + x) = -2 \\ y(z - x) = 4 \end{cases} \iff \begin{cases} x^2 + z^2 = 1 \\ y(z + x) = -2 \\ x = -3z \end{cases}$$
$$\iff \left[\begin{aligned}
&z = \frac{1}{\sqrt{10}};\; x = -\frac{3}{\sqrt{10}};\; y = \sqrt{10} \\
&z = -\frac{1}{\sqrt{10}};\; x = \frac{3}{\sqrt{10}};\; y = -\sqrt{10}.
\end{aligned}\right. \tag{*}$$

*Cách 2* (của nhiều bạn). Từ giả thiết ta có $y \ne 0$ và $x + z = \dfrac{6 - y^2}{2y}$. Suy ra:
$$\begin{aligned}
y^2(z - x)^2 &= y^2\bigl(2(z^2 + x^2) - (z + x)^2\bigr) = y^2\left(2 - \frac{(6 - y^2)^2}{4y^2}\right) \\
&= \frac{8y^2 - (6 - y^2)^2}{4} = 16 - \frac{(y^2 - 10)^2}{4} \le 16.
\end{aligned}$$
Do đó $y(z - x) \le 4$. Dấu "$=$" xảy ra khi và chỉ khi:
$$\begin{cases} x^2 + z^2 = 1 \\ y^2 + 2y(x + z) = 6 \\ y^2 = 10 \\ y(z - x) > 0 \end{cases} \iff (*).$$

*Nhận xét:*
1. Tòa soạn nhận được lời giải của 269 bạn và phần lớn giải theo cách 2.
2. Hai bạn Phạm Gia Vĩnh Anh và Vũ Ngọc Minh (10A1, PTCTT, ĐHSP Hà Nội) đã phát biểu và chứng minh bài toán tổng quát: Cho $a, b$ là các số thực dương, $x, y, z$ là các số thực thỏa mãn $\begin{cases} x^2 + z^2 = b \\ y^2 + (a - b)y(x + z) = 2ab^2 \end{cases}$, chứng minh $y(z - x) \le (a + b)b$. Đẳng thức xảy ra khi và chỉ khi $x = \pm\dfrac{a\sqrt{b}}{\sqrt{a^2 + b^2}}$, $z = \mp\dfrac{b\sqrt{b}}{\sqrt{a^2 + b^2}}$, $y = \mp\sqrt{b(a^2 + b^2)}$. — **Nguyễn Minh Đức**

## Bài T8/267

**Đề bài.** Cho dãy số $(u_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi:
$$u_0 = 3,\quad u_1 = 11,\quad u_{n+2} = 2u_{n+1} + 7u_n \quad \text{với } n = 0, 1, 2, \dots$$
Tìm các số nguyên dương lẻ $a$ sao cho với các số nguyên dương $m$ và $n$ tùy ý luôn tìm được số nguyên dương $k$ thỏa mãn $u_n^k - a \;\vdots\; 2^m$.

**Lời giải** (của bạn Vũ Thành Long, lớp 10A1, PTCT ĐHSP Hà Nội). Bằng quy nạp dễ dàng chứng minh được $u_n \equiv 3 \pmod{8}$.

*Điều kiện cần:* Chọn $n = 1,\; m = 3$ thì $\exists k$ sao cho $11^k \equiv a \pmod{8} \iff 3^k \equiv a \pmod{8}$. Vì $3^k \equiv 1$ hoặc $3^k \equiv 3 \pmod{8}$ do đó $a \equiv 1$ hoặc $a \equiv 3 \pmod{8}$.

*Điều kiện đủ:* Giả sử $a \equiv 1$ hoặc $a \equiv 3 \pmod{8}$. Với $m = 1$ chọn $k = 1$, với $m = 2, 3$ chọn $k$ chẵn nếu $a \equiv 1 \pmod{8}$ và chọn $k$ lẻ nếu $a \equiv 3 \pmod{8}$.

Xét $m \ge 3$. Ta chứng minh bằng quy nạp theo $m$. Với $m = 3$ đúng. Giả sử khẳng định đúng với $m$: tồn tại $k_m$ sao cho $u_n^{k_m} - a = 2^m b$.
- Nếu $b$ chẵn thì $u_n^{k_m} - a \equiv 0 \pmod{2^{m+1}}$ do đó chọn $k_{m+1} = k_m$.
- Nếu $b$ lẻ ta chọn $k_{m+1} = k_m + 2^{m-2}$. Khi đó:
  $$u_n^{2^{m-2}} - 1 = (u_n - 1)(u_n + 1)(u_n^2 + 1)\cdots(u_n^{2^{m-3}} + 1) = 2^m q_m \quad \text{với } q_m \text{ lẻ}$$
  bởi vì $u_n^2 - 1 = (u_n - 1)(u_n + 1) = 8q$ ($q$ lẻ). Thành thử:
  $$u_n^{k_{m+1}} - a = u_n^{2^{m-2}}(u_n^{k_m} - a) + a(u_n^{2^{m-2}} - 1) = 2^m\Bigl[u_n^{2^{m-2}}b + aq_m\Bigr] \;\vdots\; 2^{m+1}.$$

*Nhận xét:* Ngay trước khi đính chính đề, một số bạn (Nguyễn Ngọc Huy, Trần Duy Dương) đã phát hiện thấy chỉ với $a \equiv 1$ hoặc $3 \pmod{8}$ thì kết luận mới đúng. Bạn Đào Văn Sáng (Hưng Yên) nhận xét đúng rằng bài toán này là sự tổng quát bài toán số 5 thi HS giỏi quốc gia năm học 96–97. Các bạn có lời giải tốt đến từ Hà Nội, Hải Dương, Vĩnh Phúc, Nghệ An. — **Đặng Hùng Thắng**

## Bài T9/267

**Đề bài.** Cho tam giác $ABC$. Trên tia đối của tia $CA$ lấy điểm $D$ sao cho $CD = CB$. Lấy điểm $E$ sao cho $AE = AB$, $\angle BAE = \angle BCA$ và đường thẳng $AB$ cắt đoạn thẳng $DE$ tại điểm $M$ nào đó. Chứng minh rằng $M$ là trung điểm của $DE$ khi và chỉ khi $\angle ACB = 2\angle BAC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/figures/giai-t9-267.svg' | relative_url }}" alt="Hình vẽ bài T9/267">
  <figcaption>Minh họa hình vẽ bài T9/267</figcaption>
</figure>

**Lời giải.**

*Cách 1* (Hàn Thế Anh, ĐHSP Hà Nội; Phạm Tuấn Anh, ĐHKHTN TP Hồ Chí Minh; Đỗ Mạnh Tùng, Vĩnh Phúc; Phạm Hồng Quân, Hải Dương và nhiều bạn khác). Đặt $BC = a,\; CA = b,\; AE = AB = c,\; \angle BAC = A,\; \angle ACB = C$. Thế thì dễ thấy rằng $M$ là trung điểm của $DE$ khi và chỉ khi $S_{AMD} = S_{AME}$, và do đó ta được:
$$\begin{aligned}
\overrightarrow{DM} = \overrightarrow{ME} &\iff AM\cdot AD\sin A = AM\cdot AE\sin C \\
&\iff (a + b)\sin A = c\sin C \iff (\sin A + \sin B)\sin A = \sin^2 C \\
&\iff \sin A\sin B = \sin^2 C - \sin^2 A = (\sin C + \sin A)(\sin C - \sin A) \\
&\iff \sin A\sin B = \sin(C + A)\sin(C - A) \\
&\iff \sin A = \sin(C - A) \iff A = C - A \iff 2A = C
\end{aligned}$$
(trường hợp $C - A = \pi - A$ không xảy ra vì $C < \pi$).

*Cách 2* (Dựa theo Ngô Quốc Anh, ĐHKHTN-ĐHQG Hà Nội; Nguyễn Hải Viễn, Quảng Ngãi). Tóm tắt cách giải bằng phép dời hình: Đặt $(\overrightarrow{AE}, \overrightarrow{AB}) = (\overrightarrow{CA}, \overrightarrow{CB}) = 2\gamma$ và $(\overrightarrow{CB}, \overrightarrow{CD}) = \beta$. Xét các phép quay tâm $A$ và tâm $C$ như sau: $Q_A^{2\gamma}: E \mapsto B$ và $Q_C^{\beta}: B \mapsto D$. Vì $2\gamma + \beta = \pi$ nên tích hai phép quay trên $Q_C^{\beta}\circ Q_A^{2\gamma}: E \mapsto D$ là phép đối xứng tâm với tâm $P$ là trung điểm của $DE$. Từ đó $M \equiv P \iff 2\angle BAC = \angle ACB$.

*Cách 3* (Vũ Thái Sơn, ĐHKHTN-ĐHQG Hà Nội và một số bạn khác). Gọi $F$ là điểm đối xứng của $E$ qua $A$. Đặt $\angle BAE = \angle ACB = 2\gamma$, sử dụng định lí góc ngoài của tam giác ta được $\angle CBD = \angle CDB = \angle ABF = \angle AFB = \gamma$, và do đó $\angle AFB = \angle ADB$ ($= \gamma$). Suy ra $ABDF$ là một tứ giác nội tiếp, và ta được $\angle BAD = \angle BFD$, nghĩa là $\angle BAC = \angle BFD$. Từ đó suy ra:
$$\begin{aligned}
\overrightarrow{DM} = \overrightarrow{ME} &\iff AM \parallel FD \text{ tức là } AB \parallel DF \\
&\iff \angle AFD = \angle EAB\; (= 2\gamma) \iff \angle BFD = \gamma \\
&\iff \angle BAC = \gamma = \frac{1}{2}\angle ACB \iff \angle ACB = 2\angle BAC \quad \text{(đpcm)}.
\end{aligned}$$

*Nhận xét:* Ngoài ba lời giải nêu trên, nhiều bạn đưa ra lời giải tương tự cách 3 chỉ dùng kiến thức lớp 8–9; bạn Kim Đình Thái (ĐHSP Hà Nội) đưa ra 5 lời giải khác nhau. Đông đảo các bạn trên cả nước có lời giải tốt. — **Nguyễn Đăng Phát**

## Bài T10/267

**Đề bài.** Gọi $V$ là thể tích của hình tứ diện với độ dài các cạnh là $a_1, a_2, a_3, a_4, a_5, a_6$. Chứng minh rằng:
$$V \le \frac{\sqrt{2}}{12}\left(\frac{\sqrt{a_1} + \sqrt{a_2} + \sqrt{a_3} + \sqrt{a_4} + \sqrt{a_5} + \sqrt{a_6}}{6}\right)^6.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/figures/giai-t10-267.svg' | relative_url }}" alt="Hình vẽ bài T10/267: Tứ diện ABCD nội tiếp hình hộp ANDQMBPC">
  <figcaption>Tứ diện $ABCD$ nội tiếp hình hộp $ANDQMBPC$</figcaption>
</figure>

**Lời giải.** Xét tứ diện $ABCD$ có thể tích $V$ và $AB = a_1,\; AC = a_2,\; AD = a_3,\; BC = a_4,\; BD = a_5,\; CD = a_6$. Lập hình hộp $ANDQMBPC$ có thể tích $V_1$ sao cho sáu đường chéo của mặt bên hình hộp là các cạnh của tứ diện $ABCD$. Dễ thấy:
$$V_1 = 3V. \tag{1}$$
Từ công thức tính diện tích hình bình hành có:
$$S_{AMBN} \le \frac{1}{2}AB\cdot MN = \frac{1}{2}a_1 a_6.$$
Tương tự $S_{BNDP} \le \dfrac{1}{2}a_2 a_5$, $S_{BMCP} \le \dfrac{1}{2}a_3 a_4$.

Tính thể tích hình hộp:
$$V_1^2 \le (AK\cdot S_{BMCP})(AH\cdot S_{BNDP}) \le \frac{1}{4}a_2 a_5 a_3 a_4 \cdot AK\cdot AN \le \frac{1}{4}a_2 a_5 a_3 a_4 \cdot S_{AMBN} \le \frac{1}{8}a_1 a_2 a_3 a_4 a_5 a_6. \tag{2}$$
Từ (1) và (2) suy ra $9V^2 = V_1^2 \le \dfrac{1}{8}a_1 a_2 a_3 a_4 a_5 a_6$. Áp dụng BĐT Côsi cho $6$ số ta được:
$$V \le \frac{\sqrt{2}}{12}\sqrt{a_1 a_2 a_3 a_4 a_5 a_6} \le \frac{\sqrt{2}}{12}\left(\frac{\sqrt{a_1} + \sqrt{a_2} + \sqrt{a_3} + \sqrt{a_4} + \sqrt{a_5} + \sqrt{a_6}}{6}\right)^6.$$
Đẳng thức cuối cùng xảy ra khi mọi đẳng thức ở trên xảy ra, tức là khi $a_1 = a_2 = a_3 = a_4 = a_5 = a_6$.

*Nhận xét:* Một số bạn chứng minh bổ đề $V \ge \dfrac{1}{6}h_A h_B h_C$ hoặc áp dụng bài T10/245 (số 249). Nhiều bạn trên cả nước có lời giải đúng và gọn. — **Việt Hải**

## Bài L1/267

**Đề bài.** Cho mạch điện có sơ đồ như trên hình vẽ. $L$ là cuộn dây thuần cảm; điện trở của ampe kế và dây nối không đáng kể; điện trở của vôn kế vô cùng lớn. Đặt vào hai đầu $A, B$ của mạch điện một hiệu điện thế xoay chiều $u_{AB} = U_0\sin(2\pi ft)$ có hiệu điện thế cực đại $U_0$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/figures/giai-l1-267-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều bài L1/267">
  <figcaption>Sơ đồ mạch điện bài L1/267</figcaption>
</figure>

1. Khi tần số dòng điện bằng $f_1 = 50\text{ Hz}$, người ta thấy ampe kế chỉ $\dfrac{\sqrt{3}}{2}\text{ A}$; các vôn kế $V_1, V_2$ chỉ $U_1 = 100\text{ V}$, $U_2 = 100\sqrt{3}\text{ V}$; hiệu điện thế tức thời giữa hai đầu các vôn kế lệch pha nhau $\dfrac{\pi}{2}$. Hãy tính $R, L, C, U_0$. Viết biểu thức của hiệu điện thế giữa hai đầu cuộn cảm.
2. Thay đổi tần số dòng điện đến giá trị bằng $f_2$ thì người thấy hiệu điện thế giữa hai đầu vôn kế $V_2$ lệch pha $\dfrac{\pi}{4}$ so với hiệu điện thế giữa hai bản tụ điện. Tính $f_2$. Viết biểu thức của hiệu điện thế giữa hai bản tụ điện. Hãy cho biết hiệu điện thế hiệu dụng giữa hai bản tụ điện khi đó có đạt giá trị cực đại không? Nếu có, hãy giải thích.

**Hướng dẫn giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/figures/giai-l1-267-vecto.svg' | relative_url }}" alt="Giản đồ vectơ bài L1/267">
  <figcaption>Giản đồ vectơ hiệu điện thế bài L1/267</figcaption>
</figure>

1. Vẽ giản đồ vectơ, chọn $\vec{I}$ làm trục gốc (trục pha), vẽ $\vec{U}_R, \vec{U}_L, \vec{U}_C$, rồi $\vec{U}_1 = \vec{U}_L + \vec{U}_R$, $\vec{U}_2 = \vec{U}_R + \vec{U}_C$, $\vec{U}_{AB} = \vec{U}_R + \vec{U}_L + \vec{U}_C$, sao cho theo đề bài $\vec{U}_1 \perp \vec{U}_2$. Ta có:
   $$\sqrt{R^2 + Z_L^2} = \frac{U_1}{I} = \frac{200}{\sqrt{3}} \tag{1}$$
   $$\sqrt{R^2 + Z_C^2} = \frac{U_2}{I} = 200 \tag{2}$$
   $$|\operatorname{tg}\varphi_{RL}| = |\operatorname{cotg}\varphi_{RC}| \implies R^2 = Z_L\cdot Z_C. \tag{3}$$
   Từ (1), (2), (3) tìm được:
   $$R = 100\,\Omega;\qquad Z_L = \frac{100}{\sqrt{3}}\,\Omega \implies L = \frac{Z_L}{\omega} = \frac{1}{\sqrt{3}\pi} \approx 0{,}18\text{ H};$$
   $$Z_C = \frac{300}{\sqrt{3}}\,\Omega \implies C = \frac{1}{\omega Z_C} \approx 18{,}4\,\mu\text{F}.$$
   Từ đó $Z = \sqrt{R^2 + (Z_L - Z_C)^2} = 100\sqrt{\dfrac{7}{3}}\,\Omega \implies U_{AB} = IZ = 50\sqrt{7} \approx 132\text{ V}$ và $U_0 = U_{AB}\sqrt{2} \approx 186{,}5\text{ V}$.

   Theo giản đồ, độ lệch pha giữa $u_{AB}$ và $u_C$ là:
   $$|\operatorname{tg}\varphi_C| = \frac{U_R}{U_C - U_L} = \frac{R}{Z_C - Z_L} = \frac{\sqrt{3}}{2} \implies |\varphi_C| \approx 0{,}71\text{ rad}.$$
   Suy ra $u_L$ sớm pha so với $u_{AB}$ một góc $\pi - 0{,}71 \approx 2{,}43\text{ rad}$. Mặt khác $U_L = IZ_L = 50\text{ V}$. Biểu thức của $u_L$ là:
   $$u_L \approx 50\sqrt{2}\sin(100\pi t + 2{,}43)\text{ (V)}.$$

2. Theo giản đồ vectơ, độ lệch pha giữa $u_2$ và $u_C$:
   $$|\operatorname{tg}\varphi_{2C}| = \frac{U'_R}{U'_C} = \frac{R}{Z'_C} = \operatorname{tg}\frac{\pi}{4} = 1 \implies R = Z'_C$$
   $$\implies \frac{1}{\omega' C} = 100 \implies \omega' = \frac{1}{100C} = 100\sqrt{3}\pi\text{ rad/s} \implies f_2 = \frac{\omega'}{2\pi} = 50\sqrt{3}\text{ Hz}$$
   $$\implies Z'_L = \omega' L = 100\,\Omega = Z'_C.$$
   Như vậy $Z'_L = Z'_C \implies \operatorname{tg}\varphi' = 0 \implies \varphi' = 0$: trong mạch có cộng hưởng điện, $u_{AB}$ và $i$ cùng pha và cường độ hiệu dụng của dòng điện đạt giá trị cực đại: $I' = \dfrac{U_{AB}}{Z'} = \dfrac{U_{AB}}{R} = \dfrac{\sqrt{7}}{2}\text{ (A)}$.

   Hiệu điện thế hiệu dụng giữa hai bản tụ điện đạt giá trị bằng $U'_C = I'\cdot Z'_C = 50\sqrt{7}\text{ (V)}$, và $U'_{C0} = U'_C\sqrt{2} = 50\sqrt{7}\cdot\sqrt{2} \approx 187\text{ (V)}$. Vì $u_C$ trễ pha góc $\dfrac{\pi}{2}$ so với $u_{AB}$, nên biểu thức của $u'_C$ là:
   $$u'_C \approx 187\sin\left(100\pi\sqrt{3}t - \frac{\pi}{2}\right)\text{ (V)}.$$
   Mặt khác $U_C = IZ_C = \dfrac{\sqrt{3}}{2}\cdot 100\sqrt{3} = 150\text{ V} > 50\sqrt{7} = U'_C \implies U'_C$ không đạt cực đại ($U'_C$ đạt cực đại khi tần số $f'_2 = 25\sqrt{6}\text{ Hz}$).

*Nhận xét:* Nhiều bạn ở Đà Nẵng, Hà Nội, Phú Thọ, Bắc Ninh, Yên Bái, Nghệ An, Thừa Thiên – Huế, Thanh Hóa, Quảng Ngãi, Hải Phòng, TP Hồ Chí Minh, Hải Dương, Quảng Bình, Bắc Giang, Hà Tĩnh, Vĩnh Phúc có lời giải đầy đủ và đúng. — **Mai Anh**

## Bài L2/267

**Đề bài.** Một thấu kính mỏng $L_1$ làm bằng thủy tinh chiết suất $1{,}5$ có một mặt lồi và một mặt phẳng, bán kính mặt lồi là $15\text{ cm}$. Một thấu kính phẳng lõm $L_2$, mặt lõm vừa lắp khít mặt lồi của $L_1$. Khi ghép $L_1$ và $L_2$ sát nhau, chiếu một chùm sáng song song với trục chính của hệ, đặt mắt sau $L_2$ hứng chùm tia ló, ta nhìn thấy có một chấm sáng chói nằm trên trục chính và cách $L_1$ là $15\text{ cm}$. Tách $L_1$ và $L_2$ ra, lắp vào $2$ đầu một ống chứa đầy nước (xem hình vẽ), chiết suất của nước là $\dfrac{4}{3}$. Hỏi chiều dài ống nước là bao nhiêu để chùm sáng song song với trục chính của $L_1$ sau khi đi ra khỏi $L_2$ vẫn là chùm sáng song song.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/271/figures/giai-l2-267.svg' | relative_url }}" alt="Hệ thấu kính L1, L2 lắp ở hai đầu ống nước bài L2/267">
  <figcaption>Hệ thấu kính $L_1, L_2$ và ống nước tương đương $L'_1, L'_2$</figcaption>
</figure>

**Hướng dẫn giải.** Tiêu cự của $L_1$:
$$f_1 = \frac{R}{n - 1} = \frac{15}{1{,}5 - 1} = 30\text{ (cm)}.$$
Tiêu cự $f$ của hệ ghép sát $L_1 L_2$:
$$\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2} \implies f_2 = \frac{f_1 f}{f_1 - f}.$$
Theo đề bài $f = \pm 15\text{ cm}$. Vì $f_2 < 0$ nên ta có $f = -15\text{ cm}$ và $f_2 = -10\text{ cm}$.

Ống nước tương đương quang hệ gồm $2$ thấu kính mỏng $L'_1, L'_2$ tiêu cự $f'_1, f'_2$ ở $2$ đầu (ghép sát với $L_1, L_2$, xem hình vẽ), được ngăn cách bởi một bản mặt song song có bề dày $l$, chiết suất $n_0 = \dfrac{4}{3}$. Vì thấu kính mỏng nên $l$ cũng chính là chiều dài ống nước. Ta có:
$$f'_2 = -f'_1 = \frac{R}{n_0 - 1} = 45\text{ cm} \quad \left(n_0 = \frac{4}{3} \text{ là chiết suất của nước}\right).$$
Kí hiệu $F_1, F_2$ là tiêu cự của các hệ ghép sát $L_1 L'_1$ và $L_2 L'_2$, ta có:
$$F_1 = \frac{f_1 f'_1}{f_1 + f'_1} = 90\text{ cm},\qquad F_2 = \frac{f_2 f'_2}{f_2 + f'_2} = -\frac{90}{7}\text{ cm}.$$
Theo đề bài chùm sáng ra khỏi $L_2$ vẫn là chùm sáng song song, muốn vậy chùm sáng qua hệ ghép sát $L_1 L'_1$ và bản mặt song song phải hội tụ tại tiêu điểm vật của hệ ghép sát $L_2 L'_2$, nghĩa là phải có:
$$F_1 + l\left(1 - \frac{1}{n_0}\right) = l + |F_2| \implies l = n_0(F_1 - |F_2|) = \frac{4}{3}\left(90 - \frac{90}{7}\right) = \frac{720}{7} \approx 103\text{ cm}.$$

*Nhận xét:* Các bạn Lê Cường (Hà Nội), Nguyễn Minh Chính (Hà Tây), Nguyễn Văn Nghị (Hải Phòng), Nguyễn Đình Đoàn (Bắc Ninh), Nguyễn Xuân Linh (Nghệ An) có lời giải đầy đủ và đúng. — **Mai Anh**
