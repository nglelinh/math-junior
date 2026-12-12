---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 439)"
slug: "12-giai-bai-ky-truoc-439"
section: "Giải bài kì trước"
author: "THTT"
issue: 443
month: "05"
year: 2014
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/443/12-giai-bai-ky-truoc-439/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/photos/header-giaibai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/439 (Lớp 6)

*Cho số $\overline{155*710*4*16}$. Hỏi có thể thay ba dấu $*$ bởi ba chữ số phân biệt nào trong các chữ số từ $1$ đến $9$ để số đó luôn chia hết cho $396$?*

**Lời giải.** Đặt số cần tìm là $N = \overline{155a710b4c16}$ với $6 = 1 + 2 + 3 \le a + b + c \le 7 + 8 + 9 = 24$ (1).

Do $396 = 4 \cdot 9 \cdot 11$ mà ba số $4, 9, 11$ nguyên tố sánh đôi nên cần tìm số $N$ chia hết cho mỗi số $4, 9, 11$.

- Vì số $N$ có hai chữ số tận cùng là $16$ nên $N$ chia hết cho $4$.
- Số $N$ chia hết cho $9$ khi tổng các chữ số $1 + 5 + 5 + 7 + 1 + 4 + 1 + 6 + a + b + c$ chia hết cho $9$, tức là $(3 + a + b + c)$ chia hết cho $9$; kết hợp với (1) thì $a + b + c$ chỉ có thể là $6, 15, 24$ (2).
- Số $N$ chia hết cho $11$ khi hiệu số $(5 + a + 1 + b + c + 6) - (1 + 5 + 7 + 4 + 1)$ chia hết cho $11$, tức là $(a + b + c - 6)$ chia hết cho $11$; kết hợp với (2) thì $a + b + c$ chỉ có thể là $6 = 1 + 2 + 3$.

*Kết luận.* Để số $N$ chia hết cho $396$ thì có thể thay $(a, b, c)$ bởi mỗi bộ ba chữ số sau: $(1, 2, 3)$, $(1, 3, 2)$, $(2, 1, 3)$, $(2, 3, 1)$, $(3, 1, 2)$, $(3, 2, 1)$. $\blacksquare$

*Nhận xét (Việt Hải):* Một số bạn vẫn giữ ba dấu $*$ nên không thấy rõ chữ số nào ở vị trí nào. Có 6 bạn ở Phú Thọ, Hải Phòng, Nghệ An, Quảng Ngãi có lời giải đúng.

---

## Bài T2/439 (Lớp 7)

*Về phía ngoài của tam giác $ABC$, dựng tam giác $XBC$ cân tại $X$ có góc $BXC$ bằng $120^\circ$ và các tam giác $YCA, ZAB$ đều. Chứng minh $XA$ vuông góc với $YZ$.*

**Lời giải.** Gọi $E$ là giao điểm của $XA$ với $YZ$. Trên nửa mặt phẳng bờ $XC$ không chứa $A$ lấy điểm $K$ sao cho $\triangle XCK = \triangle XBA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-12-t2-439.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/439">
  <figcaption>Hình vẽ giải Bài T2/439</figcaption>
</figure>

Ta có $XK = XA$ và $\widehat{KXC} = \widehat{AXB}$, suy ra $\widehat{AXK} = \widehat{BXC} = 120^\circ$, do đó $\widehat{XAK} = 30^\circ$.

Mặt khác, ta có $CK = BA = AZ$ (vì $\triangle XCK = \triangle XBA$ và $\triangle ABZ$ đều); $CA = AY$ (vì $\triangle YCA$ đều);

$$\begin{aligned}
\widehat{ACK} &= \widehat{ACB} + \widehat{BCX} + \widehat{XCK} = \widehat{C} + 30^\circ + \widehat{XBA} = \widehat{C} + 30^\circ + 30^\circ + \widehat{B} \\
&= 60^\circ + (180^\circ - \widehat{A}) = 240^\circ - (360^\circ - \widehat{YAC} - \widehat{ZAB} - \widehat{YAZ}) = \widehat{YAZ};
\end{aligned}$$

suy ra $\triangle CAK = \triangle AYZ$ (c.g.c), do đó $\widehat{CAK} = \widehat{AYZ} = \widehat{EYA}$.

Ta có $\widehat{EAY} + \widehat{CAK} = 180^\circ - (\widehat{YAC} + \widehat{XAK}) = 90^\circ$, mà $\widehat{EAY} + \widehat{EYA} = 90^\circ$, suy ra $\widehat{AEY} = 90^\circ$. Vậy $XA \perp YZ$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Ngoài cách trên, có thể dựng điểm $M$ đối xứng với $X$ qua $BC$ rồi chứng minh $MY = MZ = AX$. Tuyên dương 6 bạn ở Vĩnh Phúc, Nghệ An có lời giải tốt.

## Bài T3/439

