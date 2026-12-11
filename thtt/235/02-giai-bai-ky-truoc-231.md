---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/231 – T10/231 và L1/231 – L2/231)"
slug: "02-giai-bai-ky-truoc-231"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 235
month: "01"
year: 1997
magazine_pages: "2–8"
pages: "2–8"
lang: vi
permalink: /thtt/235/02-giai-bai-ky-truoc-231/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 235">
</figure>

## Bài T1/231

Giải phương trình sau:
$$|x^2 + y^2 - 2xy + 3x - 2y - 1| + 4 = 2x - |x^2 - 3x + 2|.$$

**Lời giải** *(của nhiều bạn)*.
$$|x^2 + y^2 - 2xy + 3x - 2y - 1| + 4 = 2x - |x^2 - 3x + 2|$$
$$\Leftrightarrow |x^2 + y^2 - 2xy + 3x - 2y - 1| + |x^2 - 3x + 2| = 2(x - 2). \tag{1}$$

Vế trái không âm nên ta suy ra ngay $x \ge 2$ $(2)$.

Ta có:
$$\begin{aligned}
(1) &\Leftrightarrow |(x - y)^2 + 2(x - y) + 1 + x - 2| + |(x - 2)^2 + (x - 2)| = 2(x - 2) \\
    &\Leftrightarrow |(x - y + 1)^2 + x - 2| + |(x - 2)(x - 1)| = 2(x - 2). \tag{3}
\end{aligned}$$

Vì $x \ge 2$ nên:
$$\begin{aligned}
(3) &\Leftrightarrow (x - y + 1)^2 + x - 2 + (x - 2)(x - 1) = 2(x - 2) \\
    &\Leftrightarrow (x - y + 1)^2 + (x - 2)^2 = 0 \\
    &\Leftrightarrow \begin{cases} x - y + 1 = 0 \\ x - 2 = 0. \end{cases}
\end{aligned}$$

Từ đó ta có $x = 2$ và $y = 3$.

Thay giá trị này của $x$ và $y$ vào ta thấy phương trình được nghiệm đúng. Vậy nghiệm của phương trình là $x = 2$; $y = 3$.

**Nhận xét.** Hầu hết các lời giải gửi đến đều đúng. Rất đông bạn đọc ở nhiều tỉnh thành (Bắc Ninh, Vĩnh Phú, Tuyên Quang, Hà Tây, Hà Nội, Hải Phòng, Hải Hưng, Thái Bình, Nam Định, Hà Nam, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Đà Nẵng, Quảng Ngãi, Khánh Hòa, TP Hồ Chí Minh, Vĩnh Long, Đồng Nai, Trà Vinh, Minh Hải, Hòa Bình — tiêu biểu như Ngô Ngọc Dung, Hoàng Tùng, Đỗ Ngọc Đức, Vũ Phương Nhi, Vũ Nhật Linh, Tạ Quang Cương, Đoàn Phương, Trương Hữu Cát, Trần Ngọc Cường...) có lời giải tốt.

*Tô Nguyên*

## Bài T2/231

Cho $x^3 + y^3 + 3(x^2 + y^2) + 4(x + y) + 4 = 0$ và $xy > 0$. Tìm giá trị lớn nhất của biểu thức:
$$M = \frac{1}{x} + \frac{1}{y}.$$

**Lời giải.** Từ đầu bài suy ra:
$$(x + 1)^3 + (y + 1)^3 + (x + 1) + (y + 1) = 0.$$

Đặt $X = x + 1$, $Y = y + 1$ ta có:
$$X^3 + Y^3 + X + Y = 0 \Rightarrow (X + Y)(X^2 - XY + Y^2 + 1) = 0. \tag{1}$$

Vì $X^2 - XY + Y^2 + 1 > 0$ do đó từ $(1)$ suy ra:
$$X + Y = 0 \Leftrightarrow x + y = -2.$$

Khi đó:
$$M = \frac{1}{x} + \frac{1}{y} = \frac{x + y}{xy} = -\frac{2}{xy}.$$

Mà $xy \le \dfrac{(x + y)^2}{4} = \dfrac{(-2)^2}{4} = 1$. Do $xy > 0$ nên suy ra $\dfrac{1}{xy} \ge 1$. Vậy $\dfrac{2}{xy} \ge 2 \Rightarrow M = -\dfrac{2}{xy} \le -2$.

Vậy $\max M = -2$ khi $x = y = -1$.

**Nhận xét.** Bài này được rất đông các bạn tham gia giải. Có $2$ lời giải sai. Trong số các lời giải tốt có lời giải của các bạn: Lê Hồng Linh (9T Ninh Bình), Đỗ Anh Tuấn (9A Ngọc Thụy, Hà Nội), Hà Minh Thế (8B Vĩnh Phú), Hoàng Ngọc Dũng (8T Thanh Hóa), Vũ Phương Nhi (8H Trưng Vương, Hà Nội), Nguyễn Trọng Kiên (9T Trần Đăng Ninh, Nam Định), Ngô Hà Thạch (9A Nghệ An), Hoàng Thị Nguyệt (8T Hải Hưng), Trần Tất Đạt (9A Hà Nội), Dương Chí Vinh (9T Hà Tĩnh), Nguyễn Tùng (9T Hà Nội).

*Đặng Hùng Thắng*

## Bài T3/231

Chứng minh rằng nếu các số $a, b, c, \sqrt{a} + \sqrt{b} + \sqrt{c}$ là số hữu tỉ thì các số $\sqrt{a}, \sqrt{b}, \sqrt{c}$ cũng là số hữu tỉ.

**Lời giải** *(Dựa theo Nguyễn Đức Trung, 10A, ĐHSP Vinh)*. Do tổng, tích, thương của hai số hữu tỉ cũng đều là số hữu tỉ nên ta có:
$$(\sqrt{a} + \sqrt{b} + \sqrt{c})^2 \in \mathbb{Q}, \quad \text{hay } a + b + c + 2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \in \mathbb{Q} \Rightarrow \sqrt{ab} + \sqrt{bc} + \sqrt{ca} \in \mathbb{Q}.$$

