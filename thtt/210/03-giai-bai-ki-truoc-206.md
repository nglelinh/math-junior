---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/206 – T10/206 & L1/206 – L2/206)"
slug: "03-giai-bai-ki-truoc-206"
section: "Giải bài kì trước"
author: "Tòa soạn & Bạn đọc"
issue: 210
month: 12
year: 1994
magazine_pages: "3–8"
lang: vi
permalink: /thtt/210/03-giai-bai-ki-truoc-206/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/photos/header-giai-bai-ki-truoc.webp' | relative_url }}" alt="Tiêu đề mục Giải bài kì trước">
</figure>

## Bài T1/206

*Chứng minh rằng có vô số số chính phương viết ở dạng $2n^2 + 2$ và $2n^2 - 1$.*

**Lời giải** *(của bạn Bùi Quang Minh, 9A₁, PTCS Giảng Võ, HN)*:

Xét phương trình nghiệm nguyên
$$2x^2 - 1 = y^2 \tag{1}$$
Ta thấy $(1) \iff (2x)^2 = 2y^2 + 2$. Vậy bài toán đưa về việc chứng minh $(1)$ có vô số nghiệm.

Từ $(1)$ ta thấy $y$ là một số lẻ: $y = 2m + 1$, $m \in \mathbb{Z}^+$.
$$(1) \iff 2x^2 - 1 = (2m + 1)^2 \iff 2m^2 + 2m + 1 = x^2. \tag{2}$$

Xét dãy các cặp số nguyên $(m_k, x_k)$ xác định như sau:
$$\begin{cases} m_1 = 3;\; x_1 = 5 \\ m_{k+1} = 3m_k + 2x_k + 1 \\ x_{k+1} = 4m_k + 3x_k + 2 \end{cases} \quad \forall k = 1, 2, \dots$$

Dễ thấy $(m_1, x_1)$ là một nghiệm của $(2)$. Giả sử $(m_k, x_k)$ là một nghiệm của $(2)$. Khi đó:
$$\begin{aligned}
2m_{k+1}^2 + 2m_{k+1} + 1 &= 2(3m_k + 2x_k + 1)^2 + 2(3m_k + 2x_k + 1) + 1 \\
&= 18m_k^2 + 8x_k^2 + 24m_k x_k + 18m_k + 12x_k + 5 \\
&= (4m_k + 3x_k + 2)^2 + 2m_k^2 + 2m_k + 1 - x_k^2 \\
&= x_{k+1}^2 \quad (\text{vì } 2m_k^2 + 2m_k + 1 - x_k^2 = 0).
\end{aligned}$$

Chứng tỏ $(m_{k+1}, x_{k+1})$ là một nghiệm của $(2)$. Mặt khác ta có $m_{k+1} > m_k$, $x_{k+1} > x_k$ với mọi $k = 1, 2, \dots$ Vậy $(2)$ có vô số nghiệm tức $(1)$ có vô số nghiệm. (Đpcm).

**Nhận xét:** Các bạn sau đây cũng có lời giải tốt: *Nguyễn Long* (9H, PTCS Trưng Vương, Hà Nội); *Lê Tiến Đạt* (9, Chuyên Văn Toán, Thường Tín, Hà Tây); *Trần Lê Nam*, *Nguyễn Hữu Hội* (9T, Chuyên Lê Khiết, Quảng Ngãi); *Nguyễn Lê Lực* (9A, PTCS Đầm Dơi, Minh Hải).

*TỐ NGUYÊN*

## Bài T2/206

*Cho $a, b, c$ là ba số thực sao cho biểu thức ở vế trái của $(1)$ luôn luôn có nghĩa. Chứng minh rằng:*
$$\frac{a^2(b - c)}{b + c - a} + \frac{b^2(c - a)}{c + a - b} + \frac{c^2(a - b)}{a + b - c} + \frac{(a + b + c)^2(a - b)(b - c)(c - a)}{(b + c - a)(c + a - b)(a + b - c)} = 0. \tag{1}$$

**Lời giải:** Nếu $a = b$ hay $b = c$ hay $c = a$ thì dễ dàng kiểm tra $(1)$ đúng. Với $a, b, c$ đôi một khác nhau, ta có hằng đẳng thức:
$$\frac{x^2}{(x - a)(x - b)(x - c)} = \frac{a^2}{(a - b)(a - c)(x - a)} + \frac{b^2}{(b - c)(b - a)(x - b)} + \frac{c^2}{(c - b)(c - a)(x - c)}.$$

Thay $x = \dfrac{a + b + c}{2}$, ta có:
$$\frac{(a + b + c)^2}{(b + c - a)(c + a - b)(a + b - c)} = \frac{a^2}{(a - b)(a - c)(b + c - a)} + \frac{b^2}{(b - c)(b - a)(c + a - b)} + \frac{c^2}{(c - a)(c - b)(a + b - c)}.$$

Nhân hai vế với biểu thức khác không $(a - b)(b - c)(c - a)$, ta có đpcm.

