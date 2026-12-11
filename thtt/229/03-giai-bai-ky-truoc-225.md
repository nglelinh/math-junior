---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/225 – Bài T10/225 và L1/225 – L2/225)"
slug: "03-giai-bai-ky-truoc-225"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 229
month: "07"
year: 1996
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/229/03-giai-bai-ky-truoc-225/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 229">
</figure>

## Bài T1/225

**Đề bài.** Giải phương trình:
$$x^4 + (8\sqrt{5} - 7)x^2 + 52 - 28\sqrt{5} = (34 - 12\sqrt{5} - 3x^2)\sqrt{x^2 + 4\sqrt{5}}.$$

**Lời giải.** Đặt $a = x^2 + 4\sqrt{5}$. Khi đó $a > 0$ và phương trình trở thành:
$$a^2 - 7a - 28 = (34 - 3a)\sqrt{a}.$$

Bình phương hai vế (và thử lại điều kiện):
$$\begin{aligned}
(a^2 - 7a - 28)^2 &= (34 - 3a)^2 a \\
\Leftrightarrow a^4 - 23a^3 + 197a^2 - 764a + 784 &= 0 \\
\Leftrightarrow (a^2 - 12a + 16)(a^2 - 11a + 49) &= 0 \\
\Leftrightarrow \left[\begin{array}{l} a^2 - 12a + 16 = 0 \quad (1) \\ a^2 - 11a + 49 = 0 \quad (2). \end{array}\right.
\end{aligned}$$

Do $a > 0$, phương trình $(2)$ vô nghiệm vì vế trái bằng $(a - 5{,}5)^2 + 18{,}75 > 0$. Phương trình $(1)$ cho nghiệm $a = 6 \pm 2\sqrt{5}$. Kết hợp $a = x^2 + 4\sqrt{5} \ge 4\sqrt{5}$ ta lấy $a = 6 + 2\sqrt{5}$, suy ra $x^2 = 6 - 2\sqrt{5} = (\sqrt{5} - 1)^2$.

Vậy phương trình đã cho có hai nghiệm:
$$x_1 = \sqrt{5} - 1; \qquad x_2 = 1 - \sqrt{5}.$$

*Nhận xét (Đặng Viễn):* Các bạn có lời giải tốt gồm Trần Tất Đạt (8A Chu Văn An, Hà Nội), Nguyễn Vĩnh Thuận (8T NK TX Hà Tĩnh), Trần Tuấn Anh (8T Lê Quí Đôn, Nha Trang), Chung Nhân Phú (TP Hồ Chí Minh), Nguyễn Anh Tuấn (Đăk Lăk), Hoàng Phương Đông (Lào Cai), Cao Xuân Sinh (Thanh Hóa).

## Bài T2/225

**Đề bài.** Giải phương trình nghiệm nguyên dương:
$$x^2 + y^2 = 2011^{1995^k + 1}(10 - z).$$

**Lời giải** *(theo bạn Lê Thị Tâm, 9A Vinh)*.

Trước hết ta chứng minh bổ đề: *Nếu $p$ là số nguyên tố dạng $4k + 3$ và $x^2 + y^2 \;\vdots\; p$ thì $x \;\vdots\; p$ và $y \;\vdots\; p$.*

Thật vậy, giả sử $x \not\vdots p$ thì $y \not\vdots p$. Theo định lí nhỏ Fermat:
$$x^{p - 1} = x^{4k + 2} \equiv 1 \pmod{p}, \qquad y^{4k + 2} \equiv 1 \pmod{p}.$$
Mặt khác từ $x^2 \equiv -y^2 \pmod{p}$ suy ra $x^{2(2k+1)} \equiv -y^{2(2k+1)} \pmod{p}$, dẫn tới $1 \equiv -1 \pmod{p}$, vô lí.

Trở lại bài toán: vì $2011$ là số nguyên tố dạng $4k + 3$, theo bổ đề trên ta có $x = 2011x_1$, $y = 2011y_1$. Đặt $2n = 1995^k + 1$ (chẵn với mọi $k \in \mathbb{N}^*$), suy ra:
$$x_1^2 + y_1^2 = 2011^{2n - 2}(10 - z).$$
Lặp lại quá trình này $n$ lần ta đi tới:
$$x_n^2 + y_n^2 = 10 - z, \tag{1}$$
với $x = 2011^n x_n$, $y = 2011^n y_n$.

Thử trực tiếp các bộ nguyên dương thỏa mãn $(1)$ được $(x_n, y_n, z) \in \{(1, 1, 8), (1, 2, 5), (2, 1, 5), (2, 2, 2)\}$.

Vậy nghiệm nguyên dương của phương trình là:
$$(2011^n,\; 2011^n,\; 8), \quad (2011^n,\; 2\cdot 2011^n,\; 5), \quad (2\cdot 2011^n,\; 2011^n,\; 5), \quad (2\cdot 2011^n,\; 2\cdot 2011^n,\; 2),$$
trong đó $n = \dfrac{1995^k + 1}{2}$.

*Nhận xét (Đặng Hùng Thắng):* Nhiều bạn giải tốt bài này (tiêu biểu: Trần Tuấn Anh, Bùi Mạnh Hùng, Phan Chi, Ngô Kiên Cường, Nguyễn Minh Nguyệt, Nguyễn Trung Kiên, Nguyễn Văn Quang). Một số bài thừa nhận bổ đề mà không chứng minh.

## Bài T3/225

**Đề bài.** Cho các số thực $a, b, x, y$ thỏa mãn:
$$\begin{cases} \dfrac{x^4}{a} + \dfrac{y^4}{b} = \dfrac{1}{a + b} & (1) \\ x^2 + y^2 = 1. & (2) \end{cases}$$
Chứng minh rằng:
$$\frac{x^{1994}}{a^{997}} + \frac{y^{1994}}{b^{997}} = \frac{2}{(a + b)^{997}}.$$

**Lời giải** *(theo Nguyễn Như Chuẩn, lớp 8, NK Thuận Thành, Hà Bắc)*.

Thay $1 = (x^2 + y^2)^2$ vào $(1)$ ta được:
$$\begin{aligned}
\frac{x^4}{a} + \frac{y^4}{b} &= \frac{(x^2 + y^2)^2}{a + b} \\
\Leftrightarrow (bx^4 + ay^4)(a + b) &= ab(x^4 + y^4 + 2x^2y^2) \\
\Leftrightarrow a^2y^4 + b^2x^4 - 2abx^2y^2 &= 0 \\
\Leftrightarrow (ay^2 - bx^2)^2 &= 0 \Leftrightarrow bx^2 = ay^2.
\end{aligned}$$

Từ đó suy ra:
$$\frac{x^2}{a} = \frac{y^2}{b} = \frac{x^2 + y^2}{a + b} = \frac{1}{a + b}. \tag{3}$$

Lũy thừa bậc $997$ các tỉ số ở $(3)$:
$$\frac{x^{1994}}{a^{997}} = \frac{y^{1994}}{b^{997}} = \frac{1}{(a + b)^{997}}.$$
Cộng lại ta được $\dfrac{x^{1994}}{a^{997}} + \dfrac{y^{1994}}{b^{997}} = \dfrac{2}{(a + b)^{997}}$ (đpcm).

*Nhận xét (Tố Nguyên):* Rất nhiều bạn gửi lời giải đúng và gọn (tiêu biểu từ Hà Bắc, Hà Tây, Hà Nội, Hải Phòng, Hải Hưng, Thái Bình, Nam Hà, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Đồng Nai, TP Hồ Chí Minh, Khánh Hòa, Bạc Liêu...). Một số bạn còn khái quát thành đẳng thức:
$$\frac{x^{2n}}{a^n} + \frac{y^{2n}}{b^n} = \frac{2}{(a + b)^n} \quad (n \in \mathbb{N}^*),$$
ứng với $n = 997$ cho đẳng thức cần chứng minh.

## Bài T4/225

**Đề bài.** Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:
$$p^2 \ge h_a^2 + h_b^2 + h_c^2.$$

**Lời giải.** Qua $A$ kẻ đường thẳng $Ax \parallel BC$, gọi $D$ là điểm đối xứng với $B$ qua $Ax$. Khi đó $BD = 2h_a$, $AD = AB = c$ và tam giác $BCD$ vuông tại $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-03-t4-225.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/225 — Tam giác ABC và điểm D đối xứng với B qua Ax">
  <figcaption>Hình vẽ lời giải Bài T4/225</figcaption>
</figure>

Do đó:
$$BD^2 + BC^2 = DC^2 \le (AD + AC)^2 \iff 4h_a^2 + a^2 \le (b + c)^2,$$
suy ra:
$$h_a^2 \le \frac{1}{4}(b + c + a)(b + c - a) = p(p - a). \tag{1}$$
Dấu đẳng thức ở $(1)$ xảy ra khi và chỉ khi $A$ nằm giữa $C$ và $D$, tức là $b = c$.

Hoàn toàn tương tự ta có:
$$h_b^2 \le p(p - b) \quad (\text{dấu } = \text{ khi } c = a), \tag{2}$$
$$h_c^2 \le p(p - c) \quad (\text{dấu } = \text{ khi } a = b). \tag{3}$$

Cộng $(1)$, $(2)$, $(3)$ theo vế:
$$h_a^2 + h_b^2 + h_c^2 \le p(3p - a - b - c) = p^2.$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$, tức tam giác $ABC$ đều.

*Nhận xét (Đặng Viễn):* Có 152 lời giải gửi về và tất cả đều đúng (một số bài dùng công thức Hê-rông hoặc độ dài phân giác ngoài chương trình THCS). Các bạn tiêu biểu có lời giải đẹp: Hoàng Minh Hoàng (Hà Tây), Nguyễn Lan Anh, Đinh Quốc Vĩnh, Phan Chi (Hà Nội), Đoàn Tịnh Nghiêm (Đồng Nai), Nguyễn Ngọc Điệp (Nam Hà), Đặng Thu Hương (Vĩnh Phú), Huỳnh Nguyên Khải (Bình Định), Nguyễn Tuấn Anh (Đăk Lăk), Bùi Hoàng Phương, Nguyễn Văn Quang (Thanh Hóa), Phạm Thu Hương (Hải Phòng), Nguyễn Thị Ngọc Anh (Yên Bái), Trần Tuấn Anh (Khánh Hòa), Ngô Thanh Hải (Phú Yên), Lê Quang Lợi (Quảng Ngãi).

## Bài T5/225

**Đề bài.** Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Gọi $M, N, P, Q$ lần lượt là điểm chính giữa các cung $\widehat{BA}, \widehat{BC}, \widehat{CD}, \widehat{DA}$. Kí hiệu:
$$\{O_1\} = MC \cap AN, \quad \{O_2\} = BP \cap DN, \quad \{O_3\} = QC \cap AP, \quad \{O_4\} = BQ \cap DM.$$
Chứng minh rằng $O_1O_2O_3O_4$ là hình chữ nhật.

**Lời giải.** Do $\widehat{NMP} + \widehat{MNQ} = 90^\circ$ nên $MP \perp NQ$ $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-03-t5-225.svg' | relative_url }}" alt="Hình vẽ Bài T5/225 — Tứ giác nội tiếp ABCD và hình chữ nhật O1O2O3O4">
  <figcaption>Hình vẽ lời giải Bài T5/225</figcaption>
</figure>

Ta có $\triangle MBN = \triangle MO_1N$ (g.c.g) nên $NB = NO_1$. Mặt khác $\triangle NBO_2$ cân tại $N$ nên $NB = NO_2$. Suy ra $NO_1 = NO_2$, tức là $\triangle NO_1O_2$ cân tại $N$ $(2)$.

Lại có $\widehat{AQ} = \widehat{QD}$ nên $\widehat{O_1NQ} = \widehat{O_2NQ}$ $(3)$. Từ $(2)$ và $(3)$ suy ra $O_1O_2 \perp NQ$. Kết hợp với $(1)$ được $O_1O_2 \parallel MP$.

Tương tự ta có $O_1O_4 \parallel NQ$, $O_4O_3 \parallel MP$, $O_2O_3 \parallel NQ$. Vậy $O_1O_2O_3O_4$ là hình bình hành; thêm $MP \perp NQ$ suy ra $O_1O_2 \perp O_1O_4$, nên $O_1O_2O_3O_4$ là hình chữ nhật.

*Nhận xét (Vũ Kim Thủy):* Rất đông bạn ở các địa phương giải tốt bài này, trong đó có Phạm Minh Hùng, Chung Nhân Phú (TP Hồ Chí Minh), Hồ Từ Vũ, Ngô Kiên Cường (Quảng Ngãi), Lê Chí Thành (Huế), Phan Thanh Dũng (Quảng Bình), Nguyễn Bằng (Nghệ An), Hoàng Minh Dũng, Cao Xuân Sinh, Hồng Phương Đông (Thanh Hóa), Hoàng Anh, Trần Minh Toàn (Nam Hà), Nguyễn Hà Duy (Hà Tây), Nguyễn Quỳnh Điệp (Hải Hưng), Lê Phương Thảo, Phạm Thu Hương (Hải Phòng), Nguyễn Lan Anh, Bùi Mạnh Hùng, Phan Chi, Bùi Viết Lộc (Hà Nội), Lê Xuân Hoàng (Hà Bắc), Đặng Thu Hương (Vĩnh Phú)...

## Bài T6/225

**Đề bài.** Chứng minh rằng với mỗi số nguyên dương $n$, phương trình:
$$x^{2n+1} = x + 1$$
có đúng một nghiệm thực. Gọi nghiệm đó là $x_n$. Hãy tìm $\lim x_n$.

**Lời giải.** Trước hết, mọi $x \le 1$ không phải là nghiệm vì:
- Nếu $x \le -1$ thì $x^{2n} \ge 1$, nên $x^{2n+1} - x = x(x^{2n} - 1) \le 0 < 1$.
- Nếu $-1 \le x \le 0$ thì $x^{2n+1} \le 0 < x + 1$.
- Nếu $0 < x < 1$ thì $x^{2n+1} - x = x(x^{2n} - 1) < 0 < 1$.

Xét $f(x) = x^{2n+1} - x - 1$ trên $(1, +\infty)$. Ta có $f'(x) = (2n + 1)x^{2n} - 1 > 0$ với mọi $x > 1$, trong khi $f(1) = -1 < 0$ và $\lim_{x \to +\infty} f(x) = +\infty$. Do đó tồn tại duy nhất $x_n > 1$ sao cho $f(x_n) = 0$.

Áp dụng bất đẳng thức Cô-si cho $2n + 1$ số (gồm $2n$ số $1$ và $1$ số $x_n + 1$):
$$x_n = \sqrt[2n+1]{x_n + 1} \le \frac{2n + x_n + 1}{2n + 1} \iff x_n \le \frac{2n + 1}{2n}.$$

Vậy $1 < x_n \le \dfrac{2n + 1}{2n}$. Vì $\lim \dfrac{2n + 1}{2n} = 1$, theo nguyên lí kẹp ta có $\lim x_n = 1$.

*Nhận xét (Đặng Hùng Thắng):* Các bạn có lời giải tốt gồm Phạm Hồng Thái, Phan Duy Hùng (Quảng Bình), Phạm Linh, Đinh Trung Hằng (Hà Nội), Huỳnh Kì Anh (QNĐN), Nguyễn Quang Nguyên (Hà Tây), Đinh Trung Hoàng (Huế), Nguyễn Ngọc Hưng (Thanh Hóa), Nguyễn Quang Hải (Vĩnh Phú), Lê Duy Liêm (Thái Bình), Hồ Hữu Thọ (Nghệ An), Lương Xuân Thủy (Bến Tre), Đặng Hoàng Việt Hà (Hà Bắc). Một số bạn mắc lỗi khi cho rằng dãy $(x_n)$ giảm và bị chặn dưới bởi $1$ thì suy ra ngay giới hạn bằng $1$.

## Bài T7/225

**Đề bài.** Cho hàm số $\varphi : \mathbb{R} \to \mathbb{R}$. Đặt $A_1 = \{x \in \mathbb{R} : \varphi(x) = x\}$ và $A_2 = \{x \in \mathbb{R} : \varphi(\varphi(x)) = x\}$. Giả sử $A_2 \setminus A_1$ là tập hợp hữu hạn và tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x)) = \varphi(x)$ với mọi $x \in \mathbb{R}$. Chứng minh rằng số phần tử của $A_2 \setminus A_1$ chia hết cho $4$.