Suy ra $b + \sqrt{ab} + \sqrt{bc} + \sqrt{ca} \in \mathbb{Q}$ hay $(\sqrt{a} + \sqrt{b})(\sqrt{b} + \sqrt{c}) \in \mathbb{Q}$. Một cách tương tự cũng có $(\sqrt{b} + \sqrt{c})(\sqrt{c} + \sqrt{a}) \in \mathbb{Q}$ và $(\sqrt{c} + \sqrt{a})(\sqrt{a} + \sqrt{b}) \in \mathbb{Q}$. Bằng cách nhân hai trong ba biểu thức hữu tỉ cuối cùng rồi chia cho biểu thức còn lại, ta có chẳng hạn $(\sqrt{b} + \sqrt{c})^2 \in \mathbb{Q}$ *(và từ tích $(\sqrt{a}+\sqrt{b})(\sqrt{b}+\sqrt{c})$ kết hợp $\sqrt{a}+\sqrt{b}+\sqrt{c} \in \mathbb{Q}$ dẫn tới $\sqrt{b} + \sqrt{c} \in \mathbb{Q}$ nếu dùng đẳng thức hữu tỉ hoặc nhận xét: nếu $\sqrt{a}+\sqrt{b}=0$ thì $\sqrt{c} \in \mathbb{Q}$ kéo theo $\sqrt{a}=\sqrt{b}=0 \in \mathbb{Q}$)*.

Theo trình bày của báo: suy ra $(\sqrt{b} + \sqrt{c})^2 \in \mathbb{Q}$ hay $b + c + 2\sqrt{bc} \in \mathbb{Q} \Rightarrow \sqrt{bc} \in \mathbb{Q}$. Một cách tương tự, ta cũng có $\sqrt{ca}, \sqrt{ab} \in \mathbb{Q}$. Từ đó, $a + \sqrt{ab} + \sqrt{bc} + \sqrt{ca} \in \mathbb{Q}$, hay $\sqrt{a}(\sqrt{a} + \sqrt{b} + \sqrt{c}) + \sqrt{bc} \in \mathbb{Q}$, suy ra $\sqrt{a} \in \mathbb{Q}$; tương tự, ta cũng có $\sqrt{b} \in \mathbb{Q}$, $\sqrt{c} \in \mathbb{Q}$. Suy ra đpcm.

**Nhận xét.** Trừ một vài bạn ngộ nhận rằng tổng của số vô tỉ với số vô tỉ phải là số vô tỉ ra thì các bạn đều giải đúng tuy trình bày còn chưa gọn. Các bạn có lời giải tốt tiêu biểu: Nguyễn Đức Trung (ĐHSP Vinh), Tạ Quang Cương (Hà Nội), Trần Đức Sơn (Quảng Bình), Đinh Thị Hòa (Hà Tĩnh), Nguyễn Hải Hà (Hà Tây), Tăng Mỹ Hảo (Vĩnh Long), Nguyễn Chiến Thắng (Hải Phòng), Mai Thu Thảo (Phú Thọ), Phan Long Yên Anh (Phú Yên), Vũ Nhật Linh (Hà Nội), Trần Tuấn Anh (Khánh Hòa), Trần Ngọc Cường (TP Hồ Chí Minh), Nguyễn Xuân Quý (Thanh Hóa), Hoàng Tùng (Bắc Ninh), Vũ Ngọc Hải (Thái Bình), Nguyễn Văn Khải (Quảng Ngãi), Hoàng Thế Hùng (Ninh Bình), Ngô Quốc Anh (Đắc Lắc).

*Đặng Viễn*

## Bài T4/231

Tam giác $ABC$ có $BC = 8\,\text{cm}$, đường cao $AH = 6\,\text{cm}$. Ở phía ngoài tam giác, dựng hai hình vuông $ABDE, ACFG$. Gọi $M$ là trung điểm đoạn nối tâm của hai hình vuông. Tính khoảng cách từ $M$ đến $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-02-t4-231.svg' | relative_url }}" alt="Hình vẽ bài T4/231 — Tam giác ABC dựng ngoài hai hình vuông ABDE và ACFG">
  <figcaption>Hình vẽ bài T4/231</figcaption>
</figure>

**Lời giải vắn tắt.** Gọi $I, K$ là tâm các hình vuông $ABDE, ACFG$, $P$ là trung điểm của $BC$, $Q$ là giao điểm của $AH$ và $EG$. Dễ thấy $Q$ là trung điểm của $EG$, $IPKQ$ là hình bình hành. Do đó trung điểm $M$ của $IK$ là trung điểm của $PQ$. Kẻ $MM' \perp BC$ ta có $MM' = \dfrac{QH}{2}$.

Lấy $N$ đối xứng với $A$ qua $Q$. Dễ dàng chứng minh được $\triangle GNA = \triangle ABC$ (c.g.c). Do đó $QA = \dfrac{NA}{2} = \dfrac{BC}{2} = 4\,(\text{cm})$.

$$QH = QA + AH = 10\,(\text{cm}). \quad \text{Vậy } MM' = 5\,\text{cm}.$$

**Nhận xét.**
1. Chứng minh trên vẫn đúng trong trường hợp $\widehat{B}$ hoặc $\widehat{C}$ là góc tù.
2. Rất đông bạn đọc ở nhiều tỉnh thành (Quảng Ninh, Hà Bắc, Vĩnh Phúc, Hải Dương, Hà Tây, Thái Bình, Hà Nội, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Đà Nẵng, Quảng Ngãi, Bình Định, Phú Yên, Khánh Hòa, Đắc Lắc, Đồng Nai, TP Hồ Chí Minh, Vĩnh Long, Trà Vinh, Minh Hải — tiêu biểu như Bùi Anh Đức, Hoàng Tùng, Nguyễn Thanh Tú, Nguyễn Phi Hùng, Tạ Quang Cương, Vũ Phương Nhi, Nguyễn Trọng Kiên, Đinh Cao Cường, Phạm Ngọc Huy, Phan Minh Trí...) giải tốt bài này.

*Vũ Kim Thủy*

## Bài T5/231

Trên đường tròn $(O)$, cho đường kính $AB$ và dây $CD$ ($C, D$ không trùng với $A, B$). Gọi $M$ là giao điểm của các tiếp tuyến tại $C, D$ của đường tròn $(O)$; $N$ là giao điểm của các dây cung $AC, BD$. Chứng minh rằng $MN$ vuông góc với $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-02-t5-231.svg' | relative_url }}" alt="Hình vẽ bài T5/231 — Đường tròn (O) đường kính AB, dây CD và giao điểm M, N, P">
  <figcaption>Hình vẽ bài T5/231</figcaption>