*Tìm các số nguyên dương $x, y$ thỏa mãn điều kiện $(x^2 - 9y^2)^2 = 33y + 16$ $(*)$.*

**Lời giải.** Do $y \in \mathbb{Z}^+$ nên $\text{VP}(*) > 0$, ta có:

$$\text{PT } (*) \Leftrightarrow x^2 = (3y)^2 \pm \sqrt{33y + 16} \quad (**)$$

- Xét $y = 1$, ta có $\left[\begin{aligned} x^2 &= 16 \\ x^2 &= 2 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= \pm 4 \\ x &= \pm\sqrt{2}, \end{aligned}\right.$ kết hợp với điều kiện $x \in \mathbb{Z}^+$ suy ra $x = 4$.
- Xét $y \ge 2$. Trước hết ta luôn có: $6y + 1 > 6y - 1 > \sqrt{33y + 16}$. Thật vậy, $6y - 1 > 0$ nên $6y - 1 > \sqrt{33y + 16} \Leftrightarrow 36y^2 - 12y + 1 > 33y + 16 \Leftrightarrow 9y(4y - 5) - 15 > 0$ (đúng do $y \ge 2 \Rightarrow 9y(4y - 5) - 15 > 39 > 0$). Từ đó ta có:
  $$(3y)^2 - \sqrt{33y + 16} > (3y)^2 - (6y - 1) = (3y - 1)^2 \Rightarrow (3y - 1)^2 < (3y)^2 - \sqrt{33y + 16} < (3y)^2;$$
  $$(3y)^2 + \sqrt{33y + 16} < (3y)^2 + (6y + 1) = (3y + 1)^2 \Rightarrow (3y)^2 < (3y)^2 + \sqrt{33y + 16} < (3y + 1)^2.$$
  Kẹp giữa bình phương của hai số tự nhiên liên tiếp nên $(3y)^2 \pm \sqrt{33y + 16}$ không thể là số chính phương. Suy ra với $y \ge 2$ không tồn tại $x$ thỏa mãn $(**)$ và $(*)$.

Vậy có duy nhất một cặp số nguyên dương thỏa mãn điều kiện $(*)$ là $(x; y) = (4; 1)$. $\blacksquare$

*Nhận xét (Nguyễn Anh Quân):* Bạn đọc còn gửi nhiều hướng giải khác như giới hạn giá trị của $x$ ($x \in \{1; 2; 3; 4; 5\}$), giới hạn giá trị của $y$ ($y \in \{1; 2; 3\}$ hoặc phân tích $(x^2 - 9y^2 - 4)(x^2 - 9y^2 + 4) = 3 \cdot 11 \cdot y$), hoặc đánh giá $(x - 3y)^2 < 4 \Rightarrow (x - 3y)^2 = 1$. Tuyên dương 11 bạn ở Hà Tĩnh, Hà Nam, Nghệ An, Vĩnh Phúc, Đăk Lăk, Hà Nội, TP Hồ Chí Minh, Phú Thọ.

## Bài T4/439

*Giải hệ phương trình:*

$$(\text{I}) \begin{cases} 6(1 - x)^2 = \dfrac{1}{y} & (1) \\[6pt] 6(1 - y)^2 = \dfrac{1}{x} & (2) \end{cases}$$

**Lời giải.** ĐK: $x \neq 0, y \neq 0$. Từ hệ $(\text{I})$ suy ra:

$$y(1 - x)^2 = x(1 - y)^2 \left(= \frac{1}{6}\right) \Leftrightarrow x^2y - xy^2 - x + y = 0 \Leftrightarrow (x - y)(xy - 1) = 0 \Leftrightarrow \left[\begin{aligned} x &= y \\ xy &= 1. \end{aligned}\right.$$

- Nếu $x = y$, thay vào (1) ta được:
  $$6(1 - x)^2 = \frac{1}{x} \Leftrightarrow 6x^3 - 12x^2 + 6x - 1 = 0 \Leftrightarrow 8x^3 - 12x^2 + 6x + 1 = 2x^3$$
  $$\Leftrightarrow (2x - 1)^3 = 2x^3 \Leftrightarrow 2x - 1 = \sqrt[3]{2}x \Leftrightarrow x = \frac{1}{2 - \sqrt[3]{2}} = y.$$
- Nếu $xy = 1$, thay vào (1) ta có:
  $$6(1 - x)^2 = \frac{xy}{y} \Leftrightarrow 6x^2 - 13x + 6 = 0 \Leftrightarrow \left[\begin{aligned} x &= \frac{2}{3} \\ x &= \frac{3}{2}. \end{aligned}\right.$$
  Với $x = \dfrac{2}{3}$ ta được $y = \dfrac{3}{2}$; với $x = \dfrac{3}{2}$ ta được $y = \dfrac{2}{3}$.

Các cặp số $(x; y)$ bằng $\left(\dfrac{1}{2 - \sqrt[3]{2}}; \dfrac{1}{2 - \sqrt[3]{2}}\right)$, $\left(\dfrac{2}{3}; \dfrac{3}{2}\right)$, $\left(\dfrac{3}{2}; \dfrac{2}{3}\right)$ đều thỏa mãn hệ $(\text{I})$, do đó là nghiệm của $(\text{I})$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Hầu hết các bạn đều tìm đúng nghiệm. Tuyên dương 18 bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Bắc Ninh, Hà Nam, Thanh Hóa, Nghệ An, Quảng Nam, Đăk Lăk.

## Bài T5/439

*Cho nửa đường tròn $(O)$ đường kính $AB = 2R$ và một điểm $C$ nằm trên nửa đường tròn đó. Kẻ $CH \perp AB$ ($H$ khác $O$). Hai điểm $E, F$ thay đổi trên nửa đường tròn $(O)$ sao cho $\widehat{CHE} = \widehat{CHF}$. Chứng minh rằng đường thẳng $EF$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-12-t5-439.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/439">
  <figcaption>Hình vẽ giải Bài T5/439</figcaption>
</figure>

**Lời giải.** Không giảm tính tổng quát có thể giả sử $H$ nằm giữa $A, O$. Từ giả thiết suy ra $\widehat{EHA} = \widehat{FHO}$.

**Cách 1.** Gọi $E'$ là điểm đối xứng với $E$ qua $AB$, suy ra $E'$ thuộc đường tròn $(O)$. Ta có $\widehat{FHO} = \widehat{EHA} = \widehat{AHE'}$, dẫn tới $F, H, E'$ thẳng hàng.

Mặt khác, $\widehat{EHF} = 2\widehat{FHC} = 2\widehat{EE'F} = \widehat{EOF}$, nên tứ giác $EHOF$ nội tiếp.

Vậy $\widehat{EFO} = \widehat{EHA} \Rightarrow \widehat{IFO} = \widehat{FHO}$. Gọi $I$ là giao điểm của $EF$ và $AB$, dễ thấy $\triangle IOF \sim \triangle FOH$ (g.g)

$$\Rightarrow \frac{IO}{FO} = \frac{OF}{OH} \Rightarrow IO = \frac{OF^2}{OH} = \frac{R^2}{OH} \text{ không đổi.}$$

Từ đó $I$ là điểm cố định. Vậy $EF$ luôn đi qua điểm $I$ cố định.

**Cách 2.** Giả sử tiếp tuyến của đường tròn $(O)$ tại $C$ cắt $AB$ tại $I$. Gọi $F'$ là giao điểm thứ hai của $IE$ với đường tròn $(O)$. Ta sẽ chứng minh $F' \equiv F$.

Thật vậy, ta có $IC^2 = IE \cdot IF'$ (1). Lại có $\triangle ICO$ vuông tại $C$, có $CH \perp IO$ nên $IC^2 = IH \cdot IO$ (2).

Từ (1) và (2) ta có $IE \cdot IF' = IH \cdot IO$, suy ra tứ giác $EHOF'$ nội tiếp, ta có $\widehat{EHA} = \widehat{EF'O} = \widehat{F'EO} = \widehat{F'HO}$. Suy ra $\widehat{CHE} = \widehat{CHF'}$. Kết hợp với giả thiết $\widehat{CHE} = \widehat{CHF}$, suy ra $F' \equiv F$. Vậy $EF$ luôn đi qua điểm $I$ cố định. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương 5 bạn ở Hà Nội, Hà Nam, Nghệ An, Đăk Lăk có lời giải tốt.

## Bài T6/439

*Giải phương trình*

$$\sqrt{2 + \sqrt{2 + \sqrt{2 + \sqrt{2 + x}}}} = \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + x}}}}.$$

**Lời giải.** Điều kiện xác định $x \ge -2$.

**Cách 1.** Xét hiệu $(x + 2)^3 - (6 + x)^2 = x^3 + 5x^2 - 28 = (x - 2)(x^2 + 7x + 14)$. Ta thấy $x^2 + 7x + 14 = \left(x + \dfrac{7}{2}\right)^2 + \dfrac{7}{4} > 0$ với mọi $x$.

- Nếu $x > 2$ thì $(x + 2)^3 > (6 + x)^2 \Leftrightarrow \sqrt{2 + x} > \sqrt[3]{6 + x} > 2$ (1).
  Áp dụng BĐT (1) khi thay $x$ bởi $\sqrt{2 + x} > 2$ và lặp lại $3$ lần ta thu được:
  $$\sqrt{2 + \sqrt{2 + \sqrt{2 + \sqrt{2 + x}}}} > \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + x}}}}.$$
  Như vậy phương trình không có nghiệm $x > 2$.