**Lời giải** *(theo đa số bạn đọc)*.

Kí hiệu $f_0(x) = x$, $f_1(x) = f(x)$, $f_{n+1}(x) = f(f_n(x))$. Rõ ràng $x \in A_1 \Rightarrow \varphi(x) = x \Rightarrow \varphi(\varphi(x)) = x \Rightarrow x \in A_2$, nên $A_1 \subset A_2$.

Nếu $x, y \in A_1$ với $x \ne y$ thì $f(f(x)) = x \ne y = f(f(y))$, kéo theo $f(x) \ne f(y)$. Mặt khác, với $x \in A_1$ ta có $z = f(x) \in A_1$ (vì $\varphi(f(x)) = f(f(f(x))) = f(\varphi(x)) = f(x)$) và $f(f(x)) = x$. Do đó $f$ là song ánh trên $A_1$. Tương tự, $f$ cũng là song ánh trên $A_2$, suy ra $f$ là song ánh trên $A = A_2 \setminus A_1$.

Với mọi $x \in A$, ta có $f_4(x) = \varphi(\varphi(x)) = x$. Bốn phần tử $x, f(x), f_2(x), f_3(x)$ đều thuộc $A$ và đôi một phân biệt: thật vậy, nếu tồn tại $0 \le i < j \le 3$ sao cho $f_i(x) = f_j(x)$ thì do $f$ là song ánh trên $A$, ta rút ra $f_{j-i}(x) = x$.
- Nếu $j - i = 1$ hoặc $2$ thì $f_2(x) = x \Rightarrow x \in A_1$ (mâu thuẫn).
- Nếu $j - i = 3$ thì kết hợp $f_4(x) = x$ suy ra $f(x) = x \Rightarrow x \in A_1$ (mâu thuẫn).

