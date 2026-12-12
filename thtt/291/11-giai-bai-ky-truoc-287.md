---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 287)"
slug: "11-giai-bai-ky-truoc-287"
section: "Giải bài kì trước"
author: "Tố Nguyên, Vũ Đình Hòa, Mai Thế Duy, Vũ Kim Thủy, Việt Hải, Đặng Hùng Thắng, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Minh Hà, Nguyễn Đăng Phất, Mai Anh"
issue: 291
month: "09"
year: 2001
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/291/11-giai-bai-ky-truoc-287/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/287

*Giả sử $a$ và $b$ là các số nguyên dương sao cho $2a - 1$, $2b - 1$ và $a + b$ đều là các số nguyên tố. Chứng minh rằng $a^b + b^a$ và $a^a + b^b$ đều không chia hết cho $a + b$.*

**Lời giải** *(của Vũ Quang Thanh, 9B, THCS Nguyễn Hữu Tiến, Duy Tiên, Hà Nam).*

Vì $2a - 1$ và $2b - 1$ là các số nguyên tố nên $a, b > 1$, mà $a + b$ là số nguyên tố nên $a + b$ lẻ. Không giảm tổng quát ta giả sử $a$ chẵn, $b$ lẻ.

Vì $b$ lẻ nên $(a^b + b^b) \vdots (a + b)$.

Giả sử $(a^b + b^a) \vdots (a + b)$ thì $(b^{|a - b|} - 1) \vdots (a + b) \quad (1)$ (vì nếu $b^a$ hoặc $b^b$ chia hết cho $(a + b)$ thì số nguyên tố $a + b$ là ước của $b \implies$ mâu thuẫn).

Mà theo định lí Fecma nhỏ thì
$$(b^{a + b - 1} - 1) \vdots (a + b). \qquad (2)$$

Các bạn tự chứng minh bổ đề sau: *Với mỗi số nguyên tố $p > 2$, và $x$ không chia hết cho $p$, $d$ là số nhỏ nhất thỏa mãn $(x^d - 1) \vdots p$ thì với số $m$ bất kì thỏa mãn $(x^m - 1) \vdots p$, ta có $m \vdots d$.*

Áp dụng vào $(1)$, $(2)$ ta có: nếu tồn tại $d$ dương nhỏ nhất thỏa mãn $(b^d - 1) \vdots (a + b)$ thì $|a - b| \vdots d$ và $(a + b - 1) \vdots d$. Suy ra $2a - 1$ hoặc $2b - 1$ chia hết cho $d$. Nhưng $2a - 1$ và $2b - 1$ đều nguyên tố suy ra $d = 1$. Vậy ta có $(b - 1) \vdots (a + b)$, vô lí. Do đó $(a^b + b^a) \not\vdots (a + b)$. Với $(a^a + b^b) \vdots (a + b)$, bằng cách chứng minh tương tự ta cũng thấy điều đó vô lí.

Vậy $a^b + b^a$ và $a^a + b^b$ đều không chia hết cho $a + b$.

*Nhận xét:* Các bạn Trần Quốc Hoàn (Hải Dương) và Nguyễn Duy Hiếu (Hà Nội) cũng có lời giải đúng. — **Tố Nguyên**

## Bài T2/287

*Tìm giá trị nhỏ nhất của biểu thức*
$$\frac{x - t}{t + y} + \frac{t - y}{y + z} + \frac{y - z}{z + x} + \frac{z - x}{x + t}$$
*trong đó $x, y, z, t$ là các số dương.*

**Lời giải** *(của nhiều bạn).*

Sử dụng bất đẳng thức Côsi ta dễ dàng có bất đẳng thức $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ với $a, b > 0$. Đẳng thức xảy ra chỉ khi $a = b$.

Đặt $A = \dfrac{x - t}{t + y} + \dfrac{t - y}{y + z} + \dfrac{y - z}{z + x} + \dfrac{z - x}{x + t}$, ta có:
$$\begin{aligned}
A &= \left(\frac{x - t}{t + y} + 1\right) + \left(\frac{t - y}{y + z} + 1\right) + \left(\frac{y - z}{z + x} + 1\right) + \left(\frac{z - x}{x + t} + 1\right) - 4 \\
&= \frac{x + y}{t + y} + \frac{t + z}{y + z} + \frac{y + x}{z + x} + \frac{z + t}{x + t} - 4 \\
&= (x + y)\left(\frac{1}{t + y} + \frac{1}{z + x}\right) + (z + t)\left(\frac{1}{y + z} + \frac{1}{x + t}\right) - 4 \\
&\ge (x + y)\frac{4}{x + y + z + t} + (z + t)\frac{4}{x + y + z + t} - 4 = 4 - 4 = 0.
\end{aligned}$$