- Nếu $-2 \le x < 2$ thì $(x + 2)^3 < (6 + x)^2 \Leftrightarrow \sqrt{2 + x} < \sqrt[3]{6 + x} < 2$. Suy luận tương tự ta có $\text{VT} < \text{VP}$, nên không có nghiệm $-2 \le x < 2$.
- Với $x = 2$ thì mỗi vế của phương trình đều bằng $2$.

Vậy phương trình đã cho có nghiệm duy nhất $x = 2$.

**Cách 2.** Nhận thấy $x = -2$ không nghiệm đúng phương trình. Với $x > -2$ đặt $f(x) = \sqrt{2 + x}$ và $g(x) = \sqrt[3]{6 + x}$ thì phương trình có dạng $f(f(f(f(x)))) = g(g(g(g(x))))$. Do $f'(x) = \dfrac{1}{2\sqrt{2 + x}} > 0$ và $g'(x) = \dfrac{1}{3\sqrt[3]{(6 + x)^2}} > 0$ nên $f, g$ đồng biến trên $(-2; +\infty)$.

- Với $x > 2$ thì $f(x) > g(x) > 2 \Rightarrow f(f(f(f(x)))) > g(g(g(g(x)))) \Rightarrow \text{VT} > \text{VP}$.
- Với $-2 < x < 2$ thì $f(x) < g(x) < 2$, tương tự có $\text{VT} < \text{VP}$.
- Với $x = 2$ thử thấy thỏa mãn. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Kết quả vẫn đúng cho trường hợp tổng quát có $n$ dấu căn mỗi vế. Tuyên dương 11 bạn ở Hưng Yên, Phú Thọ, Vĩnh Phúc, Nam Định, Hà Tĩnh, Quảng Trị, Đồng Nai, Long An, An Giang, Phú Yên.