</figure>

**Lời giải.** Gọi $P$ là giao điểm của các đường thẳng $AD, BC$, ta có $N$ là trực tâm tam giác $PAB$ vì các góc $\widehat{ADB}, \widehat{ACB}$ vuông (nội tiếp chắn đường kính), bài toán trở thành chứng minh $M, N, P$ thẳng hàng.

Gọi $M'$ là trung điểm của $PM$ *(thực chất $M'$ là trung điểm của $PN$ để $\triangle M'PC$ cân tại $M'$, vì $\triangle PCN$ vuông tại $C$ — trong bản in gốc ghi nhầm là trung điểm của $PM$)*, tam giác $M'PC$ cân đỉnh $M'$ nên $\widehat{P_1} = \widehat{C_1}$. Do $OA = OC$ (cùng là bán kính của $(O)$) nên tam giác $OAC$ cân đỉnh $O$ và ta có $\widehat{A_1} = \widehat{C_3}$. Mà $\widehat{P_1} = \widehat{A_1}$ (cạnh tương ứng vuông góc), nên $\widehat{C_1} = \widehat{C_3}$.

Suy ra $\widehat{C_3} + \widehat{C_2} = \widehat{C_1} + \widehat{C_2} = 90^\circ$ hay $CM'$ là tiếp tuyến tại $C$ của $(O)$. Tương tự, ta cũng có $DM'$ là tiếp tuyến tại $D$ của $(O)$, suy ra $M' \equiv M$, và ta có đpcm.

**Nhận xét.** Có $113$ bài giải, nhìn chung đều giải đúng, tuy rằng không ít bạn vẽ hình không phù hợp do không nghiên cứu kĩ đề ra: "$N$ là giao điểm của các dây cung $AC, BD$", thậm chí có bạn còn cho rằng bài toán có quá nhiều trường hợp hình vẽ khác nhau (!). Các bạn có lời giải tốt tiêu biểu: Đào Minh Tuấn (Hà Tây), Hà Quang Chiến (Vĩnh Phú), Trần Quang Vinh (Nam Hà), Thới Ngọc Linh (Quảng Ngãi), Tạ Quốc Hưng (Đắc Lắc), Bùi Minh Khoa (Trà Vinh), Đào Mạnh Cường (Nghệ An), Tống Văn Huy (Thái Bình), Nguyễn Hoàng Chương (Bắc Thái), Nguyễn Lương Huy (Đà Nẵng), Lê Xuân Dũng (Thanh Hóa), Phạm Hải Trung (Hà Nội), Ngô Thanh Bình (Hòa Bình), Nguyễn Chí Linh (Minh Hải), Trần Trung Hiếu (Hải Phòng), Huyền Tôn Nữ Hoàng Lan (Thừa Thiên – Huế), Nguyễn Thị Thanh Nhã (Khánh Hòa), Nguyễn Hoàng Quân (Vĩnh Long), Bùi Duy Hiền (Hà Nội), Bùi Bá Hưng (Quảng Ninh), Trần Tuấn Anh (Khánh Hòa), Ngô Quốc Anh (Đắc Lắc).

*Đặng Viễn*

## Bài T6/231

Giả sử phương trình lượng giác sau có nghiệm $x_0$:
$$\sin^2 x + k\cos^2 x = \frac{1}{\sin^2 x} + \frac{1}{\cos^2 x} - 2.$$
Hãy tìm những giá trị thực có thể có của $k$.

**Lời giải** *(của đa số các bạn)*. Điều kiện có nghĩa:
$$\begin{cases} \sin x \ne 0 \\ \cos x \ne 0 \end{cases} \Leftrightarrow x \ne \frac{k\pi}{2}, \quad k \in \mathbb{Z}.$$

Biến đổi hai vế phương trình ta được:
$$\begin{aligned}
\cos^2 x (\tan^2 x + k) &= 1 + \cot^2 x + 1 + \tan^2 x - 2 \\
\Leftrightarrow \tan^2 x + k &= \frac{1}{\cos^2 x}(\tan^2 x + \cot^2 x) \\
\Leftrightarrow \tan^2 x + k &= (1 + \tan^2 x)(\tan^2 x + \cot^2 x) \\
\Leftrightarrow k &= \tan^4 x + \frac{1}{\tan^2 x} + 1.
\end{aligned}$$

Đặt $\tan^2 x = t$ ($t > 0$), thì:
$$k = t^2 + \frac{1}{t} + 1, \quad t \in (0, +\infty).$$
$$k' = 2t - \frac{1}{t^2}; \qquad k' = 0 \Leftrightarrow t = \frac{1}{\sqrt[3]{2}}.$$

Lập bảng biến thiên để xác định các giá trị có thể có của $k$:

| $t$ | $0$ | | $\dfrac{1}{\sqrt[3]{2}}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $k'$ | | $-$ | $0$ | $+$ | |
| $k$ | $+\infty$ | $\searrow$ | $k_{\min}$ | $\nearrow$ | $+\infty$ |

$$k_{\min} = 1 + \frac{3\sqrt[3]{2}}{2}.$$

**Kết luận:** $k \ge 1 + \dfrac{3\sqrt[3]{2}}{2}$.

**Nhận xét.**
1. Một số bạn đã thiết lập được hệ thức $k \ge 1 + \dfrac{3\sqrt[3]{2}}{2}$ bằng cách sử dụng bất đẳng thức. Tuy vậy, kết luận rằng các giá trị có thể có của $k$ là mọi giá trị thuộc $\left[1 + \dfrac{3\sqrt[3]{2}}{2}, +\infty\right)$ là không đúng *(nếu không chứng minh hàm liên tục nhận mọi giá trị trong nửa khoảng đó)*.
2. Rất nhiều bạn đọc ở các tỉnh thành (Thái Nguyên, Hà Bắc, Phú Thọ, Hà Nội, Hải Phòng, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Quảng Bình, Đak-Lak, Gia Lai, Lâm Đồng, Đà Nẵng, Quảng Ngãi, Đồng Nai, TP Hồ Chí Minh, Vĩnh Long, Trà Vinh, Minh Hải — tiêu biểu như Nguyễn Duy Phương, Nguyễn Ngọc Sơn, Phan Tuấn Sơn, Đoàn Mạnh Hà, Trần Công Cường, Lương Minh Anh, Phan Xuân Thành, Trần Nam Dũng, Lê Văn An, Phan Thanh Hải, Phan Anh Huy, Nguyễn Lê Lực...) có lời giải tốt.