Đẳng thức xảy ra khi $t + y = x + z$ và $y + z = x + t \iff x = y$ và $z = t$.

Vậy giá trị nhỏ nhất cần tìm của $A$ là $0$ khi $x = y$ và $z = t$.

*Nhận xét:* Nhiều bạn kết luận sai điều kiện đạt giá trị nhỏ nhất là $x = y = z = t$. Nhiều bạn ở Phú Yên, Bình Thuận, Hòa Bình, Yên Bái có lời giải đầy đủ và ngắn gọn. — **Vũ Đình Hòa**

## Bài T3/287

*Giải phương trình*
$$\sqrt[4]{17 - x^8} - \sqrt[3]{2x^8 - 1} = 1.$$

**Lời giải** *(dựa theo Hoàng Thị Phương, 8C, THCS Dân tộc nội trú Yên Bình, Yên Bái và nhiều bạn khác).*

Đặt $u = \sqrt[4]{17 - x^8}$ ($u \ge 0$); $v = \sqrt[3]{2x^8 - 1}$. Ta có hệ:
$$\begin{cases} u - v = 1 \\ 2u^4 + v^3 = 33 \end{cases} \iff \begin{cases} v = u - 1 \\ 2u^4 + (u - 1)^3 = 33. \end{cases} \qquad (*)$$
Ta có:
$$(*) \iff 2u^4 + u^3 - 3u^2 + 3u - 34 = 0 \iff (u - 2)(2u^3 + 5u^2 + 7u + 17) = 0$$
$$\iff u = 2 \quad (\text{vì } 2u^3 + 5u^2 + 7u + 17 > 0 \text{ với } u \ge 0).$$
Từ đó $\sqrt[4]{17 - x^8} = 2 \iff x^8 = 1 \iff x = \pm 1$. Thử lại đúng.

*Nhận xét:* Ngoài cách trên, nhiều bạn xét $3$ trường hợp $x^8 > 1$, $x^8 < 1$, $x^8 = 1$. Hai sai lầm hay gặp là để thiếu nghiệm $x = -1$ hoặc đặt điều kiện cho căn bậc lẻ không âm. Rất đông học sinh THCS trên cả nước gửi lời giải tốt. — **Mai Thế Duy**

## Bài T4/287

*Cho hình vuông $ABCD$. Hai đường chéo cắt nhau tại $E$. Một đường thẳng nào đó đi qua $A$, cắt đường thẳng $BC$ tại $M$ và cắt đường thẳng $CD$ tại $N$. Gọi $K$ là giao điểm của các đường thẳng $EM$ và $BN$. Chứng minh rằng $CK \perp BN$.*

**Lời giải.** Xét trường hợp $M$ thuộc cạnh $BC$ và khi đó $N$ nằm trên $CD$ kéo dài về phía $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-07-t4-287-hinh-vuong.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/287">
  <figcaption>Hình vẽ Bài T4/287</figcaption>
</figure>

Lấy $I$ trên cạnh $BA$ sao cho $IB = CM$. Ta có $\triangle IBE = \triangle MCE$ (c.g.c). Suy ra $EI = EM$. Ta lại có $\angle MEC = \angle BEI$ nên $\triangle MEI$ vuông cân. Từ đó $\angle EMI = 45^\circ = \angle BCE$.

Ta có $\dfrac{IB}{AB} = \dfrac{CM}{AD} = \dfrac{MN}{AN}$. Nên $IM \parallel BN$. Suy ra $\angle BCE = \angle EMI = \angle BKE$. Do đó tứ giác $BECK$ nội tiếp. Từ $\angle BEC = 90^\circ$ ta suy ra $\angle CKB = 90^\circ$. Vậy $CK \perp BN$.

Các trường hợp $M$ nằm trên $BC$ kéo dài về phía $C$, $M$ nằm trên $BC$ kéo dài về phía $B$ ta chứng minh tương tự.

*Nhận xét:* Số đông các bạn không xét đủ các trường hợp mà mặc nhiên coi chỉ có $1$ trường hợp như hình vẽ. Nhiều bạn từ Thái Nguyên, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hà Nam, Hải Phòng, Nam Định, Nghệ An có lời giải tốt. — **Vũ Kim Thủy**

## Bài T5/287