## Bài T7/439

*Giải hệ phương trình*

$$\begin{cases} 4x^2 = (\sqrt{x^2 + 1} + 1)(x^2 - y^3 + 3y - 2) & (1) \\ (x^2 + y^2)^2 + 1 = x^2 + 2y & (2) \end{cases}$$

**Lời giải.** Từ (2), ta có $(x^2 + y^2)^2 - (x^2 + y^2) = -(y - 1)^2 \le 0 \Rightarrow 0 \le x^2 + y^2 \le 1$. Do đó $|x| \le 1$; $|y| \le 1$.

- Nếu $\sqrt{x^2 + 1} - 1 = 0 \Leftrightarrow x = 0$, thay vào hệ ta được $\begin{cases} y^3 - 3y + 2 = 0 \\ y^4 + 1 = 2y \end{cases} \Leftrightarrow y = 1$. Như vậy $(x; y) = (0; 1)$ là một nghiệm.
- Nếu $\sqrt{x^2 + 1} - 1 \neq 0 \Leftrightarrow x \neq 0$, nhân hai vế của (1) với $\sqrt{x^2 + 1} - 1$, ta được
  $$4x^2(\sqrt{x^2 + 1} - 1) = x^2(x^2 - y^3 + 3y - 2) \Leftrightarrow 4(\sqrt{x^2 + 1} - 1) = x^2 - y^3 + 3y - 2 \tag{3}$$
  $$\Leftrightarrow x^2 + 1 - 4\sqrt{x^2 + 1} + 3 = y^3 - 3y + 2 \Leftrightarrow (\sqrt{x^2 + 1} - 1)(\sqrt{x^2 + 1} - 3) = (y + 2)(y - 1)^2 \tag{4}$$
  Với $x \neq 0$; $|x| \le 1$; $|y| \le 1$, ta có $\sqrt{x^2 + 1} - 1 > 0$; $\sqrt{x^2 + 1} - 3 < 0$; $(y + 2)(y - 1)^2 \ge 0$. Nên $\text{VT}(4) < 0 \le \text{VP}(4)$, phương trình (4) vô nghiệm.

Vậy hệ phương trình đã cho có nghiệm duy nhất là $\begin{cases} x = 0 \\ y = 1. \end{cases}$ $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Nhiều bạn quên xét $x \neq 0$ khi nhân liên hợp. Tuyên dương 7 bạn ở Hà Nội, Đăk Lăk, Nghệ An, Hà Tĩnh, Vĩnh Phúc, Bắc Ninh, Cà Mau.

## Bài T8/439

*Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$; $R$ và $r$ lần lượt là bán kính của đường tròn ngoại tiếp và đường tròn nội tiếp tam giác $ABC$. Gọi $S$ là diện tích tam giác $ABC$. Chứng minh rằng*

$$\frac{R}{r} \ge \max\left\{\frac{1}{2}; \sqrt{\frac{ab^3 + bc^3 + ca^3}{4S^2}}; \sqrt{\frac{a^3b + b^3c + c^3a}{4S^2}}\right\}.$$

**Lời giải.** Với mọi số thực $x, y, z$ ta thấy $(x\overrightarrow{OA} + y\overrightarrow{OB} + z\overrightarrow{OC})^2 \ge 0$, suy ra

$$(x + y + z)^2 R^2 \ge yz \cdot a^2 + zx \cdot b^2 + xy \cdot c^2 \tag{1}$$