Đặt quỹ đạo $M(x) = \{x, f(x), f_2(x), f_3(x)\}$ với $x \in A$. Nếu $M(x)$ và $M(y)$ có phần tử chung, chẳng hạn $f_i(y) \in M(x)$, thì $M(y) = \{f_i(y), f_{i+1}(y), f_{i+2}(y), f_{i+3}(y)\} = M(x)$. Do đó $A$ là hợp của các tập $4$ phần tử $M(x)$ đôi một rời nhau, suy ra $|A| \;\vdots\; 4$.

*Nhận xét (Nguyễn Văn Mậu):* Các bạn có lời giải tốt gồm Nguyễn Tiến Dũng, Huỳnh Kì Anh (QNĐN), Nguyễn Anh Hoa (Nam Hà), Nguyễn Lê Lực (TP Hồ Chí Minh), Phan Duy Hùng (Quảng Bình), Nguyễn Việt Dũng, Đặng Đức Hạnh, Lê Văn An, Trần Nam Dũng, Nguyễn Trí Dũng (Nghệ An), Đinh Trung Hằng, Trần Nguyên Ngọc, Vũ Tất Thắng, Nguyễn Sĩ Phong (Hà Nội), Lương Xuân Thủy (Bến Tre), Nguyễn Ngọc Hưng (Thanh Hóa).