*Cho tam giác vuông cân $ABC$ với $\angle A = 90^\circ$. Gọi $I$ là tâm đường tròn nội tiếp tam giác, $M$ là trung điểm của $AC$. Đường thẳng $MI$ cắt $AB$ tại $N$. Gọi $E$ là trung điểm của $IN$, $F$ là điểm trên cạnh $BC$ sao cho $FC = 3FB$. Đường thẳng $EF$ cắt $AB$ tại $D$, cắt đường thẳng $AI$ tại $K$. Chứng minh rằng tam giác $ADK$ cân.*

**Lời giải.** Kẻ $IH \perp BC$ và $IG \perp AB$. Vì $MH \parallel AB$ nên
$$\frac{AN}{MH} = \frac{IA}{IH}. \qquad (1)$$
Do $BI$ là đường phân giác của $\triangle ABH$ nên
$$\frac{IA}{IH} = \frac{BA}{BH}. \qquad (2)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-08-t5-287-tam-giac-vuong-can.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/287">
  <figcaption>Hình vẽ Bài T5/287</figcaption>
</figure>

Từ $(1)$, $(2)$ và do $AB = 2MH$ nên $AN \cdot BH = MH \cdot AB = \dfrac{1}{2}AB^2 = BH^2 \implies AN = BH$.

Từ đó $BN = AB - AN = AB - BH = AB - BG = AG = IG \implies BN = IH \quad (3)$.

Ta đưa về bài toán phụ: *Cho tam giác thường $ABH$ ($AB > AH$). Gọi $N$ và $I$ lần lượt là các điểm trên cạnh $AB$ và $AH$ sao cho $BN = IH$. Gọi $E$ và $F$ là trung điểm của $NI$ và $BH$ tương ứng. Thế thì $EF$ song song với đường phân giác trong $At$ của $\triangle ABH$.*

Để chứng minh gọi $J$ là trung điểm của $BI$. Theo tính chất đường trung bình của tam giác ta có $EJ \parallel BN$ và $2EJ = BN$, $JF \parallel IH$ và $2JF = IH$. Từ đó $\triangle EJF$ cân. Kẻ $At \parallel EF$ thì $\angle A_1 = \angle JEF = \angle JFE = \angle A_2$ nên $At$ là đường phân giác trong của góc $BAH$.

Trở lại bài toán: Vì $DK \parallel At$ nên $\angle ADK = \angle A_1 = \angle A_2 = \angle AKD$ nghĩa là $\triangle ADK$ cân tại $A$ (đpcm).

*Nhận xét:* 1) Nhiều bạn phát hiện đề ra in nhầm "$AC$" thành "$AI$" và tự sửa lại đúng. 2) Hai bạn Nguyễn Quang Tùng (Hà Nội) và Lê Bảo Khánh (Hà Tây) phát hiện thêm nếu $F'$ là trung điểm của $HC$ ($F'B = 3F'C$) và $F'E$ cắt $AB$ ở $D'$, cắt $AI$ tại $K'$ thì $\triangle AD'K'$ cũng cân ở $A$ (vì $\triangle ANH$ cân ở $A$ và $EF' \parallel NH$). Nhiều bạn ở Yên Bái, Vĩnh Phúc, Hòa Bình, Hà Tây, Bắc Ninh, Hải Dương, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An có lời giải gọn. — **Việt Hải**

## Bài T6/287

*Chứng minh rằng phương trình sau có vô số nghiệm nguyên:*
$$x^3 + y^3 + z^3 + t^3 = 2S^3 - 1$$
*trong đó $S$ là tổng của $n$ số nguyên dương đầu tiên, $n$ là một số nguyên dương cho trước.*

**Lời giải.** Rõ ràng phương trình có một nghiệm riêng $(x_0, y_0, z_0, t_0) = (S, S, -1, 0)$. Ta sẽ tìm các nghiệm khác dưới dạng $x = S - r$, $y = S + r$, $z = -(l + 1)$, $t = l$. Khi đó $x^3 + y^3 + z^3 + t^3 = 2S^3 - 1$ tương đương với:
$$2Sr^2 - l^2 - l = 0 \iff (2l + 1)^2 - 8Sr^2 = 1. \qquad (1)$$
Đặt $u = 2l + 1 \implies u^2 - 4n(n + 1)r^2 = 1 \quad (2)$.

Ta chỉ cần chứng minh phương trình $(1)$ có vô số nghiệm nguyên dương $(r, l) \iff$ phương trình $(2)$ có vô số nghiệm nguyên dương $(u, r)$ (bởi vì nghiệm $u$ của $(2)$ chắc chắn là số lẻ). Phương trình $(2)$ hiển nhiên có một nghiệm $u_0 = 2n + 1$, $r_0 = 1$. Đặt $d = 4n(n + 1)$. Nếu $(u_n, r_n)$ là một nghiệm của $(2)$ thì
$$\begin{cases} u_{n+1} = u_0 u_n + d r_0 r_n \\ r_{n+1} = r_0 u_n + u_0 r_n \end{cases}$$
cũng là nghiệm của $(2)$. Thật vậy:
$$u_{n+1}^2 - d r_{n+1}^2 = (u_0 u_n + d r_0 r_n)^2 - d(r_0 u_n + u_0 r_n)^2 = (u_n^2 - d r_n^2)(u_0^2 - d r_0^2) = 1.$$
Vì $u_{n+1} > u_n$, $r_{n+1} > r_n$ nên ta có đpcm.

*Nhận xét:* 1) Phương trình $x^2 - dy^2 = 1$ là phương trình Pell, có vô số nghiệm nguyên dương khi $d$ không chính phương; kết luận vẫn đúng với mọi $S$ nguyên dương mà $2S$ không là số chính phương. 2) Do sơ suất đề bài in nhầm thành $3S^3 - 1$, Tòa soạn xin thành thật cáo lỗi cùng bạn đọc. — **Đặng Hùng Thắng**