- Từ (1) cho $x = a; y = b; z = c$ và để ý đến $a + b + c = \dfrac{2S_{ABC}}{r}$ ta thu được $\dfrac{R}{r} \ge 2$ (2).
- Từ (1) cho $x = b; y = c; z = a$, ta được $(a + b + c)^2 R^2 \ge ab^3 + bc^3 + ca^3$ (3). Do $a + b + c = \dfrac{2S_{ABC}}{r}$ nên từ (3) ta có
  $$\frac{R}{r} \ge \sqrt{\frac{ab^3 + bc^3 + ca^3}{4S^2}} \tag{4}$$
- Từ (1) cho $x = c; y = a; z = b$ ta được
  $$\frac{R}{r} \ge \sqrt{\frac{a^3b + b^3c + c^3a}{4S^2}} \tag{5}$$

Từ (2), (4) và (5) suy ra

$$\frac{R}{r} \ge \max\left\{2; \sqrt{\frac{ab^3 + bc^3 + ca^3}{4S^2}}; \sqrt{\frac{a^3b + b^3c + c^3a}{4S^2}}\right\} \ge \max\left\{\frac{1}{2}; \sqrt{\frac{ab^3 + bc^3 + ca^3}{4S^2}}; \sqrt{\frac{a^3b + b^3c + c^3a}{4S^2}}\right\} \quad (\text{đpcm}). \;\blacksquare$$

*Nhận xét (Hồ Quang Vinh):* Vì $\dfrac{R}{r} \ge 2$ nên có thể thay $\dfrac{1}{2}$ bởi $2$. Tuyên dương hai bạn Trương Hoàng Duy (Đồng Tháp) và Đỗ Nguyễn Vĩnh Huy (TP Hồ Chí Minh).

## Bài T9/439

*Tìm tất cả các số nguyên dương lẻ $n$ sao cho $15^n + 1$ chia hết cho $n$.*

**Lời giải.** Với $n = 1$ thì hiển nhiên $15^n + 1$ chia hết cho $n$, nên $n = 1$ là một nghiệm của bài toán.

Xét $n > 1$ là nghiệm của bài toán. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$ và $k$ là số nguyên dương nhỏ nhất sao cho $15^k - 1$ chia hết cho $p$. Khi đó $15^{2n} - 1 = (15^n + 1)(15^n - 1)$ chia hết cho $n$ nên $15^{2n} - 1$ chia hết cho $p$. Nhận thấy $(15, p) = 1$ nên theo định lí nhỏ Fermat thì $15^{p-1} - 1$ chia hết cho $p$. Từ đó suy ra $k$ đồng thời là ước của $p - 1$ và $2n$. Vì $k$ là ước của $p - 1$ nên $k \le p - 1 < p$.

- Nếu $k$ lẻ thì $k$ là ước của $n$ và $k < p$ nên từ giả thiết $p$ là ước nguyên tố lẻ nhỏ nhất của $n$ suy ra $k = 1$. Do đó $p$ là ước của $15^k - 1 = 14$.
- Nếu $k$ chẵn thì $k = 2\ell$ với $\ell$ nguyên dương, khi đó $\ell < 2\ell = k < p$ và $k$ chia hết $2n$. Từ đó, $\ell < p$ và $\ell$ là ước của $n$ nên $\ell = 1$ và $k = 2$. Do đó $p$ là ước của $15^k - 1 = 14 \times 16$.

Vậy trong cả hai trường hợp, $p = 7$, tức $15^n + 1$ chia hết cho $7$, mâu thuẫn (do $15^n + 1 \equiv 2 \pmod{7}$).

Tóm lại số lẻ $n$ duy nhất thỏa mãn điều kiện $15^n + 1$ chia hết cho $n$ là $n = 1$. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương 19 bạn ở Bắc Giang, Bắc Ninh, Bình Định, Đăk Lăk, Đồng Tháp, Hà Tĩnh, Hưng Yên, Hoà Bình, Nam Định, Nghệ An, Phú Thọ, Phú Yên, Quảng Trị, Thái Bình, Thanh Hoá, Vĩnh Phúc có lời giải đúng.

## Bài T10/439

*Tìm tất cả các cặp hàm số $f: \mathbb{R} \to \mathbb{R}$; $g: \mathbb{R} \to \mathbb{R}$ sao cho với mọi $x, y \in \mathbb{R}$ ta có $f(x + g(y)) = xf(y) - yg(x) + g(x)$.*

**Lời giải.** Giả sử $f(x), g(x)$ là các hàm số thỏa mãn bài toán.

Cho $y = 1$ ta có $f(x + g(1)) = xf(1)$. Suy ra $f(x) = (x - g(1))f(1), \forall x \in \mathbb{R}$.

Cho $x = 1$ thì $f(1) = (1 - g(1))f(1) \Rightarrow g(1)f(1) = 0$. Có hai trường hợp xảy ra:

