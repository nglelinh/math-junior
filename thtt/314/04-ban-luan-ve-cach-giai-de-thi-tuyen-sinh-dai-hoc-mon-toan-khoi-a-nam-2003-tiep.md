---
layout: thtt_article
title: "Bàn luận về cách giải đề thi tuyển sinh đại học môn Toán khối A năm 2003 (Tiếp theo kì trước)"
slug: "04-ban-luan-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-nam-2003-tiep"
section: "Chuẩn bị thi vào đại học"
author: "Đặng Thanh Hải – Nguyễn Anh Dũng"
issue: 314
month: "08"
year: 2003
magazine_pages: "3–5, tiếp tr. 7"
pages: "3–5, tiếp tr. 7"
lang: vi
permalink: /thtt/314/04-ban-luan-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-nam-2003-tiep/
---

**Câu III.1.** *Cho hình lập phương $ABCD.A'B'C'D'$. Tính số đo của góc phẳng nhị diện $[B, A'C, D]$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/cau-iii-1-hinh-lap-phuong.svg' | relative_url }}" alt="Hình lập phương ABCD.A'B'C'D' — Câu III.1">
  <figcaption>Hình vẽ Câu III.1</figcaption>
</figure>

**Hướng dẫn giải.**

*Cách 1.* $BD \perp AC \Rightarrow BD \perp A'C$ (ĐL ba đường vuông góc). Tương tự $DC' \perp A'C$. Suy ra $A'C \perp \text{mp}(BDC')$. Gọi $H$ là giao điểm của $A'C$ với $\text{mp}(BDC')$ thì $A'C \perp BH$ và $A'C \perp DH$ nên góc phẳng nhị diện phải tìm là $\varphi = \widehat{BHD}$. Vì $CB = CD = CC'$ nên $HB = HD = HC' \Rightarrow H$ là tâm của $\triangle BDC'$ đều $\Rightarrow \widehat{BHD} = 120^\circ$.

*Cách 2.* Gọi $H$ là hình chiếu của $K$ trên $A'C$. Từ $A'C \perp KH$ và $BD \perp \text{mp}(AA'C)$ suy ra $A'C \perp \text{mp}(BHD)$ nên $CH \perp BH$ và $CH \perp DH \Rightarrow \varphi = \widehat{BHD}$.
- Tìm $\cos\varphi$ dựa vào các hệ thức: $BD^2 = BH^2 + DH^2 - 2BH \cdot DH \cdot \cos\varphi$, $BH \cdot A'C = A'B \cdot BC = A'D \cdot DC = DH \cdot A'C$; hoặc
- Tìm $\varphi$ từ $BD \perp \text{mp}(AA'C) \Rightarrow BD \perp HK$ rồi tính $\sin(\varphi/2) = \dfrac{KD}{HD} = \dfrac{(CD\sqrt{2})/2}{(CD\sqrt{2})/\sqrt{3}} = \dfrac{\sqrt{3}}{2}$.

**Câu III.2.** *Trong không gian với hệ tọa độ Đêcac vuông góc $Oxyz$ cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $A$ trùng với gốc của hệ tọa độ, $B(a; 0; 0)$, $D(0; a; 0)$, $A'(0; 0; b)$ ($a > 0, b > 0$), gọi $M$ là trung điểm của cạnh $CC'$.*
a) *Tính thể tích khối tứ diện $BDA'M$ theo $a$ và $b$.*
b) *Xác định tỉ số $\dfrac{a}{b}$ để hai mặt phẳng $(A'BD)$ và $(MBD)$ vuông góc với nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/cau-iii-2-hinh-hop-chu-nhat.svg' | relative_url }}" alt="Hình hộp chữ nhật ABCD.A'B'C'D' trong hệ tọa độ Oxyz — Câu III.2">
  <figcaption>Hình vẽ Câu III.2</figcaption>
</figure>

**Hướng dẫn giải.**

a) *Cách 1.* Đặt $S = S_{BDA'}$, $V = V_{ABCD.A'B'C'D'} = a^2 b$. Kí hiệu $h, h_1, h_2$ lần lượt là khoảng cách từ các điểm $M, C, C'$ đến $\text{mp}(BDA')$ thì $h = (h_1 + h_2)/2$. Từ đó:
$$V_{BDA'M} = \frac{1}{3}Sh = \frac{1}{2}\left(\frac{1}{3}Sh_1 + \frac{1}{3}Sh_2\right) = \frac{1}{2}(V_{BDA'C} + V_{BDA'C'}) \qquad (1)$$
Ta có $V_{BDA'C} = \dfrac{1}{3}AA' \cdot S_{BDC} = \dfrac{V}{6} = \dfrac{a^2 b}{6} \ (2)$,
$$V_{BDA'C'} = V - (V_{AA'BD} + V_{BB'A'C'} + V_{CC'BD} + V_{DD'A'C'}) = V - \frac{4V}{6} = \frac{V}{3} = \frac{a^2 b}{3} \qquad (3)$$
Thay $(2), (3)$ vào $(1)$ được $V_{BDA'M} = \dfrac{a^2 b}{4}$.

*Cách 2.* $M(a; a; b/2) \Rightarrow \overrightarrow{BM} = \left(0, a, \dfrac{b}{2}\right)$; $\overrightarrow{DM} = \left(a, 0, \dfrac{b}{2}\right)$; $\overrightarrow{A'M} = \left(a, a, -\dfrac{b}{2}\right)$.
Từ đó $\vec{u} = [\overrightarrow{BM}, \overrightarrow{DM}] = \left(\dfrac{ab}{2}, \dfrac{ab}{2}, -a^2\right) \Rightarrow V_{BDA'M} = \dfrac{1}{6}\left|[\overrightarrow{BM}, \overrightarrow{DM}] \cdot \overrightarrow{A'M}\right| = \dfrac{a^2 b}{4}$.

b) *Cách 1.* Gọi $N$ là trung điểm của $BD$ thì $A'N \perp BD$ (do $A'B = A'D = \sqrt{a^2 + b^2}$) và $MN \perp BD$ (do $MB = MD = \sqrt{a^2 + \dfrac{b^2}{4}}$). Suy ra $\widehat{MNA'}$ là góc phẳng nhị diện $[M, BD, A']$. Vậy $\text{mp}(A'BD) \perp \text{mp}(MBD) \iff \widehat{MNA'} = 90^\circ \iff MA'^2 = MN^2 + NA'^2 \iff MC'^2 + C'A'^2 = (MC^2 + CN^2) + (NA^2 + AA'^2) \iff a^2 = b^2 \iff \dfrac{a}{b} = 1$ (do $a > 0, b > 0$).

*Cách 2.* $\text{mp}(MBD)$ nhận $\vec{u} = [\overrightarrow{BM}, \overrightarrow{DM}] = \left(\dfrac{ab}{2}, \dfrac{ab}{2}, -a^2\right)$ làm vectơ pháp tuyến. $\text{mp}(A'BD)$ có phương trình đoạn chắn $\dfrac{x}{a} + \dfrac{y}{a} + \dfrac{z}{b} = 1$ nên nhận $\vec{v} = \left(\dfrac{1}{a}, \dfrac{1}{a}, \dfrac{1}{b}\right)$ làm vectơ pháp tuyến. Do đó $\text{mp}(A'BD) \perp \text{mp}(MBD) \iff \vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0 \iff a^2 = b^2 \iff a = b \iff \dfrac{a}{b} = 1$.

**Bài luyện tập 1.** Trong không gian với hệ tọa độ Đêcac vuông góc $Oxyz$ cho các điểm $A(a, 0, 0)$, $B(0, b, 0)$, $C(0, 0, c)$ ($a, b, c > 0$). Gọi $I$ là tâm mặt cầu ngoại tiếp tứ diện $OABC$.
1. Tính thể tích khối tứ diện $IABC$ và khoảng cách giữa hai đường thẳng $AB, IC$ theo $a, b, c$.
2. Mặt phẳng $(P)$ thay đổi cắt các đoạn $OA, OB, OC, OI$ lần lượt tại $A_1, B_1, C_1, I_1$. Hãy xác định tọa độ của $I_1$ sao cho $\dfrac{OA}{OA_1} + \dfrac{OB}{OB_1} + \dfrac{OC}{OC_1} = 2003$.

**Câu V.** *Cho $x, y, z$ là ba số dương và $x + y + z \le 1$. Chứng minh rằng*
$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82} \qquad (*)$$

**Hướng dẫn giải.**

*Nhận xét.* Giả thiết của đề bài gợi ý có thể sử dụng các bất đẳng thức (BĐT) sau (chỉ xét khi $x, y, z$ đều dương):
1. $x + y + z \le 1 \ (1)$
2. $(x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9 \Rightarrow \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \dfrac{9}{x + y + z} \ge 9 \ (2)$ (đẳng thức xảy ra khi $x = y = z$).
3. $xyz \le \left(\dfrac{x + y + z}{3}\right)^3 \le \dfrac{1}{3^3} \ (3)$
4. $(a^2 + b^2)(c^2 + d^2) \ge (ac + bd)^2 \ (4)$ (đẳng thức xảy ra khi $\dfrac{a}{c} = \dfrac{b}{d}$).
5. $\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} + \sqrt{a_3^2 + b_3^2} \ge \sqrt{(a_1 + a_2 + a_3)^2 + (b_1 + b_2 + b_3)^2} \ (5)$ (đẳng thức xảy ra khi $\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dfrac{a_3}{b_3}$).
   *Chứng minh:* (Cách 1) Trên mặt phẳng $Oxy$ xét $O(0, 0), M(a_1, b_1), N(a_1+a_2, b_1+b_2), P(a_1+a_2+a_3, b_1+b_2+b_3)$ và dùng $OM + MN + NP \ge OP$. (Cách 2) Bình phương hai vế và dùng $(4)$.
6. Đặt vế trái của $(*)$ là $S$ thì $(*) \iff S \ge \sqrt{82} \iff S^2 \ge 82$. Dấu bằng xảy ra tại $x = y = z = \dfrac{1}{3} \ (6)$.

**Hướng giải 1. Sử dụng BĐT Cô-si – Bu-nhi-a-cốp-xki**

*Cách 1a.* Sử dụng $(4)$ có:
$$\sqrt{82}\sqrt{x^2 + \frac{1}{x^2}} = \sqrt{(1 + 81)\left(x^2 + \frac{1}{x^2}\right)} \ge x + \frac{9}{x}.$$
Đẳng thức xảy ra khi $\dfrac{1}{\sqrt{81}} = x^2 \iff x = \dfrac{1}{3}$, thỏa mãn $(6)$. Tương tự với $y, z$, ta có:
$$\sqrt{82}\,S \ge (x + y + z) + 9\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \qquad (7)$$
Từ $(7)$ sử dụng $(2), (1)$ có:
$$\sqrt{82}\,S \ge 81(x + y + z) + 9\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 80(x + y + z) \ge 2 \cdot 9 \cdot 3\sqrt{(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)} - 80 \ge 162 - 80 = 82$$
hoặc:
$$\sqrt{82}\,S \ge x + y + z + \frac{81}{x + y + z} = (x + y + z) + \frac{1}{x + y + z} + \frac{80}{x + y + z} \ge 2 + 80 = 82.$$

*Cách 1b.* Sử dụng $(4)$ có:
$$\frac{\sqrt{82}}{3}\sqrt{x^2 + \frac{1}{x^2}} = \sqrt{\left(\frac{1}{9} + 9\right)\left(x^2 + \frac{1}{x^2}\right)} \ge \frac{x}{3} + \frac{3}{x} = \left(\frac{x}{3} + \frac{3}{81x}\right) + \frac{80}{27x} \ge \frac{2}{9} + \frac{80}{27x}.$$
Tương tự với $y, z$, ta được $\dfrac{\sqrt{82}}{3}S \ge \dfrac{2 \cdot 3}{9} + \dfrac{80}{27}\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge \dfrac{2}{3} + \dfrac{80 \cdot 9}{27} = \dfrac{82}{3} \Rightarrow S \ge \sqrt{82}$.

**Bài luyện tập 2.** Cho ba số dương $x, y, z$ thỏa mãn $x + y + z \le 1$. Chứng minh rằng với hai số thực không âm bất kì $\dfrac{a}{b} \le 81$ ta có:
$$\sqrt{ax^2 + \frac{b}{x^2}} + \sqrt{ay^2 + \frac{b}{y^2}} + \sqrt{az^2 + \frac{b}{z^2}} \ge \sqrt{a + 81b}.$$
Bạn hãy tổng quát hóa đối với $x_1 + x_2 + \dots + x_n \le 1$.

**Hướng giải 2. Sử dụng BĐT Cô-si cho nhiều số**

$$x^2 + \frac{1}{x^2} = x^2 + \underbrace{\frac{1}{81x^2} + \dots + \frac{1}{81x^2}}_{81 \text{ số hạng}} \ge 82 \sqrt[82]{\frac{x^2}{(81x^2)^{81}}} = \frac{82}{\sqrt[41]{9^{81} x^{80}}}.$$
Đẳng thức xảy ra khi $x^2 = \dfrac{1}{81x^2} \iff x = \dfrac{1}{3}$. Tương tự đối với $y, z$. Sử dụng BĐT Cô-si cho 3 số và $(3)$ có:
$$S \ge \frac{\sqrt{82}}{\sqrt[41]{3^{81}}}\left(\frac{1}{\sqrt[41]{x^{40}}} + \frac{1}{\sqrt[41]{y^{40}}} + \frac{1}{\sqrt[41]{z^{40}}}\right) \ge \frac{\sqrt{82}}{3\sqrt[41]{3^{40}}} \cdot \frac{3}{\sqrt[41]{(xyz)^{40}}} = \sqrt{82}.$$

**Bài luyện tập 3.** Cho 3 số dương $x, y, z$ thỏa mãn $x + y + z \le 1$. Chứng minh rằng với số tự nhiên $n > 1$ bất kì có:
a) $\sqrt[n]{x^2 + \dfrac{1}{x^2}} + \sqrt[n]{y^2 + \dfrac{1}{y^2}} + \sqrt[n]{z^2 + \dfrac{1}{z^2}} \ge \sqrt[n]{82 \cdot 3^{n-2}}$;
b) $\sqrt{x^n + \dfrac{1}{x^n}} + \sqrt{y^n + \dfrac{1}{y^n}} + \sqrt{z^n + \dfrac{1}{z^n}} \ge \sqrt{(9^n + 1)3^{2-n}}$.
Bạn hãy tổng quát hóa với $x_1 + x_2 + \dots + x_n \le 1$.

**Hướng giải 3.** Đặt $R = (x + y + z)^2 + \left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2$. Sử dụng BĐT $(5)$ có $S \ge \sqrt{R}$. Ta cần chứng minh $R \ge 82 \ (8)$ (đẳng thức xảy ra khi $x^2 = y^2 = z^2 \iff x = y = z \ (9)$).

*Cách 3a.* Sử dụng BĐT Cô-si cho 2 số và $(1), (2)$ có:
$$R = 81(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - 80(x + y + z)^2 \ge 18(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 80 \ge 162 - 80 = 82 \Rightarrow (8).$$

*Cách 3b.* Đặt $t = (x + y + z)^2$. Sử dụng $(1), (2)$ có $R \ge t + \dfrac{81}{t} = \left(t + \dfrac{1}{t}\right) + \dfrac{80}{t} \ge 2 + 80 = 82 \Rightarrow (8)$.

*Cách 3c.* Đặt $a = \dfrac{1}{x} - x$, $b = \dfrac{1}{y} - y$, $c = \dfrac{1}{z} - z$. Sử dụng $(1), (2)$ có $a + b + c \ge 8$. Dễ thấy $x^2 + \dfrac{1}{x^2} = a^2 + 2$. Tương tự với $y, z$. Sử dụng BĐT $(5)$ có:
$$S = \sqrt{a^2 + 2} + \sqrt{b^2 + 2} + \sqrt{c^2 + 2} \ge \sqrt{(a + b + c)^2 + (3\sqrt{2})^2} \ge \sqrt{8^2 + 18} = \sqrt{82}.$$
Các đẳng thức xảy ra khi $a = b = c = 8/3 \Rightarrow x = y = z = 1/3$.

**Bài luyện tập 4.** Tìm giá trị nhỏ nhất của $P = \sqrt{x_1^2 + y_1^2} + \sqrt{x_2^2 + y_2^2} + \sqrt{x_3^2 + y_3^2}$, trong đó các số thực dương $x_i, y_i$ thỏa mãn một trong các điều kiện sau:
a) $(x_1 + x_2 + x_3)(y_1 + y_2 + y_3) = 1$;
b) $x_1 + x_2 + x_3 + y_1 + y_2 + y_3 = 1$.

*Xin cảm ơn các bạn: Nguyễn Mạnh Hùng (ĐH Thủy Lợi, Hà Nội), Đào Mạnh Thắng (GV THPT Hùng Vương, Phú Thọ), Đoàn Văn Soạn (GV THPT DL Việt Yên, Bắc Giang), Nguyễn Công Chuẩn (K41A2 Toán ĐH Vinh, Nghệ An) đã gửi về nhiều cách giải bài BĐT và chúng tôi đã trình bày tổng hợp trong bài này.*