## Bài T7/287

*Cho các số thực $a > 0, a \ne 1, b > 0, b \ne 1$. Chứng minh rằng phương trình*
$$\log_a^4 y + \log_b^4 x + 3\log_a^2 x \cdot \log_b^2 y - 8\log_a y \cdot \log_b x - 16(\log_a^2 y + \log_b^2 x) + 80 = 0 \qquad (*)$$
*có hai nghiệm, và gọi hai nghiệm đó là $(x_1, y_1)$, $(x_2, y_2)$ thì $x_1 + x_2 + y_1 + y_2 > 4$.*

**Lời giải.** Điều kiện: $x > 0, y > 0$. Đặt $u = \log_a y$, $v = \log_b x$. Chú ý $\log_a x \cdot \log_b y = \log_a b \cdot \log_b x \cdot \log_b a \cdot \log_a y = uv$.

Do đó phương trình $(*)$ tương đương với:
$$0 = u^4 + v^4 + 3u^2v^2 - 8uv - 16(u^2 + v^2) + 80 = (u^2 + v^2 - 8)^2 + (uv - 4)^2$$
$$\iff \begin{cases} u^2 + v^2 = 8 \\ uv = 4 \end{cases} \iff \left[\begin{aligned} u = v &= 2 \\ u = v &= -2 \end{aligned}\right.$$
$$\iff \left[\begin{aligned} \log_a y = \log_b x &= 2 \\ \log_a y = \log_b x &= -2 \end{aligned}\right. \iff \left[\begin{aligned} x &= b^2,\; y = a^2 \\ x &= \frac{1}{b^2},\; y = \frac{1}{a^2}. \end{aligned}\right.$$
Bởi vậy
$$x_1 + x_2 + y_1 + y_2 = b^2 + \frac{1}{b^2} + a^2 + \frac{1}{a^2} > 2 + 2 = 4 \quad (\text{do } a \ne 1).$$

*Nhận xét:* Tòa soạn nhận được lời giải của gần $300$ bạn, hầu hết đều giải như trên. — **Nguyễn Minh Đức**

## Bài T8/287

*Giả sử phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có $2$ nghiệm phân biệt. Xét dãy số $\{x_n\}$ ($n = 0, 1, 2, \dots$) được xác định bởi số $x_0$ cho trước và các điều kiện $x_n(ax_{n-1} + b) + c = 0$ với $n = 1, 2, \dots$. Hãy tìm $\lim_{n \to \infty} x_n$ theo $x_0$.*

**Lời giải** *(theo cách của Nguyễn Đức Nhật, 12B Toán, ĐHKHTN – ĐHQG Hà Nội).*

Gọi $2$ nghiệm của phương trình là $m$ và $p$, giả sử $|m| \le |p|$. Suy ra $p \ne 0$. Khi đó:
$$x_n(ax_{n-1} + b) + c = 0 \iff x_n\left(x_{n-1} + \frac{b}{a}\right) + \frac{c}{a} = 0$$
$$\iff x_n(x_{n-1} - (p + m)) + mp = 0 \iff (x_n - p)(x_{n-1} - p) + p(x_{n-1} - p) - m(x_n - p) = 0. \qquad (*)$$

Từ $(*)$ suy ra ngay kết quả:
- Nếu $x_0 = p$ thì $x_n = p$, $\forall n = 1, 2, \dots$. Suy ra $\lim_{n \to \infty} x_n = p$.
- Nếu $x_0 = m$ thì $x_n = m$, $\forall n = 1, 2, \dots$. Suy ra $\lim_{n \to \infty} x_n = m$.
- Nếu $x_0 \ne p$ và $x_0 \ne m$ thì $x_n \ne p$ và $x_n \ne m$ ($\forall n$). Đặt $z_n = \dfrac{1}{x_n - p} \iff x_n = p + \dfrac{1}{z_n}$, ta được:
$$1 + pz_n - mz_{n-1} = 0 \iff z_n = \frac{m}{p}z_{n-1} - \frac{1}{p}, \quad n = 1, 2, \dots$$
Xét phương trình $x = \dfrac{m}{p}x - \dfrac{1}{p} \implies x = \dfrac{1}{m - p}$. Suy ra:
$$\left|z_n - \frac{1}{m - p}\right| = \left|\frac{m}{p}z_{n-1} - \frac{1}{p} - \frac{1}{m - p}\right| = \left|\frac{m}{p}\right|\left|z_{n-1} - \frac{1}{m - p}\right| = \dots = \left|\frac{m}{p}\right|^n\left|z_0 - \frac{1}{m - p}\right|.$$
  - Nếu $|m| < |p|$ thì $\left|\dfrac{m}{p}\right|^n \to 0$ khi $n \to \infty$ và $\lim_{n \to \infty} z_n = \dfrac{1}{m - p}$ hay $\lim_{n \to \infty} x_n = m$.
  - Nếu $|m| = |p|$ thì $b = 0$ và $\left|z_n - \dfrac{1}{m - p}\right| = \left|z_0 - \dfrac{1}{m - p}\right| \implies x_n = p + \dfrac{1}{\dfrac{1}{m - p} \pm \left|z_0 - \dfrac{1}{m - p}\right|}$. Trường hợp này không tồn tại $\lim_{n \to \infty} x_n$.

*Nhận xét:* Các bạn ở TP.HCM, Quảng Ngãi, Hà Nội, Hải Dương, Nghệ An, Nam Định, Vĩnh Phúc, Hải Phòng, Hòa Bình, Bắc Ninh có lời giải tốt. — **Nguyễn Văn Mậu**

## Bài T9/287

*Cho tam giác $ABC$ và $n$ là số nguyên dương. Chứng minh rằng:*

*a) $\cos A + \cos B + \cos C \le 1 + \dfrac{1}{6}\left(\cos^2\dfrac{A - B}{n} + \cos^2\dfrac{B - C}{n} + \cos^2\dfrac{C - A}{n}\right) \le \dfrac{3}{2}$ với $n \ge 2$. (1)*

*b) $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le 1 + \dfrac{1}{6}\left(\cos^2\dfrac{A - B}{n} + \cos^2\dfrac{B - C}{n} + \cos^2\dfrac{C - A}{n}\right) \le \dfrac{3}{2}$ với $n \ge 4$. (2)*

**Lời giải.**

a) Ta có:
$$1 + \frac{1}{6}\left(\cos^2\frac{A - B}{n} + \cos^2\frac{B - C}{n} + \cos^2\frac{C - A}{n}\right) \le 1 + \frac{1}{6}(1 + 1 + 1) = \frac{3}{2}.$$
Đẳng thức xảy ra $\iff \triangle ABC$ đều.