*Nguyễn Văn Mậu*

## Bài T7/231

Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:
$$f((x + 1)f(y)) = y(f(x) + 1) \quad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** Thay $x = -1$ vào $(1)$ ta được:
$$f(0) = y(f(-1) + 1) \quad \forall y \in \mathbb{R} \Rightarrow f(0) = 0 \text{ và } f(-1) = -1.$$

Từ đó, thay $x = 0$ vào $(1)$ ta được:
$$f(f(y)) = y \quad \forall y \in \mathbb{R}. \tag{2}$$

Thay $x = -2$, $y = -1$ vào $(1)$ ta có: $f(1) = -(f(-2) + 1)$, hoặc xét $y = 1, x = 0$ kết hợp $f(f(1)) = 1$ và $x = -1$: ta suy ra hoặc $f(1) = -1$ hoặc $f(1) = 1$. Nếu $f(1) = -1$ thì $1 = f(f(1)) = f(-1) = -1$, vô lí. Vậy $f(1) = 1$.

Vì thế, thay $y = 1$ vào $(1)$ ta sẽ có: $f(x + 1) = f(x) + 1$ $\forall x \in \mathbb{R}$. Suy ra:
$$f(xy) = f(x \cdot f(f(y))) = f(y)(f(x - 1) + 1) = f(y)f(x) \quad \forall x, y \in \mathbb{R}. \tag{3}$$

Kết hợp với $(2)$ suy ra với $x \ge 0$ thì $f(x) = [f(\sqrt{x})]^2 \ge 0$ và $f(x) = 0 \Leftrightarrow x = 0$ $(4)$. Hơn thế, từ $(2)$, $(3)$ ta còn có: với $y \ne 0$ thì:
$$f(x + y) = f\!\left(\left(\frac{x}{y} + 1\right)y\right) = f\!\left(\left(\frac{x}{y} + 1\right)f(f(y))\right) = f(y)\left(f\!\left(\frac{x}{y}\right) + 1\right) = f(y)\cdot f\!\left(\frac{x}{y}\right) + f(y) = f(x) + f(y).$$

Kết hợp với $f(0) = 0$ ta được $f(x + y) = f(x) + f(y)$ $\forall x, y \in \mathbb{R}$. Từ đó, kết hợp với $(4)$, ta có với $x, y \in \mathbb{R}$ mà $x > y$ thì:
$$f(x) - f(y) = f(x - y) = [f(\sqrt{x - y})]^2 > 0 \Rightarrow f(x) \text{ là hàm đồng biến trên } \mathbb{R}.$$

Vì thế từ $(2)$ ta có:
- Nếu $\exists x_0 \in \mathbb{R}$ mà $f(x_0) > x_0$ thì $x_0 = f(f(x_0)) > f(x_0)$, mâu thuẫn.
- Nếu $\exists x_0 \in \mathbb{R}$ mà $f(x_0) < x_0$ thì $x_0 = f(f(x_0)) < f(x_0)$, mâu thuẫn.

Vậy $f(x) = x$ $\forall x \in \mathbb{R}$. Thử lại ta thấy hàm số vừa tìm được thỏa các yêu cầu của đề bài; và điều này chứng tỏ đó là hàm số duy nhất cần tìm.

**Nhận xét.**
1. Tất cả các bạn gửi lời giải tới Tòa soạn đều chỉ ra đúng kết quả của bài ra. Tuy nhiên, trong số này có tới $57\%$ số bạn cho lời giải sai vì không hiểu đúng các kiến thức cơ bản về hàm số.
2. Các bạn sau đây có lời giải đúng: Lê Quang Nẫm (11CT ĐHQG TP HCM), Phan Thanh Hải (12 TPTTH Chuyên Thăng Long – Đà Lạt), Phan Anh Huy (12A1 PTTH Lê Quý Đôn, Đà Nẵng), Trần Nam Dũng và Lê Văn An (11CT, 12CT PTTH Phan Bội Châu, Nghệ An), Lê Hoài Nam (11B1 PTTH Bỉm Sơn, Thanh Hóa) và Lê Duy Diễn (11T PTTH Lam Sơn, Thanh Hóa), Trần Công Cường (12A PTTH chuyên Thái Bình).
3. Nếu châm chước cho việc không thử lại hàm số tìm được thì các bạn Hồ Vũ Quốc Vương và Bùi Việt Phương (11A1 PTTH Lê Quý Đôn – Đà Nẵng) cũng được coi là có lời giải đúng.

*Nguyễn Khắc Minh*

## Bài T8/231

Cho $a, b$ là các số thực dương. Tìm giá trị nhỏ nhất của biểu thức:
$$A = \sum_{n=1}^{1995} (-1)^{n+1}\left(\frac{a^n}{b^n} + \frac{b^n}{a^n}\right).$$

**Lời giải** *(của bạn Lê Quang Nẫm, 11 Toán ĐHQG TP HCM)*. Trước hết ta chứng minh:
$$\frac{a^{k+1}}{b^{k+1}} + \frac{b^{k+1}}{a^{k+1}} \ge \frac{a^k}{b^k} + \frac{b^k}{a^k} \tag{*}$$
với mọi $k \in \mathbb{N}^*$.

Thật vậy bất đẳng thức $(*)$ tương đương với:
$$a^{2k+2} + b^{2k+2} \ge ab(a^{2k} + b^{2k}) \Leftrightarrow (a - b)(a^{2k+1} - b^{2k+1}) \ge 0.$$
Dễ thấy bất đẳng thức này đúng.

Sử dụng $(*)$ ta có:
$$A = \frac{a}{b} + \frac{b}{a} + \sum_{k=1}^{997}\left(\frac{a^{2k+1}}{b^{2k+1}} + \frac{b^{2k+1}}{a^{2k+1}} - \frac{a^{2k}}{b^{2k}} - \frac{b^{2k}}{a^{2k}}\right) \ge \frac{a}{b} + \frac{b}{a} \ge 2.$$