- *Trường hợp 1:* $f(1) = 0$. Khi đó $f(x) = (x - g(1))f(1) = 0, \forall x \in \mathbb{R}$. Do đó $-yg(x) + g(x) = 0, \forall x, y \in \mathbb{R}$. Cho $y = 0$ ta có $g(x) = 0, \forall x \in \mathbb{R}$. Thử lại thấy thỏa mãn.
- *Trường hợp 2:* $g(1) = 0$, $f(1) \neq 0$. Đặt $a = f(1)$. Ta có $f(x) = ax$. Do đó $a(x + g(y)) = x \cdot ay - yg(x) + g(x)$.
  Cho $x = 1$ ta nhận được $a(1 + g(y)) = ay \Rightarrow g(y) = y - 1$.
  Suy ra $a(x + y - 1) = x \cdot ay - y(x - 1) + (x - 1)$. Xét hệ số của $xy$ ta có $a = 1$.
  Như vậy $f(x) = x$, $g(x) = x - 1$. Đẳng thức trên với $a = 1$ xác nhận các hàm số này cũng thỏa mãn bài toán.

*Kết luận:* Có hai cặp các hàm số thỏa mãn bài toán:

$$\left[\begin{aligned} f(x) &= g(x) = 0, \quad \forall x \in \mathbb{R} \\ f(x) &= x,\; g(x) = x - 1, \quad \forall x \in \mathbb{R}. \end{aligned}\right. \;\blacksquare$$

*Nhận xét (Nguyễn Minh Đức):* Tuyên dương 9 bạn ở Phú Thọ, Nam Định, Thái Bình, Quảng Nam, Đăk Lăk, Kiên Giang, Bình Định, Long An, Đồng Tháp.

## Bài T11/439

*Có $n$ học sinh ($n \ge 2$) đứng thành hàng dọc. Cứ mỗi lần thầy giáo thổi còi thì có đúng hai học sinh đổi chỗ cho nhau. Hỏi sau một số lẻ lần thầy giáo thổi còi, ta có thể thấy tất cả các học sinh đều đứng trở lại đúng vị trí ban đầu của mình hay không?*

**Lời giải.** Đánh số từ $1$ đến $n$ cho các bạn học sinh trong hàng dọc lúc đầu. Kí hiệu $P_n$ là tập các hoán vị của $\{1, 2, \dots, n\}$.

Gọi $\Pi = (\Pi(1), \dots, \Pi(n))$ là một hoán vị của $\{1, 2, \dots, n\}$, cặp $(\Pi(i), \Pi(j))$ của $\Pi$ gọi là một *nghịch thế* của $\Pi$ nếu $i < j$ và $\Pi(i) > \Pi(j)$. Xét ánh xạ $f_i: P_n \to P_n$: $f_i(\Pi)$ thu được từ $\Pi$ bằng cách đổi chỗ hai vị trí kề nhau $(\Pi(i), \Pi(i + 1))$ và giữ nguyên các vị trí còn lại.

Cho $i, j \in \mathbb{N}^*$, $i < j \le n$. Xét ánh xạ $f_{i, j}: P_n \to P_n$:

$$f_{(i, j)} = f_i \circ f_{i+1} \circ \dots \circ f_{j-2} \circ f_{j-1} \circ f_{j-2} \circ \dots \circ f_{i+1} \circ f_i \tag{1}$$

là hợp thành của $2(j - i) - 1$ ánh xạ. Dễ thấy $f_{(i, j)}(\Pi)$ thu được từ $\Pi$ bằng cách đổi vị trí của $(\Pi(i), \Pi(j))$ và giữ nguyên các vị trí còn lại.

Gọi $T(\Pi)$ là số nghịch thế của hoán vị $\Pi$. Dễ thấy

$$T(f_i(\Pi)) = \begin{cases} T(\Pi) - 1 & \text{nếu } (\Pi(i), \Pi(i + 1)) \text{ là nghịch thế} \\ T(\Pi) + 1 & \text{nếu } (\Pi(i), \Pi(i + 1)) \text{ không là nghịch thế.} \end{cases}$$

Do vậy $T(f_i(\Pi)) \equiv T(\Pi) + 1 \pmod{2}$ (2). Từ (1) và (2) suy ra

$$T(f_{i, j}(\Pi)) \equiv T(\Pi) + 1 \pmod{2} \tag{3}$$

Giả sử $\Pi_k$ là thứ tự của $n$ học sinh sau lần thổi còi thứ $k$ của thầy giáo. Ta có $\Pi_k \in P_n$ và $\Pi_{k+1} = f_{(i, j)}(\Pi_k)$ với $1 \le i < j \le n$ nào đó. Theo (3) ta có $T(\Pi_{k+1}) \equiv T(\Pi_k) + 1 \pmod{2}$. Do đó $T(\Pi_k) \equiv T(\Pi_0) + k = k \pmod{2}$ (vì $T(\Pi_0) = 0$). Nếu $k$ lẻ thì $T(\Pi_k) \not\equiv 0 \pmod{2}$ do đó $\Pi_k \neq \Pi_0$. Vậy sau một số lẻ lần thổi còi, tất cả các học sinh không thể đứng trở lại đúng vị trí ban đầu của mình. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Có 4 bạn ở Nam Định, Bình Định, Thanh Hoá tham gia giải đúng nhưng lập luận chưa thật chặt chẽ.

## Bài T12/439

*Cho tam giác nhọn $ABC$ và đường cao $AH$ ($H \in BC$). Một điểm $P$ di chuyển trên đoạn $AH$. Các điểm $E, F$ lần lượt là hình chiếu của $P$ trên $AB, AC$.*

a) *Chứng minh bốn điểm $B, E, F, C$ cùng nằm trên một đường tròn.*
b) *Gọi $O'$ là tâm của đường tròn đi qua $B, E, F, C$. Chứng minh rằng $PO'$ luôn đi qua một điểm cố định khi $P$ di chuyển trên đoạn $AH$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-12-t12-439.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/439">
  <figcaption>Hình vẽ giải Bài T12/439</figcaption>