**Nhận xét:** Có 27 bạn gửi lời giải về tòa soạn. Phần lớn các bạn đều giải đúng nhưng diễn đạt còn dài dòng. Có bạn mắc sai lầm do áp dụng điều khẳng định đối với biểu thức nguyên vào phân thức. Các bạn sau đây có lời giải tốt: *Trần Anh Sơn* (8M Marie Curie – Hà Nội), *Phạm Huy Tùng* (Bế Văn Đàn – Đống Đa – Hà Nội), *Lưu Văn Thịnh* (9CT Năng khiếu Thiệu Yên – Thanh Hóa), *Bùi Nam Phương* (9A Chuyên Phong Châu Vĩnh Phú).

*ĐẶNG VIỄN*

## Bài T3/206

*Cho tam thức bậc hai $f(x) = x^2 + px + q$ ở đó $p, q$ là các số nguyên. Chứng minh rằng tồn tại số nguyên $k$ để $f(k) = f(1994)f(1995)$.*

**Lời giải** *(của bạn Phạm Anh Tuấn, 9T Lam Sơn, Thanh Hóa)*:

Ta chứng minh rằng với mọi $x$ ta có $f(f(x) + x) = f(x)f(x + 1)$. Thật vậy:
$$\begin{aligned}
f(f(x) + x) &= (f(x) + x)^2 + p(f(x) + x) + q \\
&= f^2(x) + 2f(x)x + x^2 + pf(x) + px + q \\
&= f(x)\bigl[f(x) + 2x + p\bigr] + (x^2 + px + q) \\
&= f(x)\bigl[q + p(x + 1) + x^2 + 2x + 1\bigr] \\
&= f(x)\bigl[(x + 1)^2 + p(x + 1) + q\bigr] = f(x)f(x + 1).
\end{aligned}$$

Với $x = 1994$ đặt $k = f(1994) + 1994$, $k$ là số nguyên và $f(k) = f(1994)f(1995)$.

**Nhận xét:** Nhiều bạn có lời giải tốt như: *Nguyễn Văn Cường* (7M Mari Quyri), *Trần Trung Nghĩa* (9, Trần Đăng Ninh), *Trịnh Kim Chi* (9 NK Hà Tĩnh), *Trần Phương* (9 Giảng Võ, Hà Nội), *Phạm Thái Hà* (9 Toán, Đông Hưng, Thái Bình), *Trần Anh Sơn* (8, Mari Quyri), *Vũ Thành Nam* (8H, Trưng Vương Hà Nội), *Tạ Quang Vương* (9 Quảng Ngãi), *Nguyễn Thu Thủy* (9 Hải Hưng). Tuy vậy đáng tiếc cũng có hai bài giải sai.

*ĐẶNG HÙNG THẮNG*

## Bài T4/206

*Cho tứ giác lồi $ABCD$ nội tiếp đường tròn tâm $O$ bán kính $R$. Chứng minh rằng nếu $AB^2 + CD^2 = 4R^2$ thì $AC \perp BD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-03-t4.svg' | relative_url }}" alt="Hình bài T4/206: Tứ giác nội tiếp ABCD với đường kính CE">
  <figcaption>Hình bài T4/206</figcaption>
</figure>

**Lời giải:**

1. Nếu $1$ trong $2$ đường chéo hoặc cả hai đường chéo của tứ giác $ABCD$ đi qua $O$ dễ dàng chứng minh được $AC \perp BD$.
2. Nếu không có đường chéo nào qua $O$: Nối $C$ với $O$ kéo dài cắt $(O)$ tại $E$. Ta có $\widehat{CDE} = 90^\circ \Rightarrow CD^2 + DE^2 = CE^2 = 4R^2$. Cùng với giả thiết $\Rightarrow DE = AB \Rightarrow AE \parallel BD$. Mà $\widehat{CAE} = 90^\circ \Rightarrow BD \perp AC$.

**Nhận xét:**
1. Hầu hết các bạn không xét trường hợp 1 mà mặc nhiên công nhận $E \ne D$.
2. Các bạn có lời giải tốt: *Nguyễn Hồng Sơn* (9T, Năng khiếu Ý Yên), *Trần Trung Nghĩa* (9T Trần Đăng Ninh, Nam Hà); *Đặng Quốc Khánh* (9A PTDL Lương Thế Vinh), *Mai Thanh Bình* (8M PTDL Mari Quyri), *Trần Phương*, *Bùi Quang Minh* (9A₁, Giảng Võ), *Phạm Huy Tùng* (PTCS Bế Văn Đàn), *Vũ Thành Nam*, *Nguyễn Tường Minh*, *Trần Bằng* (8H), *Nguyễn Long* (9H PTCS Trưng Vương, Hà Nội); *Bùi Nam Phương* (9A Chuyên Phong Châu, Vĩnh Phú); *Đào Thiện Hiệp* (9T Chuyên Kiến Xương, Thái Bình); *Vũ Thị Hồng* (tổ 12A khu 1 Vàng Danh, Uông Bí, Quảng Ninh); *Trịnh Kim Chi* (9T NK Hà Tĩnh); *Lê Huy* (9NK Đông Hà, Quảng Trị); *Võ Thanh Tùng* (9CT Quốc học Huế); *Nguyễn Hữu Hội*, *Tạ Quang Vương*, *Trần Lê Nam* (9T, Lê Khiết, Quảng Ngãi); *Lê Như Thạch* (PTTH Ngô Quyền, Đồng Nai), *Trần Hữu Nhơn* (9T Nguyễn Bỉnh Khiêm, Vĩnh Long); *Nguyễn Lê Hồng Minh* (7A₂ Bồi dưỡng giáo dục); *Nguyễn Lê Lực* (9A₁ cấp II thị trấn Đầm Dơi, Minh Hải).