Với $a = b$ thì $A = 2$. Vậy $A_{\min} = 2$.

**Nhận xét.** Các bạn sau đây có lời giải tốt: Phan Thanh Thư (12T Đà Lạt), Lê Văn Phương (10T Thanh Hóa), Nguyễn Minh Phương (11A Hùng Vương, Phú Thọ), Lương Minh Anh (12G Nam Định), Trần Văn Nghĩa (10T Quảng Ngãi), Hồ Vũ Quốc Vương (11A QNĐN), Lê Hoài Nam (11B1 Thanh Hóa), Vũ Văn Quý (10A Hải Hưng), Trần Tuấn Anh (9 Lê Quý Đôn, Khánh Hòa), Trần Thế Anh (12T Quảng Trị), Nguyễn Ngọc Phúc (10 Quảng Ngãi). Có không ít lời giải sai. Một số lời giải còn dài, phức tạp không cần thiết.

*Đặng Hùng Thắng*

## Bài T9/231

Trong mặt phẳng cho đường thẳng $\Delta$ và hai điểm $A, B$ không thuộc $\Delta$. Tìm trên $\Delta$ một điểm $M$ sao cho:
$$|MA - MB| = m, \tag{1}$$
trong đó $m$ là một độ dài cho trước.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-02-t9-231.svg' | relative_url }}" alt="Hình vẽ bài T9/231 — Dựng điểm M trên đường thẳng Delta sao cho |MA - MB| = m">
  <figcaption>Hình vẽ bài T9/231</figcaption>
</figure>

**Lời giải.** Đây là một bài toán dựng hình, hình ở đây là một điểm.

**a) Phân tích.** Giả sử đã dựng được điểm $M$ trên đường thẳng $\Delta$ thỏa mãn điều kiện $(1)$ của bài toán và giả sử $MA > MB$, thế thì:
$$MA - MB = m \le AB. \tag{1'}$$

Lấy trên đoạn $[MA]$ điểm $T$ sao cho $MT = MB$ thế thì $AT = MA - MT = m$ $(2)$ và do đó: $(1') \Leftrightarrow (2)$.

Như vậy, muốn cho $(1')$ thỏa mãn, cần và đủ là $AB \ge m$ và đường tròn $(\omega)$ tâm $M$, đi qua $B$ phải tiếp xúc với đường tròn $(\alpha)$, tâm $A$, bán kính $m$. Nhưng đường tròn $(\omega)$ có tâm $M$ trên $(\Delta)$ và đi qua $B$ cũng là đường tròn đi qua hai điểm: điểm $B$ và điểm $C$, đối xứng của $B$ qua $(\Delta)$. Vậy bài toán đã cho đưa về bài toán sau đây: *Tìm tâm $M$ của đường tròn đi qua hai điểm $B$, $C = \text{Đ}_{\Delta}(B)$ và tiếp xúc với đường tròn $\alpha(A, m)$.*

**b) Cách dựng.**
- Trước hết dựng điểm $C = \text{Đ}_{\Delta}(B)$, rồi dựng đường tròn $(\alpha)$, tâm $A$ bán kính $m$.
- Sau đó, dựng một đường tròn bất kì đi qua $B$ và $C$ (lẽ dĩ nhiên, đường tròn này có tâm trên $(\Delta)$), cắt đường tròn $\alpha(A, m)$ ở hai điểm $D$ và $E$; rồi xác định giao điểm $P = (BC) \cap (DE)$.
- Từ $P$ dựng một tiếp tuyến $PT$ với đường tròn $(\alpha)$.
- Sau cùng, dựng giao điểm $M = (AT) \cap (\Delta)$.

**c) Chứng minh.** Dễ chứng minh được rằng nếu tất cả các phép dựng nêu ở trên đều thực hiện được thì $M$ là điểm thỏa mãn điều kiện của bài toán. Thật vậy, theo hệ thức lượng trong đường tròn, ta có:
$$\overline{PD}\cdot\overline{PE} = \overline{PT}^2 = \overline{PB}\cdot\overline{PC}.$$
Hệ thức sau cùng chứng tỏ rằng đường tròn $(BCT)$ tiếp xúc với đường thẳng $PT$ ở điểm $T$ và có tâm là $M$; và do đó $MA - MB = MA - MT = AT = m$.

**d) Biện luận.** Muốn cho bài toán có lời giải (và nếu có thì có $2$ hoặc $1$), cần và đủ là điểm $P$ phải ở ngoài hoặc nằm trên đường tròn $\alpha(A, m)$, nghĩa là $P$ không nằm trong đường tròn $\alpha(A, m)$, đồng thời cả hai điểm $B$ và $C$ đều phải nằm ngoài đường tròn $\alpha(A, m)$. Từ đó suy ra:

1. Nếu cả hai điểm $B$ và $C$ đều nằm ngoài đường tròn $\alpha(A, m)$ thì bài toán có $2$ lời giải; nói khác đi là: Bài toán có $2$ lời giải khi và chỉ khi $AB > m$ và $AC > m$.
2. Nếu một trong hai điểm $B$ hoặc $C$ nằm ngoài đường tròn $\alpha(A, m)$, và điểm kia nằm trên $(\alpha)$ thì bài toán có $1$ lời giải; nói khác đi là: Bài toán có $1$ lời giải khi và chỉ khi $AB > m$ và $AC = m$ hoặc $AB = m$ và $AC > m$.
3. Bài toán sẽ vô nghiệm nếu một trong hai điều kiện nêu trên không được thỏa mãn, nghĩa là nếu ít nhất một trong hai điểm $B$ hoặc $C$ nằm trong đường tròn $(\alpha)$, tâm $A$ bán kính $m$ (dù cho điểm kia nằm ở đâu đi nữa) thì bài toán sẽ không có lời giải.