Lại có $0 \le \left|\dfrac{A - B}{n}\right| \le \left|\dfrac{A - B}{2}\right| < \dfrac{\pi}{2}\; (\forall n \ge 2) \implies \cos^2\dfrac{A - B}{n} \ge \cos^2\dfrac{A - B}{2}\; (\forall n \ge 2)$. Tương tự cho $B - C$ và $C - A$. Vì vậy ta chỉ cần chứng minh:
$$\cos A + \cos B + \cos C \le 1 + \frac{1}{6}\left(\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2}\right). \qquad (*)$$

*Cách 1 (của bạn Hoàng Ngọc Minh, 10A1, THPT chuyên Hùng Vương, Phú Thọ):*
Ta có $\left(\cos\dfrac{A - B}{2} - 2\sin\dfrac{C}{2}\right)^2 \ge 0 \implies \cos^2\dfrac{A - B}{2} + 4\sin^2\dfrac{C}{2} \ge 4\cos\dfrac{A - B}{2}\sin\dfrac{C}{2}$
$$\implies \cos^2\frac{A - B}{2} + 2(1 - \cos C) \ge 2(\cos A + \cos B) \implies \cos^2\frac{A - B}{2} + 2 \ge 2(\cos A + \cos B + \cos C).$$
Cộng ba bất đẳng thức tương tự:
$$\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2} + 6 \ge 6(\cos A + \cos B + \cos C).$$
Từ đó suy ra $(*)$. Đẳng thức xảy ra $\iff \triangle ABC$ đều.