*VKT*

## Bài T5/206

*Cho tam giác $ABC$ nhọn và điểm $M$ chuyển động trên đường thẳng $BC$. Vẽ trung trực của các đoạn $BM$ và $CM$ tương ứng cắt các đường thẳng $AB$ và $AC$ tại $P$ và $Q$. Chứng minh rằng đường thẳng qua $M$ và vuông góc với $PQ$ đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-03-t5.svg' | relative_url }}" alt="Hình bài T5/206: Đường thẳng qua M vuông góc PQ luôn đi qua điểm cố định K">
  <figcaption>Hình bài T5/206</figcaption>
</figure>

**Lời giải:** Hạ đường cao $AH$, gọi $I$ là trung điểm của $BM$ và $N$ là điểm đối xứng với $M$ qua $PQ$. Giả sử $M$ không trùng vào $H$, ta có $2$ đường thẳng $MN$, $AH$ cắt nhau tại điểm $K$. Do tính chất đối xứng nên ta có $PM = PB = PN$ và $B, M, N$ nằm trên đường tròn $(P; PB)$. Suy ra:
$$\widehat{BNK} = \frac{1}{2}\widehat{BPM} = \widehat{BPI} = \widehat{BAK},$$
và bốn điểm $N, A, B, K$ nằm trên cùng một đường tròn. Tương tự, bốn điểm $N, A, C, K$ cũng nằm trên cùng $1$ đường tròn. Từ đó suy ra $K$ nằm trên đường tròn ngoại tiếp $\triangle ABC$. Hơn nữa $AK \perp BC$ nên $K$ cố định.

Khi $M$ trùng vào $H$ thì hai đường thẳng $MN, AN$ trùng nhau và đường thẳng $MN$ cũng đi qua $K$. Vậy $K$ là điểm cần tìm.

**Nhận xét:** Các bạn gửi lời giải về tòa soạn đều giải đúng. Các bạn sau đây có lời giải tốt: *Nguyễn Xuân Thanh* (9A – PTCS Bế Văn Đàn – Hà Nội), *Trần Phương* (9A, Giảng Võ – Hà Nội), *Mai Thanh Bình* (8M – Marie Curie – Hà Nội), *Phạm Thái Hà* (9T, PTCS Phạm Huy Quang – Đông Hưng – Thái Bình).

*ĐẶNG VIỄN*

## Bài T6/206

*Giả sử $F_k$ là số hạng thứ $k$ của dãy Fibônaci $1, 1, 2, 3, 5, 8, \dots$ Chứng minh rằng với mọi $n$ số $4F_{n-2}F_nF_{n+2}F_{n+4} + 9$ là một số chính phương.*

**Lời giải** *(của bạn Đặng Việt Dũng, ĐHSP Hà Nội 1; Nguyễn Hoành, 10CT Phan Bội Châu, Nghệ An)*:

Ta hãy chứng minh
$$v_n = \left|F_{n+4}F_{n-2} - F_{n+2}F_n\right| = 3. \tag{*}$$

Thật vậy:
$$\begin{aligned}
v_n &= \left|(F_{n+3} + F_{n+2})F_{n-2} - F_{n+2}F_n\right| \\
&= \left|F_{n+3}F_{n-2} - F_{n+2}F_{n-1}\right| \\
&= \left|F_{n+3}(F_{n-1} - F_{n-3}) - F_{n+2}F_{n-1}\right| \\
&= \left|F_{n+3}F_{n-3} - F_{n-1}(F_{n+3} - F_{n+2})\right| \\
&= \left|F_{n+3}F_{n-3} - F_{n+1}F_{n-1}\right| = v_{n-1}.
\end{aligned}$$

Vậy $v_n = v_3 = |F_7F_1 - F_5F_3| = 3$. Từ đó:
$$4F_{n-2}F_nF_{n+2}F_{n+4} + 9 = 4F_nF_{n+2}(F_nF_{n+2} \pm 3) + 9 = (2F_nF_{n+2} \pm 3)^2.$$