**Nhận xét.**
1. Số bạn tham gia giải bài toán trên không nhiều, trong đó đa số các bạn sử dụng phương pháp tọa độ. Bài toán đưa về tìm giao điểm của đường thẳng $(\Delta)$ và hypebol $(\mathcal{H})$ có hai tiêu điểm là $A$ và $B$, tiêu cự $AB = 2c > m = 2a$ và bán trục thực $a = \dfrac{m}{2}$ ($a < c$). Nếu chọn hệ trục tọa độ Đề các vuông góc $Oxy$ sao cho gốc $O$ là trung điểm của đoạn $AB$, đường trung trực của $AB$ làm trục tung $y'Oy$ và trục hoành $x'Ox$ chứa hai điểm $A, B$ thì trong hệ tọa độ này, hypebol $(\mathcal{H})$ có phương trình $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ (trong đó $b^2 = c^2 - a^2$). Bài toán quy về giải và biện luận một hệ $2$ phương trình, một bậc hai và một bậc nhất:
   $$\text{(i)}\;\begin{cases} \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1 \\ \alpha x + \beta y + \gamma = 0 \end{cases} \quad \text{hoặc} \quad \text{(ii)}\;\begin{cases} \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1 \\ y = kx + l \quad (\text{nếu } \beta \ne 0). \end{cases}$$
2. Tuy nhiên, nhìn chung, dù sử dụng phương pháp tổng hợp hay phương pháp tọa độ, không có lời giải nào đạt được hoàn chỉnh phần biện luận của bài toán một cách cụ thể. Thậm chí, với phương pháp tọa độ, đối với hệ phương trình (ii) cũng chưa thấy lời giải nào biện luận được chi tiết và triệt để. Rất tiếc, nhiều bạn chỉ dừng lại ở chỗ nêu ra đường lối, phương pháp biện luận một cách chung chung mà không chỉ ra được một kết quả cụ thể nào dựa trên vị trí tương đối của hai điểm $A, B$ và đường thẳng $(\Delta)$ cũng như quan hệ giữa khoảng cách $AB = 2c$ và $m$ cho trước. Chính vì lẽ đó, không có lời giải nào đạt điểm tối đa của bài toán.
3. Cuối cùng, cần lưu ý rằng trong bài toán này vai trò hai điểm $A$ và $B$ là hoàn toàn bình đẳng, thể hiện trong phương pháp tổng hợp cũng như phương pháp tọa độ. Cũng cần nói thêm rằng, đối với bài toán này, nếu sử dụng phương pháp tọa độ thì phần biện luận sẽ gặp khó khăn nhiều hơn vì khó chỉ ra được vị trí tương đối của đường thẳng $\Delta$ đối với hypebol $(\mathcal{H})$ để bài toán có lời giải hoặc vô nghiệm!

*Nguyễn Đăng Phát*

## Bài T10/231

Gọi diện tích các mặt đối diện với các đỉnh $A, B, C$ và $D$ của một tứ diện $ABCD$ lần lượt là $S_a, S_b, S_c$ và $S_d$. Chứng minh hệ thức:
$$S_a \overrightarrow{IA} + S_b \overrightarrow{IB} + S_c \overrightarrow{IC} + S_d \overrightarrow{ID} = \vec{0}, \tag{*}$$
trong đó $I$ là tâm hình cầu nội tiếp tứ diện $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-02-t10-231.svg' | relative_url }}" alt="Hình vẽ bài T10/231 — Tứ diện ABCD và tâm mặt cầu nội tiếp I">
  <figcaption>Hình vẽ bài T10/231</figcaption>
</figure>

**Lời giải** *(Dựa theo Lê Triệu Phong, 11A1 trường Lê Quý Đôn, Đà Nẵng)*. Gọi $M, M'$; $N, N'$ và $P, P'$ lần lượt là giao điểm của các mặt phẳng $(DAI), (BCI)$; $(DBI), (CAI)$ và $(DCI), (ABI)$ với các cạnh đối diện tương ứng. Do $I$ nằm trong tứ diện nên các điểm này cũng nằm trong các cạnh của tứ diện. Vì $(DAM)$ là mặt phân giác của nhị diện cạnh $DA$, nên $d(M, DCA) = d(M, DAB)$, do đó ta được:
$$\frac{MB}{MC} = \frac{S(AMB)}{S(AMC)} = \frac{V(DAMD)}{V(DAMC)} = \frac{S(DAB)}{S(DCA)},$$
*(trong đó $V(DAMB)/V(DAMC) = S(DAB)/S(DCA)$)*, tức là:
$$\frac{MB}{MC} = \frac{S_c}{S_b}. \tag{**}$$

Lại vì $M \in [BC]$, nên $\dfrac{\overline{MB}}{\overline{MC}} = -\dfrac{S_c}{S_b}$, hay là:
$$S_b \overrightarrow{MB} + S_c \overrightarrow{MC} = \vec{0}.$$

Từ đó (bằng cách thay $\overrightarrow{MB} = \overrightarrow{IB} - \overrightarrow{IM}$, $\overrightarrow{MC} = \overrightarrow{IC} - \overrightarrow{IM}$) suy ra:
$$S_b \overrightarrow{IB} + S_c \overrightarrow{IC} = (S_b + S_c)\overrightarrow{IM}. \tag{1}$$