## Bài T8/225

**Đề bài.** Cho dãy số $\{b_n\}_{n=1}^{\infty}$ xác định bởi $b_1 = 0$, $b_2 = 14$, $b_3 = -18$ và:
$$b_{n+1} = 7b_{n-1} - 6b_{n-2} \quad \forall n \ge 3.$$
Chứng minh rằng với mọi số nguyên tố $p$ ta luôn có $b_p$ chia hết cho $p$.

**Lời giải.** Phương trình đặc trưng của dãy $\{b_n\}$ là:
$$x^3 - 7x + 6 = 0. \tag{1}$$
Phương trình $(1)$ có ba nghiệm $x = 1$, $x = 2$, $x = -3$, nên số hạng tổng quát có dạng:
$$b_n = a\cdot 1^n + b\cdot 2^n + c\cdot (-3)^n \quad \forall n \ge 1. \tag{2}$$

Thay $n = 1, 2, 3$ vào $(2)$ ta thu được hệ:
$$\begin{cases} a + 2b - 3c = 0 \\ a + 4b + 9c = 14 \\ a + 8b - 27c = -18 \end{cases} \iff a = b = c = 1.$$
Vậy:
$$b_n = 1 + 2^n + (-3)^n \quad \forall n \ge 1. \tag{3}$$