*Cách 2 (của bạn Nguyễn Thị Thùy Dương, 11 Sinh, THPT NK Hàn Thuyên, Bắc Ninh):*
Theo bất đẳng thức Côsi ta có $\sin B + \sin C \ge 2\sqrt{\sin B \sin C}$, tương tự cho các cặp còn lại. Nhân vế theo vế rồi biến đổi tổng thành tích:
$$\cos\frac{B - C}{2}\cos\frac{C - A}{2}\cos\frac{A - B}{2} \ge 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \qquad (\alpha)$$
Vì $1 \ge \cos\dfrac{B - C}{2}, \cos\dfrac{C - A}{2}, \cos\dfrac{A - B}{2} > 0$ nên:
$$\cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2} + \cos^2\frac{A - B}{2} \ge \cos^3\frac{B - C}{2} + \cos^3\frac{C - A}{2} + \cos^3\frac{A - B}{2} \ge 3\cos\frac{B - C}{2}\cos\frac{C - A}{2}\cos\frac{A - B}{2}.$$
Kết hợp với $(\alpha)$ và $\cos A + \cos B + \cos C - 1 = 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$ ta được $(*)$.

b) Áp dụng $(1)$ cho tam giác với ba góc là $\dfrac{B + C}{2}, \dfrac{C + A}{2}, \dfrac{A + B}{2}$ ta có ngay $(2)$.

*Nhận xét:* Đây là bài toán dễ, nhiều bạn ở Quảng Bình, Đắc Lắc, Hà Tĩnh, Hòa Bình, Nghệ An, Vĩnh Phúc, Đồng Tháp có lời giải tốt. — **Nguyễn Minh Hà**

## Bài T10/287

*Giả sử $M$ là một điểm nằm trong tứ diện $ABCD$. Các đường thẳng $AM, BM, CM, DM$ theo thứ tự cắt các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ tại $A', B', C', D'$. Mặt phẳng $(\alpha)$ qua $M$, song song với mặt phẳng $(BCD)$ lần lượt cắt $A'B', A'C', A'D'$ tại $X, Y, Z$. Chứng minh rằng $M$ là trọng tâm của tam giác $XYZ$.*

**Lời giải 1** *(dựa theo Lê Phương, 10T1, THPT chuyên Lương Thế Vinh, Đồng Nai).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-09-t10-287-tu-dien.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/287">
  <figcaption>Hình vẽ Bài T10/287</figcaption>
</figure>

Vì trong không gian, bất kì $4$ véctơ nào cũng phụ thuộc tuyến tính nên tồn tại $4$ số thực $x, y, z, t$ không đồng thời bằng không sao cho:
$$x\overrightarrow{MA} + y\overrightarrow{MB} + z\overrightarrow{MC} + t\overrightarrow{MD} = \vec{0}. \qquad (1)$$
(Ngoài ra, cả $4$ số $x, y, z, t$ đều dương vì $M$ nằm trong tứ diện $ABCD$).