Chứng minh tương tự, ta được:
$$S_d \overrightarrow{ID} + S_a \overrightarrow{IA} = (S_d + S_a)\overrightarrow{IM'}. \tag{2}$$

Để ý rằng $I \in (MM') = (DAM) \cap (BCM')$ nên $\overrightarrow{IM} \parallel \overrightarrow{IM'} \parallel MM'$; bởi vậy, nếu đặt $\vec{v} = S_a\overrightarrow{IA} + S_b\overrightarrow{IB} + S_c\overrightarrow{IC} + S_d\overrightarrow{ID}$, thì từ $(1)$ và $(2)$ ta được:
$$\vec{v} = (S_b + S_c)\overrightarrow{IM} + (S_d + S_a)\overrightarrow{IM'} \parallel MM'.$$

Chứng minh tương tự, $\vec{v} \parallel NN'$ và $\vec{v} \parallel PP'$. Nhưng $MM', NN'$ và $PP'$ không đồng phẳng, lại càng không thể cùng phương, và như vậy, $\vec{v}$ có phương không xác định, nên $\vec{v} = \vec{0}$ (đpcm).

**Nhận xét.**
1. Có nhiều cách chứng minh hệ thức véctơ $(*)$; tuy nhiên, cách giải nào cũng đều phải chứng minh hệ thức $(**)$, tức là chứng minh tính chất hình học sau đây: *Mặt phân giác của một nhị diện nào đó của một tứ diện thì chia cạnh đối diện thành hai đoạn tỉ lệ với diện tích các mặt kề với hai đoạn đó* (tương tự như tính chất đường phân giác của một tam giác trong hình học phẳng). Cách giải trên đây của bạn Phong là đơn giản nhất và độc đáo hơn cả chính vì lẽ ngoài việc chứng minh hệ thức $(**)$, bạn Phong đã chỉ sử dụng một tính chất đặc trưng của véctơ không: véctơ $\vec{0}$ là véctơ có phương không xác định.
2. Một số bạn không chứng minh hệ thức $(**)$, nhưng sử dụng một hệ thức véctơ đã biết trong hình học phẳng và sử dụng phương pháp diện tích, thể tích cũng đi đến kết quả khá nhanh chóng. Chẳng hạn, bạn *Mai Thanh Dũng* (lớp 11T, trường Nguyễn Du, Buôn Mê Thuột) đưa ra lời giải sau đây:

   Gọi $K$ là giao điểm của đường thẳng $DI$ với mặt phẳng $(ABC)$, thế thì $K$ nằm trong tam giác $ABC$ (do $I$ nằm trong tứ diện $ABCD$) và ta có hệ thức véctơ:
   $$S(KBC)\overrightarrow{KA} + S(KCA)\overrightarrow{KB} + S(KAB)\overrightarrow{KC} = \vec{0}. \tag{i}$$

   Mặt khác, ta có (vì $I \in [KD]$):
   $$\frac{V(KBCD)}{V(IBCD)} = \frac{KD}{ID} = \frac{V(KCAD)}{V(ICAD)}, \quad \text{suy ra } \frac{V(ICDA)}{V(IBCD)} = \frac{V(KCDA)}{V(KBCD)}. \tag{ii}$$

   Lại có $\dfrac{S(KCA)}{S(KBC)} = \dfrac{V(DKCA)}{V(DKBC)}$; do đó, theo (ii) được:
   $$\frac{S(KCA)}{S(KBC)} = \frac{V(ICDA)}{V(IBCD)}. \tag{iii}$$

   Từ (iii) và chứng minh hệ thức tương tự như (iii), ta được:
   $$\frac{S(KBC)}{V(IDBC)} = \frac{S(KCA)}{V(IDCA)} = \frac{S(KAB)}{V(IDAB)}. \tag{iv}$$

   Đối chiếu (i) và (iv) thì được:
   $$V(IBCD)\overrightarrow{KA} + V(ICDA)\overrightarrow{KB} + V(IDAB)\overrightarrow{KC} = \vec{0}. \tag{i'}$$

   Từ đó (bằng cách thay $\overrightarrow{KA} = \overrightarrow{IA} - \overrightarrow{IK}$, v.v... vào (i')), thu được:
   $$V(IBCD)\overrightarrow{IA} + V(ICDA)\overrightarrow{IB} + V(IDAB)\overrightarrow{IC} = [V(IBCD) + V(ICDA) + V(IDAB)]\overrightarrow{IK} = [V(ABCD) - V(IBCA)]\overrightarrow{IK}. \tag{v}$$

   Thế nhưng, lại có:
   $$\frac{KD}{KI} = \frac{V(ABCD)}{V(ABCI)}, \quad \text{hay là } 1 + \frac{ID}{KI} = \frac{V(ABCD) - V(IABC)}{V(IABC)} + 1;$$
   từ đó suy ra:
   $$[V(ABCD) - V(IABC)]\overrightarrow{KI} = V(IABC)\overrightarrow{ID}. \tag{vi}$$

   Từ (v) và (vi) ta được hệ thức sau đây:
   $$V(IBCD)\overrightarrow{IA} + V(ICDA)\overrightarrow{IB} + V(IDAB)\overrightarrow{IC} + V(IABC)\overrightarrow{ID} = \vec{0}. \tag{*'}$$

   Để ý rằng $V(IBCD) : V(ICDA) : V(IDAB) : V(IABC) = S_a : S_b : S_c : S_d$, ta được hệ thức $(*)$ cần tìm.
3. Các bạn khác đều giải đúng, nhưng hầu hết đều phải vẽ thêm đường phụ hoặc lời giải quá rườm rà.

*Nguyễn Đăng Phát*

## Bài L1/231

Trong mạch vẽ bên có $2$ vôn kế cùng điện trở $R_v$, $R_1 = r$, $R_2 = R_3 = 10\,\Omega$, đèn báo $R_4$ mới tiêu thụ $\dfrac{1}{4}$ công suất định mức.

a) Tính $r, R_v, R_4$, biết rằng muốn đèn sáng bình thường thì phải bỏ bớt đi $2$ trong các điện trở, khi đó số chỉ của $V_1$ không thay đổi và bằng $5$ lần số chỉ của $V_2$.  
b) Cho biết công suất định mức của đèn là $8\,\text{W}$, tính $E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-02-l1-231.svg' | relative_url }}" alt="Hình vẽ bài L1/231 — Sơ đồ mạch điện với hai vôn kế V1, V2 và đèn báo R4">
  <figcaption>Hình vẽ bài L1/231</figcaption>
</figure>

**Hướng dẫn giải.** Trong mỗi trường hợp, vẽ lại mạch điện, và chú ý rằng vôn kế là một điện trở ($R_v$) và số chỉ vôn kế bằng $U_v = I_v R_v$, với $I_v$ là dòng điện chạy qua vôn kế.

**a)** Muốn cho đèn sáng bình thường (sáng lên so với trước), dòng qua đèn phải tăng lên, suy ra phải bỏ $R_2$; nhưng nếu chỉ bỏ $R_2$ thì điện trở toàn mạch tăng và dòng qua $V_1$ giảm, do đó muốn dòng qua $V_1$ không thay đổi (số chỉ $V_1$ không thay đổi) phải bỏ thêm $R_1$.

Bỏ bớt $R_1$ và $R_2$, vẽ lại mạch. Theo đề bài:
$$I = I_{v1} = 5I_{v2} \Rightarrow I_3 = I - \frac{I}{5} = \frac{4I}{5} = 4I_{v2} \Rightarrow R_v = 4R_3 = 40\,\Omega.$$

Đèn sáng bình thường, nghĩa là công suất đã tăng $4$ lần, dòng qua đèn tăng $2$ lần; do đó khi có $R_2$ dòng chính đã rẽ qua $R_2$ mất $I/2$ (để dòng qua $V_1$ không đổi), suy ra:
$$R_4 + R_{3v2} = R_2 \Rightarrow R_4 = R_2 - R_{3v2} = 10 - 8 = 2\,\Omega.$$

Khi chưa bỏ $R_1, R_2$, điện trở toàn mạch là:
$$R_{\text{tm}} = R_{v1} + \frac{R_2}{2} + 2r = 45 + 2r.$$

Khi đã bỏ $R_1, R_2$:
$$R'_{\text{tm}} = R_{v1} + R_4 + R_{3v2} + r = 50 + r.$$

Muốn $I$ như cũ: $R'_{\text{tm}} = R_{\text{tm}} \Rightarrow r = 5\,\Omega$.

**b)** Khi đã bỏ $R_1, R_2$:
$$I = \sqrt{\frac{P_4}{R_4}} = 2\,\text{A}.$$
Biết $R_{\text{tm}} = 50 + r = 55\,\Omega$, suy ra $E = I R_{\text{tm}} = 100\,\text{V}$ *(chú thích: $2 \times 55 = 110\,\text{V}$; bản in gốc ghi $100\,\text{V}$)*.

**Nhận xét.** Các em có lời giải đúng và gọn: Nguyễn Thành Hưng (11 Lí, chuyên Lê Khiết, Quảng Ngãi), Phạm Vũ Hoài (11 Lí PTTH Lê Hồng Phong, Nam Định), Lê Đức Dũng (11 CL, PTNK Đồng Hới, Quảng Bình), Nguyễn Thanh Hà (11A, chuyên Phan Ngọc Hiển, Minh Hải), Hồ Linh Phi (11 CL, Phan Bội Châu, Nghệ An), Nguyễn Xuân Nghĩa (11L, PTNK Hải Dương), Phan Văn Tập (10C1, PTTH Vĩnh Bảo, Hải Phòng).

*Mai Anh*

## Bài L2/231

Một con lắc đơn có chiều dài dây treo là $l = \dfrac{g}{10}\,(\text{m})$ được treo vào buồng thang máy đứng yên. Gia tốc trọng lực là $g\,(\text{m/s}^2)$. Kéo lệch con lắc ra khỏi vị trí cân bằng một góc $\alpha_0$ rồi thả cho dao động không vận tốc ban đầu. Khi con lắc vừa đến vị trí cân bằng $B$ thì cho thang máy rơi tự do.

1. Với $\alpha_0 = 4^\circ$ *(bản in gốc ghi $\alpha_0 = \alpha^\circ$, tính số ứng với $\alpha_0 = 4^\circ \approx 0{,}07\,\text{rad}$)*, hãy tính thời gian để con lắc đi từ $A \to C$ (xem hình).
2. Chứng tỏ rằng với $\alpha_0$ có độ lớn thích hợp thì khi con lắc chuyển động từ $A \to C$ sẽ có một vị trí mà vận tốc của con lắc đối với đất bằng không. Tính $\alpha_0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-02-l2-231.svg' | relative_url }}" alt="Hình vẽ bài L2/231 — Con lắc đơn trong buồng thang máy">
  <figcaption>Hình vẽ bài L2/231</figcaption>
</figure>

**Hướng dẫn giải.**
1. Khi thang máy đứng yên:
   $$t_{AB} = \frac{T}{4} = \frac{1}{4}\cdot 2\pi\sqrt{\frac{l}{g}} \approx 0{,}5\,\text{s}.$$
   Áp dụng định luật bảo toàn cơ năng: $v_B = \sqrt{2gl(1 - \cos\alpha_0)}$. Khi thang máy rơi tự do, nó chịu tác dụng của trọng lực ($m\vec{g}$), lực căng $\vec{T}$, lực quán tính ($-m\vec{g}$), nên hợp lực là $\vec{T}$ và con lắc chuyển động tròn đều (lực hướng tâm). Do đó $t_{BC} = \dfrac{\widehat{BC}}{v}$ với $\widehat{BC} = \dfrac{\pi l}{2}$, $v = v_B$. Vì $\alpha_0$ là góc nhỏ:
   $$t_{BC} = \frac{\pi l}{2\sqrt{2gl(1 - \cos\alpha_0)}} \approx \frac{\pi l}{2\sqrt{gl\alpha_0^2}} \approx 14{,}23\,\text{s}.$$
   Vậy $t_{AC} = t_{AB} + t_{BC} = 14{,}73\,\text{s}$.

2. Vận tốc con lắc đối với đất $\vec{v} = \vec{v}_1 + \vec{v}_2$, với $\vec{v}_1$ là vận tốc con lắc đối với thang máy (có phương tiếp tuyến với quỹ đạo), $\vec{v}_2$ là vận tốc của thang máy đối với đất (hướng thẳng đứng xuống dưới). Muốn $\vec{v} = \vec{0}$ thì $\vec{v}_1 = -\vec{v}_2$ (xảy ra khi con lắc đến $C$) và $v_1 = v_2$, với $v_1 = v_B = \sqrt{2gl(1 - \cos\alpha_0)}$ và $v_2 = g t_{BC} = \dfrac{\pi l g}{2\sqrt{2gl(1 - \cos\alpha_0)}}$. Suy ra:
   $$\cos\alpha_0 = 1 - \frac{\pi}{4} \approx 0{,}215.$$
   Vậy với $\alpha_0 = \arccos 0{,}215$ thì khi con lắc tới $C$ vận tốc của nó đối với đất bằng không.

**Nhận xét.** Các em có lời giải đúng: Hán Văn Thắng (12A6 THCB Đào Duy Từ, Thanh Hóa), Lê Viết Đức (12L PTTHNK Đồng Hới, Quảng Bình), Mai Anh Tuấn (11A2 PTTH Lê Quý Đôn, Đà Nẵng), Nguyễn Quang Tường (12B PTTHNK Ngô Sĩ Liên, Hà Bắc), Nguyễn Văn Thuần (12CL chuyên Phan Bội Châu, Vinh, Nghệ An), Tô Thị Đua (10A1 PTTH Đông Thụy Anh, Thái Thụy, Thái Bình), Đào Ngọc Luân (12A02 PT Dân lập Lương Thế Vinh, Hà Nội).

*Mai Anh*