Với mọi số nguyên tố $p$, theo định lí nhỏ Fermat ta có $2^p \equiv 2 \pmod{p}$ và $(-3)^p \equiv -3 \pmod{p}$. Thay vào $(3)$ được:
$$b_p \equiv 1 + 2 - 3 = 0 \pmod{p},$$
tức là $b_p \;\vdots\; p$ với mọi số nguyên tố $p$.

*Nhận xét (Nguyễn Khắc Minh):* Tòa soạn nhận được 59 lời giải (57 bài đúng). Từ $(3)$, bạn Nguyễn Phước Khoa (Quảng Bình) còn chứng minh được $b_n \;\vdots\; n$ với mọi $n$ thỏa $(n, 6) = 1$; các bạn Lê Văn An, Trần Nam Dũng (Nghệ An) và Lưu Trường Huy (Thanh Hóa) đề xuất thêm các hướng tổng quát hóa.

## Bài T9/225

**Đề bài.** Cho hai đường thẳng $x, y$ chéo nhau cố định. Hai điểm $M, N$ thay đổi trên $x$ và hai điểm $P, Q$ thay đổi trên $y$ sao cho $MN = a$ và $PQ = b$ ($a, b$ cho trước). Xác định vị trí của $M, N, P, Q$ sao cho bán kính hình cầu nội tiếp tứ diện $MNPQ$ là lớn nhất.