</figure>

a) Ta thấy các tứ giác $AEPF, BEPH, CFPH$ nội tiếp. Vì $BEPH, CFPH$ nội tiếp nên $\overline{AE} \cdot \overline{AB} = \overline{AP} \cdot \overline{AH} = \overline{AF} \cdot \overline{AC}$. Do đó bốn điểm $B, E, F, C$ cùng nằm trên một đường tròn.

b) Gọi $K$ là giao điểm của đường thẳng qua $B$ vuông góc với $BA$ và đường thẳng qua $C$ vuông góc với $CA$; $M, N$ theo thứ tự là trung điểm của $EB, FC$.

Vì $ME = MB; O'E = O'B; NF = NC; O'F = O'C$ nên $O'M \perp EB; O'N \perp FC$. Kết hợp với $PE \perp AB; KB \perp AB; PF \perp AC; KC \perp AC$, suy ra $O'M \parallel PE \parallel KB$; $O'N \parallel PF \parallel KC$.

Từ đó, chú ý rằng $\dfrac{\overline{ME}}{\overline{MB}} = -1 = \dfrac{\overline{NF}}{\overline{NC}}$, suy ra ba điểm $P, O', K$ thẳng hàng. Vậy $PO'$ luôn đi qua một điểm cố định (điểm $K$). $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương 10 bạn ở Hà Nội, Nam Định, Hà Nam, Bắc Ninh, Phú Thọ, Vĩnh Long, Đăk Lăk, Hưng Yên có lời giải tương đối tốt.

## Bài L1/439

*Một thanh đồng chất thiết diện đều có chiều dài $l$, có khối lượng riêng $\rho_0$, nổi thẳng đứng trong hai chất lỏng khác nhau không trộn lẫn, có khối lượng riêng $\rho_1$ và $\rho_2$ ($\rho_1 < \rho_0 < \rho_2$). Một phần thanh nằm trong chất lỏng có khối lượng riêng $\rho_1$, đầu trên của thanh ngang mặt thoáng của chất lỏng đó; phần còn lại nằm trong chất lỏng kia.*

a) *Tính công cần thực hiện để nhấn chìm thanh vào trong chất lỏng thứ hai ($\rho_2$).*
b) *Xác định chu kì dao động nhỏ của thanh theo phương thẳng đứng.*

**Lời giải.** a) Kí hiệu $h$ là chiều cao lớp chất lỏng có khối lượng riêng $\rho_1$. Điều kiện cân bằng của thanh:

$$\rho_0 g S l = \rho_1 g S h + \rho_2 g S (l - h) \tag{1}$$

$$\Rightarrow h = \frac{(\rho_2 - \rho_0)l}{\rho_2 - \rho_1} \tag{2}$$

Khi đầu trên của thanh dịch chuyển một đoạn $x$, lực cần nhấn thanh bằng:

$$F_x = \rho_1 g S(h - x) + \rho_2 g S(l - h + x) - \rho_0 g S l \tag{3}$$

Từ (1) và (3) ta được: $F_x = (\rho_2 - \rho_1)gSx$. Công để nhấn thanh chìm hoàn toàn vào chất lỏng $\rho_2$ là:

$$A = \int_0^h F_x\,\mathrm{d}x = \frac{(\rho_2 - \rho_0)^2}{2(\rho_2 - \rho_1)} g S l^2.$$

b) * Khi đầu trên của thanh ở dưới mặt thoáng một đoạn $x$, phương trình chuyển động của thanh là:

$$-\rho_1 g S(h - x) - \rho_2 g S(l - h + x) + \rho_0 g S l = m x'' \tag{4}$$

Kết hợp (1) và (4) ta được: $x'' = -\dfrac{\rho_2 - \rho_1}{\rho_0}\dfrac{g}{l}x$. Phương trình này chứng tỏ thanh dao động điều hòa với chu kì: $T_1 = 2\pi\sqrt{\dfrac{\rho_0 l}{(\rho_2 - \rho_1)g}}$.