**Nhận xét:**
1. Một số bạn chứng minh hệ thức $(*)$ bằng cách dùng công thức số hạng tổng quát của dãy Fibônaci:
$$F_n = \frac{1}{\sqrt{5}}\left(\frac{1 + \sqrt{5}}{2}\right)^n - \frac{1}{\sqrt{5}}\left(\frac{1 - \sqrt{5}}{2}\right)^n.$$
Rất hoan nghênh bạn *Nguyễn Xuân Thắng* (Đông Hà, Quảng Trị) đã đề xuất và giải ngắn gọn bài toán tổng quát: «Chứng minh rằng với mọi $k, l \in \mathbb{Z}^+$ thì $4F_nF_{n+k}F_{n+k+l}F_{n+2k+l} + F_k^2F_{k+l}^2$ là số chính phương». Với $k = l = 2$ ta có bài T6/206 nói trên.
2. Bài này được rất đông bạn tham gia giải. Các lời giải tốt bao gồm lời giải của các bạn: *Hồ Sỹ Hiền* (Quảng Trị), *Bùi Quang Minh* (9A Giảng Võ), *Lê Văn Mạnh* (Hoàng Văn Thụ, Hòa Bình), *Nguyễn Hoàng Công* (11, Quảng Ngãi), *Nguyễn Ngọc Kiên* (10A Thái Bình), *Lê Hoàng Linh*, *Nguyễn Bá Hùng* (ĐHTH Hà Nội).

*ĐẶNG HÙNG THẮNG*

## Bài T7/206

*Xét hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các tính chất sau đây:*
1. $|f(u) - f(v)| < |u - v| \quad \forall u \ne v$
2. $f\bigl(f(f(1992^{19^5}))\bigr) = 1992^{19^5}$.

*Tìm giá trị $f(1992^{19^5})$.*

**Lời giải:** Điều kiện 1) có thể viết lại dưới dạng:
$$|f(u) - f(v)| \le |u - v|, \quad \text{dấu «=» xảy ra} \iff u = v. \tag{1}$$

Đặt $f(1992^{19^5}) = x$, $f(x) = y$. Theo 2) ta có $f(y) = 1992^{19^5}$. Do đó:
$$\begin{aligned}
|x - 1992^{19^5}| &\ge |f(x) - f(1992^{19^5})| = |y - x| \\
&\ge |f(y) - f(x)| = |1992^{19^5} - y| \\
&\ge |f(1992^{19^5}) - f(y)| = |x - 1992^{19^5}|.
\end{aligned}$$

Suy ra, ở tất cả các bất đẳng thức trên phải đồng thời xảy ra dấu «$=$». Theo $(1)$, điều đó có được khi và chỉ khi $x = 1992^{19^5} = y$. Vậy $f(1992^{19^5}) = 1992^{19^5}$.

**Nhận xét:** Tòa soạn nhận được lời giải của 90 bạn gửi tới. Hầu hết các bạn có lời giải đúng. Tuy nhiên, không ít bạn cho lời giải quá rườm rà, cồng kềnh.

*NGUYỄN KHẮC MINH*

## Bài T8/206

*Chứng minh rằng:*
$$\cos\frac{8\pi}{35} + \cos\frac{12\pi}{35} + \cos\frac{18\pi}{35} = \frac{1}{2}\cos\frac{\pi}{5} + \frac{\sqrt{7}}{2}\sin\frac{\pi}{5}.$$

**Lời giải:** Ta có:
$$\begin{aligned}
\cos\frac{8\pi}{35} + \cos\frac{12\pi}{35} + \cos\frac{18\pi}{35} &= \cos\left(\frac{3\pi}{7} - \frac{\pi}{5}\right) + \cos\left(\frac{\pi}{7} + \frac{\pi}{5}\right) + \cos\left(\frac{5\pi}{7} - \frac{\pi}{5}\right) \\
&= \left(\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7}\right)\cos\frac{\pi}{5} + \left(\sin\frac{4\pi}{7} + \sin\frac{2\pi}{7} - \sin\frac{\pi}{7}\right)\sin\frac{\pi}{5}. \tag{1}
\end{aligned}$$

Mặt khác, ta có:
$$\begin{aligned}
\left(\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7}\right)\cdot 2\sin\frac{\pi}{7} &= \sin\frac{2\pi}{7} + \sin\frac{4\pi}{7} - \sin\frac{2\pi}{7} + \sin\frac{6\pi}{7} - \sin\frac{4\pi}{7} = \sin\frac{\pi}{7} \\
&\Rightarrow \cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7} = \frac{1}{2}. \tag{2}
\end{aligned}$$

Lại có:
$$\begin{aligned}
\left(\sin\frac{4\pi}{7} + \sin\frac{2\pi}{7} - \sin\frac{\pi}{7}\right)^2 &= \sin^2\frac{4\pi}{7} + \sin^2\frac{2\pi}{7} + \sin^2\frac{\pi}{7} + 2\sin\frac{4\pi}{7}\sin\frac{2\pi}{7} - 2\sin\frac{4\pi}{7}\sin\frac{\pi}{7} - 2\sin\frac{2\pi}{7}\sin\frac{\pi}{7} \\
&= \frac{1}{2}\left(1 - \cos\frac{8\pi}{7}\right) + \frac{1}{2}\left(1 - \cos\frac{4\pi}{7}\right) + \frac{1}{2}\left(1 - \cos\frac{2\pi}{7}\right) \\
&\quad + \cos\frac{2\pi}{7} - \cos\frac{6\pi}{7} + \cos\frac{5\pi}{7} - \cos\frac{3\pi}{7} + \cos\frac{3\pi}{7} - \cos\frac{\pi}{7} \\
&= \frac{3}{2} + \frac{1}{2}\left(\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7}\right) = \frac{7}{4} \quad (\text{theo } (2)) \\
&\Rightarrow \sin\frac{4\pi}{7} + \sin\frac{2\pi}{7} - \sin\frac{\pi}{7} = \frac{\sqrt{7}}{2} \quad \left(\text{vì } \sin\frac{4\pi}{7} + \sin\frac{2\pi}{7} - \sin\frac{\pi}{7} > 0\right). \tag{3}
\end{aligned}$$