**Lời giải.** Gọi $V, S, r$ lần lượt là thể tích, diện tích toàn phần và bán kính mặt cầu nội tiếp tứ diện $MNPQ$; $XY$ là đoạn vuông góc chung của $x, y$ ($X \in x$, $Y \in y$, $XY = d$), và $(x, y) = \varphi$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-03-t9-225.svg' | relative_url }}" alt="Hình vẽ Bài T9/225 — Phép chiếu vuông góc tứ diện MNPQ lên mặt phẳng (sigma)">
  <figcaption>Hình vẽ lời giải Bài T9/225</figcaption>
</figure>

Ta có $r = \dfrac{3V}{S}$ và:
$$V = \frac{1}{6} MN \cdot PQ \cdot XY \sin(x, y) = \frac{1}{6}abd\sin\varphi = \text{const}.$$
Do đó $r$ lớn nhất khi và chỉ khi $S$ nhỏ nhất.

Hạ $MM_1 \perp y$, $NN_1 \perp y$, $PP_1 \perp x$, $QQ_1 \perp x$. Khi đó:
$$2S = MN(PP_1 + QQ_1) + PQ(MM_1 + NN_1) = 2S_1 + 2S_2,$$
với $2S_1 = a(PP_1 + QQ_1)$ và $2S_2 = b(MM_1 + NN_1)$.

Chiếu vuông góc toàn bộ hình lên mặt phẳng $(\sigma)$ vuông góc với $x$ tại $O$. Gọi $y'$ là hình chiếu của $y$ lên $(\sigma)$ và $O, H, P', Q'$ lần lượt là hình chiếu của $X, Y, P, Q$ lên $(\sigma)$. Dễ thấy $OH \perp y'$, $OH = XY = d$, $P'Q' = PQ\sin\varphi = b'$ (không đổi), $PP_1 = OP'$ và $QQ_1 = OQ'$.

Suy ra $2S_1 = a(OP' + OQ')$, nên $S_1$ nhỏ nhất khi và chỉ khi $OP' + OQ'$ nhỏ nhất. Vì tam giác $OP'Q'$ có đáy $P'Q' = b'$ và chiều cao $OH = d$ không đổi, chu vi của nó nhỏ nhất khi và chỉ khi $\triangle OP'Q'$ cân tại $O$, tức là $P'$ và $Q'$ đối xứng nhau qua $H$, hay $P$ và $Q$ đối xứng nhau qua $Y$.

Tương tự, $S_2$ nhỏ nhất khi và chỉ khi $M$ và $N$ đối xứng nhau qua $X$. Vì hai điều kiện này độc lập và có thể đồng thời xảy ra, bán kính hình cầu nội tiếp lớn nhất khi và chỉ khi đường vuông góc chung $XY$ là trục đối xứng của tứ diện $MNPQ$, nghĩa là:
$$XM = XN = \frac{a}{2} \quad \text{và} \quad YP = YQ = \frac{b}{2}.$$