* Khi đầu trên của thanh ở trên mặt thoáng một đoạn $x$, phương trình chuyển động của thanh là:

$$\rho_1 g S h + \rho_2 g S(l - h - x) - \rho_0 g S l = m x'' \tag{5}$$

Kết hợp (1) và (5) ta được: $x'' = -\dfrac{\rho_2}{\rho_0}\dfrac{g}{l}x$, chu kì tương ứng là $T_2 = 2\pi\sqrt{\dfrac{\rho_0 l}{\rho_2 g}}$.

Như vậy thanh sẽ dao động theo phương thẳng đứng với chu kì:

$$T = \frac{1}{2}(T_1 + T_2) = \pi\sqrt{\frac{l}{g}}\left[\sqrt{\frac{\rho_0}{\rho_2 - \rho_1}} + \sqrt{\frac{\rho_0}{\rho_2}}\right]. \;\blacksquare$$

*Nhận xét (Nguyễn Xuân Quang):* Bài toán chỉ đúng khi bỏ qua sự thay đổi mực chất lỏng trong bình (thể tích thanh rất nhỏ so với thể tích chất lỏng).

## Bài L2/439

*Treo bốn quả cầu nhỏ giống hệt nhau vào một điểm $O$ bằng bốn sợi dây mảnh, cách điện, có chiều dài $l$. Mỗi quả cầu có khối lượng $m$ và điện tích $q$. Khi cân bằng, bốn điện tích nằm tại bốn đỉnh của hình vuông $ABCD$ có cạnh dài $l$.*

a) *Tính lực điện do ba điện tích đặt tại $A, B, D$ tác dụng lên điện tích đặt tại $C$ theo $q, l$ và hằng số điện $k$.*
b) *Tính khối lượng $m$ của mỗi quả cầu theo $q, l$ và gia tốc trọng trường $g$. Áp dụng bằng số: $q = 3 \cdot 10^{-7}\text{ C}$; $l = 20\text{ cm}$; $g = 10\text{ m/s}^2$; $k = 9 \cdot 10^9\text{ Nm}^2/\text{C}^2$.*

**Lời giải.** a) Gọi $\vec{F}_A, \vec{F}_B, \vec{F}_D$ lần lượt là lực điện do các điện tích đặt tại vị trí $A, B, D$ tác dụng lên điện tích đặt tại $C$. Về độ lớn, ta có:

$$F_A = \frac{kq^2}{2l^2}; \qquad F_D = F_B = \frac{kq^2}{l^2}.$$

b) Lực tổng hợp tác dụng lên quả cầu đặt tại $C$ là: $\vec{F} = \vec{F}_A + \vec{F}_B + \vec{F}_D$ $(*)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-12-l2-439-a.svg' | relative_url }}" alt="Sơ đồ hợp lực điện tại C — Bài L2/439">
  <figcaption>Sơ đồ hợp lực điện tại $C$</figcaption>
</figure>

Do tính đối xứng nên lực tổng hợp $\vec{F}$ cùng phương với $AC$ và có chiều hướng từ $A$ tới $C$. Chiếu phương trình $(*)$ lên phương $AC$, ta thu được

$$F = F_A + F_D\cos 45^\circ + F_B\cos 45^\circ \Rightarrow F = \frac{kq^2}{2l^2} + 2\frac{kq^2}{l^2}\frac{\sqrt{2}}{2} = \frac{kq^2}{l^2}\left(\frac{1}{2} + \sqrt{2}\right).$$

Quả cầu đặt tại $C$ chịu tác dụng của ba lực: lực tổng hợp $\vec{F}$, trọng lực $\vec{P}$ và sức căng của dây $\vec{T}$. Điều kiện để quả cầu đặt tại $C$ cân bằng: $\vec{T} + \vec{F} + \vec{P} = \vec{0}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-12-l2-439-b.svg' | relative_url }}" alt="Sơ đồ cân bằng lực tại C — Bài L2/439">
  <figcaption>Sơ đồ cân bằng lực tại $C$</figcaption>
</figure>

Hợp lực của $\vec{F} + \vec{P}$ phải có phương theo dây treo $OC$. Do góc $\alpha = 45^\circ$ nên về độ lớn

$$P = F \Leftrightarrow mg = \frac{kq^2}{l^2}\left(\frac{1}{2} + \sqrt{2}\right) \Rightarrow m = \frac{kq^2}{gl^2}\left(\frac{1}{2} + \sqrt{2}\right).$$

Thay số, tính được $m \approx 3{,}876 \cdot 10^{-3}\text{ kg}$. $\blacksquare$

*Nhận xét (Đặng Thanh Hải):* Tuyên dương 6 bạn ở Vĩnh Long, Thanh Hoá, Yên Bái, Nghệ An, Vĩnh Phúc có lời giải đúng.