Từ $(1)$, $(2)$ và $(3)$ ta có đpcm.

**Nhận xét:** Có nhiều bạn tham gia giải bài. Đa số các bạn đã giải bài toán theo cách trên. Các bạn có lời giải tốt: *Lê Văn Mạnh* (11CT, Hoàng Văn Thụ, Hòa Bình); *Phạm Đình Trường* (10CT, Trần Phú, Hải Phòng), *Ngô Đức Duy* (11CT, Trần Phú, Hải Phòng); *Phạm Lê Hùng* (A₀10 PTCT ĐHTH Hà Nội); *Nguyễn Việt Kiên* (12A, Nga Sơn II, Thanh Hóa), *Nhữ Quí Thơ*, *Lê Minh Hiếu* (11T, Lam Sơn, Thanh Hóa); *Phạm Hồng Linh* (10T, Phan Bội Châu, Nghệ An); *Hồ Sĩ Hiền*, *Nguyễn Văn Thanh*, *Nguyễn Xuân Thắng*, *Hoàng Kim Long*, *Nguyễn Quang Ngọc* (Quảng Trị); *Nguyễn Hoàng Công*, *Nguyễn Chí Linh* (11T, Lê Khiết, Quảng Ngãi); *Phan Hoàng Việt* (12A, Quốc học Qui Nhơn, Bình Định); *Lê Như Thạch* (12CT, Ngô Quyền, Đồng Nai); *Nguyễn Xuân Hùng* (12CT, Buôn Ma Thuột, Đăklăk), *Ngô Đăng Hà An* (12A, Lê Quí Đôn, Long An); *Lăng Lâm Huy Hoàng* (12A₁, Bạc Liêu, Minh Hải) và *Võ Hoàng Trung* (12A, Trà Vinh).

*NGUYỄN KHẮC MINH*

## Bài T9/206

*$M$ là một điểm nằm trong mặt phẳng của đa giác đều $A_1A_2\dots A_n$ có tâm $O$. Gọi $M_1, M_2, \dots, M_n$ lần lượt là hình chiếu (vuông góc) của $M$ trên các đường thẳng chứa các cạnh $A_1A_2, A_2A_3, \dots, A_{n-1}A_n$ và $A_nA_1$ của đa giác đã cho, và $G$ là trọng tâm của hệ các điểm $\{M_1, M_2, \dots, M_n\}$. Chứng minh rằng:*
1. $\overrightarrow{OA_1} + \overrightarrow{OA_2} + \dots + \overrightarrow{OA_n} = \vec{0}$.
2. $G$ là trung điểm của $OM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-03-t9.svg' | relative_url }}" alt="Hình bài T9/206: Đa giác đều A1A2...An tâm O, điểm M, các hình chiếu Mi và đối xứng Bi">
  <figcaption>Hình bài T9/206</figcaption>
</figure>

**Lời giải:**

1. Kí hiệu $f = Q_{\frac{2\pi}{n}}$ là phép quay véctơ góc $\varphi = \dfrac{2\pi}{n}$ và qui ước $A_{n+1}$ là $A_1$. Vì $(\overrightarrow{OA_i}, \overrightarrow{OA_{i+1}}) = \dfrac{2\pi}{n}$, nên nếu $A_1A_2\dots A_n$ có hướng dương (xem hình vẽ) thì $\overrightarrow{OA_{i+1}} = f(\overrightarrow{OA_i})$, $\forall i = \overline{1, n}$. Do đó:
$$\sum_{i=1}^n \overrightarrow{OA_{i+1}} = \sum_{i=1}^n \left[f(\overrightarrow{OA_i})\right] = f\left(\sum_{i=1}^n \overrightarrow{OA_i}\right),$$
nghĩa là $\vec{s} = f(\vec{s})$, trong đó ta đã đặt $\vec{s} = \overrightarrow{OA_1} + \overrightarrow{OA_2} + \dots + \overrightarrow{OA_n}$. Điều đó chứng tỏ $\vec{s} = \vec{0}$. Thật vậy, nếu $\vec{s} \ne \vec{0}$ thì $(\vec{s}, f(\vec{s})) = (\vec{s}, \vec{s}) = 0$, trái với $(\vec{s}, f(\vec{s})) = \dfrac{2\pi}{n}$.