Vì $M \in \text{mp}(\alpha) \parallel \text{mp}(BCD)$ nên $MX \parallel BA'$, $X \in [A'B']$. Trong tam giác $B'BA'$, $MX \parallel BA'$, áp dụng định lí Talet ta có hệ thức véctơ:
$$\overrightarrow{MX} = \frac{\overline{MB'}}{\overline{BB'}}\overrightarrow{BA'}. \qquad (2)$$

Chiếu các véctơ xác định bởi $(1)$ lên đường thẳng $BB'$ theo phương mặt phẳng $(ACD)$, ta được:
$$y\overrightarrow{MB} + (z + t + x)\overrightarrow{MB'} = \vec{0} \iff (z + t + x)\overrightarrow{MB'} = y\overrightarrow{BM}. \qquad (1')$$
Từ đó suy ra:
$$\frac{\overline{MB'}}{y} = \frac{\overline{BM}}{z + t + x} = \frac{\overline{BB'}}{x + y + z + t} \implies \frac{\overline{MB'}}{\overline{BB'}} = \frac{y}{x + y + z + t}. \qquad (3)$$
Từ $(2)$ và $(3)$ ta được $\overrightarrow{MX} = ky\overrightarrow{A'B}$, trong đó $k = -\dfrac{1}{x + y + z + t}$ ($k \ne 0$) (4).

Chứng minh tương tự, ta được $\overrightarrow{MY} = kz\overrightarrow{A'C}$ (5) và $\overrightarrow{MZ} = kt\overrightarrow{A'D}$ (6).

Mặt khác, chiếu các véctơ xác định bởi $(1)$ lên mặt phẳng $(BCD)$ theo phương đường thẳng $AA'$, ta được:
$$y\overrightarrow{A'B} + z\overrightarrow{A'C} + t\overrightarrow{A'D} + t\vec{0} = \vec{0}. \qquad (7)$$
Cuối cùng, từ $(4), (5), (6), (7)$ ta được:
$$\overrightarrow{MX} + \overrightarrow{MY} + \overrightarrow{MZ} = k(y\overrightarrow{A'B} + z\overrightarrow{A'C} + t\overrightarrow{A'D}) = \vec{0}. \qquad (8)$$
Hệ thức $(8)$ chứng tỏ $M$ là trọng tâm tam giác $XYZ$.

**Lời giải 2** *(Nguyễn An Huy, 11D1, THPT Chu Văn An, Hà Nội).*

Kí hiệu $S, S_B, S_C$ và $S_D$ lần lượt là diện tích các tam giác $BCD, A'CD, A'DB$ và $A'BC$; thế thì $S = S_B + S_C + S_D$ và ta có hệ thức véctơ quen thuộc:
$$S_B\overrightarrow{A'B} + S_C\overrightarrow{A'C} + S_D\overrightarrow{A'D} = \vec{0}. \qquad (i)$$
Trong mặt phẳng $(MAB)$, các đường thẳng $AB'$ và $BA'$ cắt nhau ở $B_1 \in CD$. Gọi $X' = \text{mp}(\alpha) \cap AB_1$; vì $M \in \text{mp}(\alpha) \parallel \text{mp}(BCD)$ nên $(\alpha) \cap (MAB) = MX' \parallel BB_1$ và $(\alpha) \cap A'B' = X \in MX'$. Theo định lí Talet trong các tam giác $B'BB_1$ và $AA'B_1$ ta được:
$$\frac{\overline{MX}}{\overline{BA'}} = \frac{\overline{MX'}}{\overline{BB_1}} \left(= \frac{\overline{MB'}}{\overline{BB'}}\right), \quad \text{và} \quad \frac{\overline{MX'}}{\overline{A'B_1}} = \frac{\overline{AM}}{\overline{AA'}}.$$
Từ đó suy ra:
$$\overrightarrow{MX} = \frac{\overline{MX'}}{\overline{BB_1}}\overrightarrow{BA'} = \frac{\overline{AM}}{\overline{AA'}}\cdot\frac{\overline{A'B_1}}{\overline{BB_1}}\overrightarrow{BA'} = \frac{\overline{AM}}{\overline{AA'}}\cdot\frac{S_B}{S}\overrightarrow{BA'} = \lambda S_B\overrightarrow{A'B}, \quad \lambda = -\frac{\overline{AM}}{\overline{AA'}}\cdot\frac{1}{S}. \qquad (ii)$$
Tương tự $\overrightarrow{MY} = \lambda S_C\overrightarrow{A'C}$ (iii) và $\overrightarrow{MZ} = \lambda S_D\overrightarrow{A'D}$ (iv). Cộng $(ii), (iii), (iv)$ và dùng $(i)$ ta được $(8)$ (đpcm).

*Nhận xét:* Ngoài hai lời giải trên, nhiều bạn dùng tỉ số thể tích (như Phan Quốc Hưng, Quảng Trị). Hai bạn Bạch Ngọc Bảo Phước và Nguyễn Mạnh Long còn nhận xét bài toán là tương tự không gian của bài T4/222 cùng tác giả. Nhiều học sinh ở Hà Nội, Bắc Ninh, Hà Tây, Hải Dương, Vĩnh Phúc, Hòa Bình, Hà Nam, Thanh Hóa, Bình Định, Đắc Lắc, Đồng Nai, TP.HCM có lời giải tốt. — **Nguyễn Đăng Phất**

## Bài L1/287

*Một giọt mưa nhỏ rời khỏi đám mây trong thời tiết không có gió, ở độ cao lớn. Tại thời điểm gia tốc của giọt mưa bằng $7{,}5\,\text{m/s}^2$ thì vận tốc của nó bằng $20\,\text{m/s}$. Đến gần mặt đất nó rơi với vận tốc không đổi và rơi vào tấm kính bên của một ôtô tạo thành một vết nghiêng $30^\circ$ so với phương thẳng đứng. Hỏi người lái xe có bị phạt vì đã chạy quá nhanh hay không nếu tốc độ cho phép là $60\,\text{km/h}$, cho biết lực cản của không khí tỉ lệ với bình phương của vận tốc và lấy $g = 10\,\text{m/s}^2$.*

**Hướng dẫn giải.** Gia tốc của giọt mưa:
$$a = \frac{P - F_c}{m} = g - \frac{kv^2}{m}.$$
Xét tại thời điểm $t = t_1$, giọt mưa có $a = 7{,}5\,\text{m/s}^2$ và $v = 20\,\text{m/s}$, ta có:
$$7{,}5 = 10 - \frac{k \cdot 20^2}{m} \implies \frac{m}{k} = \frac{400}{2{,}5} = 160.$$
Xét tại thời điểm $t = t_2$, giọt mưa chuyển động thẳng đều: $a = 0 \implies v^2 = \dfrac{mg}{k} = 1600 \implies v = 40\,\text{m/s}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-10-l1-287-giot-mua.svg' | relative_url }}" alt="Tam giác vận tốc giọt mưa và ô tô trong Bài L1/287">
  <figcaption>Sơ đồ cộng vận tốc Bài L1/287</figcaption>
</figure>

Áp dụng công thức cộng vận tốc: $\vec{v}_{12} = \vec{v}_1 - \vec{v}_2$, với $\vec{v}_1, \vec{v}_2$ là vận tốc của giọt mưa và của ôtô đối với mặt đất; $\vec{v}_{12}$ là vận tốc của giọt mưa đối với ôtô. Về độ lớn ta tìm được:
$$v_2 = \frac{40}{\sqrt{3}}\,\text{m/s} > 82\,\text{km/h} > 60\,\text{km/h}.$$
Vậy người lái xe bị phạt.

*Nhận xét:* Nhiều bạn ở Thanh Hóa, Ninh Bình, Yên Bái, Quảng Nam, Đà Nẵng, Thừa Thiên – Huế, Đồng Nai, Quảng Bình, Hải Phòng, Cà Mau, Nam Định, Hưng Yên, Vĩnh Phúc, Hải Dương, Nghệ An, Phú Thọ, Bắc Ninh, Quảng Ngãi, Hà Tĩnh có lời giải đúng, gọn và đầy đủ. — **Mai Anh**

## Bài L2/287

*Tại trung điểm khoảng cách giữa $2$ bản của một tụ điện phẳng có một êlectron đang đứng yên. Tụ được nạp điện bởi một nguồn có hiệu điện thế $U = U_0\sin\omega t$. Trong thời gian bao lâu êlectron đến được một trong $2$ bản tụ. Cho biết giữa $2$ bản tụ là chân không, khoảng cách giữa $2$ bản tụ là $d$. Bỏ qua tác dụng của trọng lực. Cho rằng trong một chu kì biến đổi của hiệu điện thế, êlectron dịch chuyển được một đoạn rất nhỏ so với $d$.*

**Lời giải.** Gia tốc của êlectron:
$$a = \frac{F}{m} = \frac{eE}{m} = \frac{eU}{md} = \frac{eU_0}{md}\sin\omega t$$
($e$ là độ lớn điện tích êlectron). Vận tốc tức thời của êlectron (chú ý lúc $t = 0, v = 0$):
$$\int_0^v dv = \frac{eU_0}{md}\int_0^t \sin\omega t\,dt \implies v = v_0(1 - \cos\omega t), \quad \text{với } v_0 = \frac{eU_0}{md\omega}.$$
Kí hiệu $t_0$ là thời gian êlectron đến bản tụ, nghĩa là thời gian êlectron đi được quãng đường $s = \dfrac{d}{2}$, ta có:
$$s = \frac{d}{2} = \int_0^{t_0} v\,dt = \int_0^{t_0} v_0(1 - \cos\omega t)\,dt = v_0 t_0 - \frac{v_0}{\omega}\sin\omega t_0$$
$$\implies \frac{d}{2} = v_0 t_0 - \frac{v_0 T}{2\pi}\sin\omega t_0,$$
với $T$ là chu kì biến đổi của hiệu điện thế. Theo đề bài $\dfrac{v_0 T}{2} \ll \dfrac{d}{2}$, do đó ta có:
$$\frac{d}{2} \approx v_0 t_0 \implies t_0 = \frac{d}{2v_0} = \frac{md^2\omega}{2eU_0}.$$

*Nhận xét:* Các bạn ở Hải Dương, Hải Phòng, Đồng Nai, Hà Tây, Bắc Giang, Phú Thọ, Vĩnh Phúc có lời giải gọn và đúng. — **Mai Anh**