*Nhận xét (Nguyễn Đăng Phát):* Các bạn giải tốt gồm Nguyễn Sỹ Phong (ĐHSP Hà Nội), Nguyễn Thị Minh Hường (ĐHSP Vinh), Nguyễn Quang Nguyên (Hà Tây), Nguyễn Khánh Quỳnh, Trần Nam Dũng (Nghệ An), Phạm Hoài Lăng (Đồng Nai), Nguyễn Hữu Chữ (Thanh Hóa). Một số bài ngộ nhận $S(MPQ) + S(NPQ) = 2S(RPQ)$ với $R$ là trung điểm $MN$.

## Bài T10/225

**Đề bài.** Trong mặt phẳng cho ngũ giác đều $A_1A_2A_3A_4A_5$ cạnh $a$ và một đường thẳng $\Delta$. Gọi $M_1, M_2, M_3, M_4, M_5$ là hình chiếu vuông góc của các đỉnh $A_1, A_2, A_3, A_4, A_5$ trên $\Delta$. Chứng minh rằng:
$$M_1M_2^2 + M_2M_3^2 + M_3M_4^2 + M_4M_5^2 + M_5M_1^2 = \frac{5a^2}{2}.$$

**Lời giải** *(dựa theo Nguyễn Sỹ Phong, Trần Nguyên Ngọc, Phan Huy Hùng, Trần Nam Dũng)*.