2. Gọi $B_i$ là điểm đối xứng của $M$ qua đường thẳng $A_iA_{i+1}$, cũng có nghĩa $B_i$ là ảnh của $M_i$ trong phép vị tự $V_{M, k=2}$ tâm $M$, tỉ số $k = 2$. Dễ thấy rằng:
$$(\overrightarrow{A_iB_i}, \overrightarrow{A_iB_{i-1}}) = 2\left[(\overrightarrow{A_iA_{i+1}}, \overrightarrow{A_iM}) + (\overrightarrow{A_iM}, \overrightarrow{A_iA_{i-1}})\right] = 2(\overrightarrow{A_iA_{i+1}}, \overrightarrow{A_iA_{i-1}}) = 2\alpha = 2\left(\frac{n-2}{n}\right)\pi.$$
Suy ra $\overrightarrow{A_iB_{i-1}} = f'(\overrightarrow{A_iB_i})$, $\forall i = \overline{1, n}$, trong đó $f' = Q_{2\alpha}$ là phép quay véctơ góc $2\alpha = 2\left(\dfrac{n-2}{n}\right)\pi$.

Do đó:
$$\sum_{i=1}^n \overrightarrow{A_iB_{i-1}} = \sum_{i=1}^n \left[f'(\overrightarrow{A_iB_i})\right] = f'\left(\sum_{i=1}^n \overrightarrow{A_iB_i}\right),$$
nghĩa là $\vec{v} = f'(\vec{u})$, trong đó ta đã đặt $\vec{u} = \sum_{i=1}^n \overrightarrow{A_iB_i}$ và $\vec{v} = \sum_{i=1}^n \overrightarrow{A_iB_{i-1}}$. Nhưng lại có (xét đa giác $A_1B_1A_2B_2\dots A_iB_i\dots A_nB_nA_1$): $\vec{u} + (-\vec{v}) = \vec{u} - \vec{v} = \vec{0}$, nghĩa là $\vec{u} = \vec{v}$. Từ đó ta được $\vec{u} = f'(\vec{u})$.

Lý luận tương tự như trên (1), ta đi đến kết luận $\vec{u} = \vec{v} = \vec{0}$, nghĩa là:
$$\sum_{i=1}^n \overrightarrow{A_iB_i} = \sum_{i=1}^n (\overrightarrow{OB_i} - \overrightarrow{OA_i}) = \vec{0} \Rightarrow \sum_{i=1}^n \overrightarrow{OB_i} = \sum_{i=1}^n \overrightarrow{OA_i} = \vec{0}.$$
Điều đó chứng tỏ rằng $O$ cũng là trọng tâm của hệ điểm $\{B_1, B_2, \dots, B_n\}$.

Cuối cùng, vì phép vị tự $V_{M, k'=\frac{1}{2}}$ biến $B_i$ thành $M_i$ ($i = \overline{1, n}$) nên cũng biến trọng tâm $O$ của hệ điểm $\{B_1, B_2, \dots, B_n\}$ thành trọng tâm $G$ của hệ điểm $\{M_1, M_2, \dots, M_n\}$. Vậy ta được $\overrightarrow{MG} = \dfrac{1}{2}\overrightarrow{MO}$, nghĩa là $G$ là trung điểm của $OM$ (đ.p.c.m.).

**Nhận xét:**
1. Để chứng minh $\vec{s} = \sum_{i=1}^n \overrightarrow{OA_i} = \vec{0}$, có thể lập luận rằng $\vec{s}$ cộng tuyến với mọi véctơ $\overrightarrow{OA_i}$ ($i = \overline{1, n}$) do $OA_i$ là trục đối xứng của đa giác $A_1A_2\dots A_n$.
2. Để chứng minh $G$ là trung điểm của $OM$, ngoài cách diễn tả $\overrightarrow{MG} = \dfrac{1}{2}\overrightarrow{MO}$, còn có thể thay bởi $n\overrightarrow{MG} = \dfrac{n}{2}\overrightarrow{MO}$, hay là $\overrightarrow{MM_1} + \overrightarrow{MM_2} + \dots + \overrightarrow{MM_n} = \dfrac{1}{2}(\overrightarrow{MA_1} + \overrightarrow{MA_2} + \dots + \overrightarrow{MA_n})$. Với ý tưởng này, bạn *Phan Hoàng Việt* (lớp 12A, trường Quốc học Qui Nhơn) và một số bạn nữa đề xuất cách giải sau: Qua $M$ kẻ đường song song với cạnh $A_iA_{i+1}$ của đa giác đều. Đường song song này cắt hai đường thẳng chứa hai cạnh $A_{i-1}A_i$ và $A_{i+1}A_{i+2}$ (cùng liền kề với cạnh $A_iA_{i+1}$) lần lượt ở $D_i$ và $C_i$ thì $\overrightarrow{MM_i} = \dfrac{1}{2}(\overrightarrow{MC_i} + \overrightarrow{MD_i})$ và $\overrightarrow{MC_i} + \overrightarrow{MD_{i+1}} = \overrightarrow{MA_{i+1}}$. Từ đó suy ra $\sum_{i=1}^n \overrightarrow{MM_i} = \dfrac{1}{2}\sum_{i=1}^n \overrightarrow{MA_i}$ (đ.p.c.m.).

**Nhận xét chung:** Các bạn sau đây có lời giải tốt hơn cả: *Phạm Minh Phương* (11A ĐHSPHN1), *Lê Anh Vũ* (11CT Quốc học Huế), *Trần Hiền Thanh* (10 Trường Đào Duy Từ, Quảng Bình), *Bùi Nguyên Minh* (10A, PTTH chuyên Thái Bình), *Phạm Đình Trường* (10CT Trần Phú, Hải Phòng), *Phan Hoàng Việt* (12A, Quốc học Quy Nhơn).

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/206

*Gọi $a, a'$; $b, b'$ và $c, c'$ là độ dài các cặp cạnh đối diện của một tứ diện có thể tích $V$. Chứng minh rằng:*
$$36V\sqrt{2} \le a^3 + a'^3 + b^3 + b'^3 + c^3 + c'^3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-03-t10.svg' | relative_url }}" alt="Hình bài T10/206: Hình hộp AB'CD'.C'DA'B ngoại tiếp tứ diện ABCD">
  <figcaption>Hình bài T10/206</figcaption>
</figure>

**Lời giải** *(Dựa theo Phạm Mạnh Quang, 11T, PTTH Lam Sơn, Thanh Hóa)*:

Dựng hình hộp $AB'CD'\cdot C'DA'B$ ngoại tiếp tứ diện $ABCD$, mỗi cạnh của tứ diện là một trong hai đường chéo của một mặt của hình hộp (xem hình). Đặt $AD' = m$, $AC' = n$, $AB' = p$ và $BC = a$, $DA = a'$; $CA = b$, $DB = b'$; $AB = c$, $DC = c'$. Thế thì ta có:
$$a^2 + a'^2 = 2(n^2 + p^2).$$

Từ đó suy ra:
$$(a^2 + a'^2)\sqrt{\frac{a^2 + a'^2}{2}} = 2(n^2 + p^2)\sqrt{n^2 + p^2} \ge 4\sqrt{2}\,np\sqrt{np}. \tag{1}$$

Mặt khác, ta có bất đẳng thức:
$$\sqrt[3]{\frac{a^3 + a'^3}{2}} \ge \sqrt{\frac{a^2 + a'^2}{2}}. \tag{*}$$

Thật vậy, bất đẳng thức này tương đương với bất đẳng thức:
$$\begin{aligned}
&a^3 + a'^3 \ge (a^2 + a'^2)\sqrt{\frac{a^2 + a'^2}{2}} \tag{2} \\
\iff &(a^3 + a'^3)^2 \ge \left[(a^2 + a'^2)\sqrt{\frac{a^2 + a'^2}{2}}\right]^2 \\
\iff &a^6 + a'^6 + 4a^3a'^3 - 3a^4a'^2 - 3a^2a'^4 \ge 0 \\
\iff &(a - a')^2(a^4 + 2a^3a' + 2aa'^3 + a'^4) \ge 0.
\end{aligned}$$

Từ $(1)$ và $(2)$ ta được:
$$a^3 + a'^3 \ge 4\sqrt{2}\,np\sqrt{np}. \tag{3}$$

Chứng minh tương tự:
$$b^3 + b'^3 \ge 4\sqrt{2}\,pm\sqrt{pm}, \tag{4}$$
$$c^3 + c'^3 \ge 4\sqrt{2}\,mn\sqrt{mn}. \tag{5}$$

Từ $(3)$, $(4)$ và $(5)$ ta được:
$$(a^3 + a'^3)(b^3 + b'^3)(c^3 + c'^3) \ge (4\sqrt{2}\,mnp)^3. \tag{6}$$

Mặt khác, lại có (bất đẳng thức Côsi đối với ba số $\ge 0$):
$$\left[\frac{(a^3 + a'^3) + (b^3 + b'^3) + (c^3 + c'^3)}{3}\right]^3 \ge (a^3 + a'^3)(b^3 + b'^3)(c^3 + c'^3). \tag{7}$$

Từ $(6)$ và $(7)$ suy ra:
$$a^3 + a'^3 + b^3 + b'^3 + c^3 + c'^3 \ge 12\sqrt{2}\,mnp. \tag{8}$$

Dễ thấy rằng thể tích hình hộp $AB'CD'\cdot C'DA'B$ gấp $3$ lần thể tích $V$ của tứ diện $ABCD$ nội tiếp nó và không lớn hơn thể tích hình hộp chữ nhật có ba kích thước là $m, n, p$; nghĩa là:
$$mnp \ge 3V. \tag{9}$$

Từ $(8)$ và $(9)$ ta được bất đẳng thức cần tìm. Dấu đẳng thức xảy ra khi và chỉ khi $m = n = p$ và do đó khi và chỉ khi $a = a' = b = b' = c = c'$; nghĩa là khi và chỉ khi tứ diện là đều.

**Nhận xét:**
1. Lời giải trên đây sử dụng tối thiểu kiến thức về bất đẳng thức; ngoài các bất đẳng thức thông thường có trong SGK chỉ sử dụng thêm BĐT Côsi đối với $3$ số không âm và chứng minh thêm BĐT $(2)$ mà thôi.
2. Nếu không sử dụng hình hộp ngoại tiếp tứ diện $ABCD$ thì có thể xuất phát từ BĐT hiển nhiên sau đây: $V \le \dfrac{1}{6}BC \cdot AM \cdot DD'$ (trong đó $AM$ là trung tuyến xuất phát từ $A$ của đáy $ABC$, $DD'$ là trọng tuyến xuất phát từ đỉnh $D$ của tứ diện) và thiết lập công thức $9DD'^2 = 3(a'^2 + b'^2 + c'^2) - (a^2 + b^2 + c^2)$. Từ đó suy ra:
$$12(36V)^2 \le 6a^2(4b^2 + 4c^2 - 2a^2) \times (3a'^2 + 3b'^2 + 3c'^2 - a^2 - b^2 - c^2),$$
và $6(36V\sqrt{2})^2 \le (a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2)^3$. Cuối cùng, sử dụng BĐT $(2)$ suy rộng cho $6$ số:
$$\left(\frac{a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2}{6}\right)^{\frac{1}{2}} \le \left(\frac{a^3 + a'^3 + b^3 + b'^3 + c^3 + c'^3}{6}\right)^{\frac{1}{3}}.$$
3. Nhìn chung, nhiều bạn sử dụng thành thạo các bất đẳng thức Côsi và Bunhiacôpski, và vì vậy lời giải khá ngắn gọn. Tuy nhiên, một số lời giải thừa nhận khá nhiều kết quả về BĐT hình học cũng như đại số. Có bạn, ngoài BĐT đại số $(*)$ trên đây, còn sử dụng cả BĐT trong tam giác $a^2 + b^2 + c^2 \ge 4S\sqrt{3}$ (trong đó $S$ là diện tích tam giác có ba cạnh là $a, b, c$) và BĐT sau trong tứ diện: $S^3 \ge 216\sqrt{3}\,V^2$ (Bài toán 10/114 trong THTT số 2/1981) mà việc chứng minh cũng không phải dễ dàng. Đó là điều nên tránh.

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/206

*Một xe máy xuống dốc, từ đỉnh một quả đồi, hình bán cầu, đi theo một đường tròn lớn. Xe rời khỏi mặt đồi sau khi đi được một quãng. Sau đó xe có rơi xuống mặt đồi không. Lực ma sát của mặt đồi và lực cản của không khí không đáng kể.*

**Hướng dẫn giải:** Khi rời khỏi mặt đồi, phản lực $N$ triệt tiêu, và sau đó xe chuyển động theo quỹ đạo parabol. Dễ dàng (bằng hình học hoặc dựa vào việc khảo sát chuyển động của xe theo quỹ đạo parabol) chứng minh rằng xe không rơi xuống mặt đồi (mà rơi xuống mặt đường ngang cách chân đồi một khoảng xác định).

**Nhận xét:** Các em có lời giải đúng: *Trương Hàm Yêng* (12A, Lí Tự Trọng, Cần Thơ); *Nguyễn Hữu Hải* (12A PTTH II Hoài Nhơn, Bình Định); *Nguyễn Đình Thịnh* (10CL, PTTH Phan Bội Châu, Vinh, Nghệ An); *Phan Đứng Hùng* (11CL Quốc học Huế), *Nguyễn Trọng Nghĩa* (12A, PTTH Việt Trì, Vĩnh Phú).

*OK*

## Bài L2/206

*Cho mạch điện $AB$ như hình vẽ, trong đó hai cuộn dây $L_1$ và $L_2$ hoàn toàn giống nhau. Điện trở thuần của toàn mạch là $200\,\Omega$. Khi mắc với $AB$ một hiệu điện thế xoay chiều hình sin có tần số $50\,\text{Hz}$ thì hiệu điện thế hiệu dụng giữa hai đầu cuộn dây ở cả $L_1$ và $L_2$ có cùng một giá trị và dòng điện chạy trong hai cuộn dây lệch pha so với nhau một góc là $\dfrac{\pi}{2}$. Hãy tính độ tự cảm của mỗi cuộn dây, điện dung của tụ điện và hệ số công suất của toàn mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-03-l2.svg' | relative_url }}" alt="Hình bài L2/206: Mạch điện AB gồm cuộn dây L1, nút M, cuộn dây L2 song song tụ C">
  <figcaption>Hình bài L2/206</figcaption>
</figure>

**Hướng dẫn giải:** Dùng phương pháp giản đồ véctơ. Vẽ véctơ $\vec{U}_{MB}$, từ đó vẽ véctơ $\vec{I}_C$ và $\vec{I}_{L_2}$ và do đó vẽ được véctơ $\vec{I}$. Theo đề bài $U_{AM} = U_{MB}$ và $2R = 200\,\Omega$ ($R$ là điện trở thuần của mỗi cuộn), ngoài ra $\vec{I}_{L_1} \perp \vec{I}_{L_2}$. Từ đó sẽ tìm được:
$$L = \frac{1}{\pi}\,\text{H} \approx 0{,}318\,\text{H}; \qquad C = \frac{10^{-4}}{\pi}\,\text{F} \approx 31{,}8\,\mu\text{F}; \qquad k = \cos\varphi = 1.$$

**Nhận xét:** Các em có lời giải đúng: *Đạo Lý* (12A, PTTH chuyên, Thái Bình); *Nguyễn Hồng Vũ* (12A, PTTH Vụ Bản A, Nam Hà); *Nguyễn Hữu Hải* (12A, PTTH II Hoài Nhơn, Bình Định).

*MT*