Xét bài toán tổng quát với $n$-giác đều $A_1A_2\dots A_n$ ($n \ge 5$). Chọn điểm $O \in \Delta$ (đã định hướng) và dựng các véctơ $\overrightarrow{OB_i} = \overrightarrow{A_iA_{i+1}}$ ($i = 1, 2, \dots, n$, quy ước $A_{n+1} \equiv A_1$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-03-t10-225.svg' | relative_url }}" alt="Hình vẽ Bài T10/225 — Ngũ giác đều A1..A5 chiếu lên đường thẳng Delta">
  <figcaption>Hình vẽ lời giải Bài T10/225</figcaption>
</figure>

Gọi $B'_i$ là hình chiếu của $B_i$ trên $\Delta$. Các điểm $B_1, B_2, \dots, B_n$ là đỉnh của một $n$-giác đều nội tiếp đường tròn tâm $O$ bán kính $R = a$, với $(\overrightarrow{OB_i}, \overrightarrow{OB_{i+1}}) = \beta = \dfrac{2\pi}{n}$.

Đặt $x = (\Delta, \overrightarrow{OB_1})$, ta có $(\Delta, \overrightarrow{OB_i}) = x + (i - 1)\beta$ và $\overline{M_iM_{i+1}} = \overline{OB'_i} = a\cos[x + (i - 1)\beta]$. Do đó:
$$\sum_{i=1}^{n} M_iM_{i+1}^2 = \sum_{i=1}^{n} OB_i'^2 = a^2 \sum_{k=0}^{n-1} \cos^2(x + k\beta) = a^2 s,$$
với:
$$s = \sum_{k=0}^{n-1} \cos^2(x + k\beta) = \frac{n}{2} + \frac{1}{2}\sum_{k=0}^{n-1} \cos(2x + 2k\beta).$$

Ta chứng minh $\sum_{k=0}^{n-1} \cos(2x + 2k\beta) = 0$. Trên đường tròn đơn vị tâm $\omega$, các góc $2x + k\dfrac{4\pi}{n}$ ($k = 0, 1, \dots, n - 1$) xác định các đỉnh $P_{k+1}$ của một $n$-giác đều (hoặc $n$-giác đều sao), nên $\sum_{k=1}^{n} \overrightarrow{\omega P_k} = \overrightarrow{0}$. Chiếu lên trục côsin thu được $\sum_{k=0}^{n-1} \cos(2x + 2k\beta) = 0$.

Suy ra $s = \dfrac{n}{2}$, do đó:
$$\sum_{i=1}^{n} M_iM_{i+1}^2 = \frac{na^2}{2}.$$
Với $n = 5$ ta nhận được hệ thức cần chứng minh.

*Nhận xét (Nguyễn Đăng Phát):* Nhiều bạn trên toàn quốc (Hà Nội, Hà Bắc, Vĩnh Phú, Hà Tây, Hải Hưng, Hòa Bình, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, QNĐN, Khánh Hòa, Buôn Ma Thuột, Đồng Nai, Lâm Đồng, TP Hồ Chí Minh, Bến Tre) có lời giải đúng.

## Bài L1/225

**Đề bài.** Cho mạch điện như hình vẽ với $R = 3\,\Omega$, $C = 3000\,\mu\text{F}$. Đặt vào hai đầu $M, N$ một hiệu điện thế xoay chiều. Bỏ qua điện trở thuần của cuộn cảm và dây nối. Xác định hệ số tự cảm $L$ biết hiệu điện thế $u_{MB}$ và $u_{BN}$ lệch pha nhau một góc $\varphi = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-03-l1-225.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/225">
  <figcaption>Sơ đồ mạch điện Bài L1/225</figcaption>
</figure>

**Hướng dẫn giải.** Vẽ giản đồ véctơ (hoặc dùng công thức độ lệch pha), ta thấy $u_{MB}$ sớm pha hơn dòng điện $i$ một góc $\varphi_1$, còn $u_{BN}$ trễ pha hơn $i$ một góc $\varphi_2$, với:
$$\tan\varphi_1 = \frac{L\omega}{R}, \qquad \tan\varphi_2 = \frac{1}{RC\omega}.$$

Theo giả thiết $\varphi_1 + \varphi_2 = 90^\circ$, suy ra $\tan\varphi_1 = \cot\varphi_2 = \dfrac{1}{\tan\varphi_2}$, tức là:
$$\frac{L\omega}{R} = RC\omega \implies L = CR^2 = 3000 \cdot 10^{-6} \cdot 3^2 = 27\,\text{mH}.$$

*Nhận xét (MA):* Các bạn có lời giải đúng và gọn: Đoàn Định Trung (Hà Nội), Phạm Anh Dũng (Hải Hưng), Tô Quang Chính (Thái Bình), Nguyễn Quốc Nguyên (Nghệ An), Nguyễn Trọng Nguyên (QNĐN), Trần Quang Vinh (Quảng Ngãi), Vũ Quốc Khải (Thanh Hóa), Nguyễn Ngọc Tùng (Quảng Bình), Lê Quang Thành (Quảng Trị), Đào Mạnh Thắng (Vĩnh Phú), Nguyễn Văn Phương (Nam Hà).

## Bài L2/225

**Đề bài.** Một quả cầu nhỏ trượt không ma sát trên một máng hình trụ bán kính $R$, trục máng nghiêng góc $\alpha$ so với phương ngang, chiều dài máng là $l$. Quỹ đạo quả cầu cắt đường sinh $AB$ của máng bao nhiêu lần nếu ban đầu từ $A$ quả cầu có vận tốc bé theo phương vuông góc với $AB$?

**Hướng dẫn giải.** Phân tích trọng lực $\vec{P} = m\vec{g}$ thành hai thành phần:
- Thành phần dọc theo trục máng $mg\sin\alpha$ làm quả cầu chuyển động nhanh dần đều dọc theo máng với gia tốc $a = g\sin\alpha$.
- Thành phần vuông góc với máng $mg\cos\alpha$ tạo ra dao động điều hòa quanh đường sinh thấp nhất $AB$ với chu kì:
$$T = 2\pi\sqrt{\frac{R}{g'}}, \qquad g' = g\cos\alpha.$$

Thời gian quả cầu đi hết chiều dài $l$ của máng là:
$$t = \sqrt{\frac{2l}{a}} = \sqrt{\frac{2l}{g\sin\alpha}}.$$

Vì mỗi chu kì $T$ quả cầu cắt đường sinh $AB$ hai lần, số lần quỹ đạo cắt đường sinh $AB$ là:
$$N = 2\cdot \frac{t}{T} = \frac{1}{\pi}\sqrt{\frac{2l}{R}\cot\alpha}.$$

*Nhận xét (Mai Anh):* Các bạn có lời giải tốt gồm Nguyễn Thanh Chinh, Phan Anh Dũng (Hải Hưng) và Nguyễn Quang Tường (Nghệ An).
