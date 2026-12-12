---
layout: thtt_article
title: "Cuộc thi giải toán Kỉ niệm 45 năm Tạp chí Toán học và Tuổi trẻ (Giải các bài T9/THCS, T10/THCS, T9/THPT, T10/THPT)"
slug: "12-cuoc-thi-giai-toan-ki-niem-45-nam-thtt"
section: "Cuộc thi giải toán Kỉ niệm 45 năm THTT"
author: "Nguyễn Minh Đức, Nguyễn Minh Hà, Đặng Hùng Thắng, Nguyễn Đăng Phất"
issue: 389
month: "11"
year: 2009
magazine_pages: "24–27"
pages: "24–27"
lang: vi
permalink: /thtt/389/12-cuoc-thi-giai-toan-ki-niem-45-nam-thtt/
---

### Bài T9/THCS

*Giải phương trình*

$$\sqrt{x^2 + 9x - 1} + x\sqrt{11 - 3x} = 2x + 3.$$

**Lời giải** *(theo bạn Phạm Quốc Việt, 9A, THCS Nguyễn Tự Tân, Bỉm Sơn, Quảng Ngãi).*

Tập xác định của phương trình $\begin{cases} x^2 + 9x - 1 \ge 0 \\ 11 - 3x \ge 0. \end{cases}$

Đặt $a = \sqrt{x^2 + 9x - 1}$, $b = \sqrt{11 - 3x}$ ($a \ge 0, b \ge 0$).

Ta có $a + xb = 2x + 3 \Rightarrow a = 2x + 3 - xb \Rightarrow x^2 + 9x = a^2 + 1 = (2x + 3 - xb)^2 + 1. \qquad (1)$

Mặt khác

$$\begin{aligned}
(2x + 3 - xb)^2 + 1 - (x^2 + 9x) &= (4x^2 + 9 + x^2b^2 + 12x - 4x^2b - 6xb) + 1 - (x^2 + 9x) \\
&= x^2(b^2 - 4b + 3) + 3x(1 - 2b) + 10 \\
&= x^2(b - 1)(b - 3) + (11 - b^2)(1 - 2b) + 10 \qquad (\text{vì } 3x = 11 - b^2) \\
&= x^2(b - 1)(b - 3) + 2b^3 - b^2 - 22b + 21 \\
&= x^2(b - 1)(b - 3) + (b - 1)(2b^2 + b - 21) \\
&= x^2(b - 1)(b - 3) + (b - 1)(b - 3)(2b + 7) \\
&= (b - 1)(b - 3)(x^2 + 2b + 7). \qquad (2)
\end{aligned}$$

Chú ý $x^2 + 2b + 7 > 0$ do $b \ge 0$. Từ $(1), (2)$ có

$$\left[\begin{array}{l} b = 1 \\ b = 3 \end{array}\right. \Rightarrow \left[\begin{array}{l} 11 - 3x = 1 \\ 11 - 3x = 9 \end{array}\right. \Rightarrow \left[\begin{array}{l} x = \dfrac{10}{3} \\ x = \dfrac{2}{3}. \end{array}\right.$$

Thử lại:

- $x = \dfrac{10}{3}$ có $a = \sqrt{x^2 + 9x - 1} = \dfrac{19}{3} = 2x + 3 - xb$.
- $x = \dfrac{2}{3}$ có $a = \sqrt{x^2 + 9x - 1} = \dfrac{7}{3} = 2x + 3 - xb$.

Vậy phương trình đã cho có hai nghiệm $x = \dfrac{10}{3}$ và $x = \dfrac{2}{3}$. $\square$

*Nhận xét.* Ngoài cách giải trên còn cách giải khác: dùng kĩ thuật nhân liên hợp của căn thức hoặc bình phương đưa về phương trình bậc bốn. Ngoài bạn Việt, các bạn ở Vĩnh Phúc, Nghệ An, Quảng Trị, Bình Định cũng có lời giải tốt *(Nguyễn Minh Đức)*.

---

### Bài T10/THCS

*Các điểm $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$ của tam giác $ABC$ sao cho $BX = CY = AZ$. Chứng minh rằng, tam giác $XYZ$ đều khi và chỉ khi tam giác $ABC$ đều.*

**Lời giải.**

**Bổ đề 1.** *Nếu các tam giác $ABC$ và $A'B'C'$ thỏa mãn điều kiện $AB = A'B'$; $AC = A'C'$ và $BC \ge B'C'$ thì $\widehat{BAC} \ge \widehat{B'A'C'}$.* (Phép chứng minh Bổ đề 1 dành cho độc giả.)

**Bổ đề 2.** *Nếu các tam giác $ABC$ và $A'B'C'$ thỏa mãn điều kiện $AB = A'B' \ge AC = A'C'$ và $BC \ge B'C'$ thì $\widehat{ACB} \le \widehat{A'C'B'}$.*

*Chứng minh.* Có hai trường hợp xảy ra.

- *Trường hợp 1:* $BC = B'C'$. Khi đó $\triangle ABC = \triangle A'B'C'$ (c.c.c). Do đó $\widehat{ACB} = \widehat{A'C'B'}$.
- *Trường hợp 2:* $BC > B'C'$. Khi đó $\widehat{BAC} > \widehat{B'A'C'}$ (theo Bổ đề 1). Do đó, tồn tại điểm $C''$ nằm trong góc $\widehat{BAC}$ sao cho $\widehat{BAC''} = \widehat{B'A'C'}$ và $AC'' = A'C'$. Dễ thấy $\triangle ABC'' = \triangle A'B'C'$ (c.g.c) $(1)$. Vì $AB \ge AC$ nên trên đoạn $BC$ tồn tại điểm $C_1$ sao cho $AC_1 = AC$. Do đó có ba khả năng cần xem xét:
  - *Khả năng 1:* Tia $AC''$ trùng tia $AC_1$. Khi đó $C''$ trùng $C_1$ (vì $AC'' = A'C' = AC = AC_1$). Do đó $\widehat{ACB} = \widehat{AC_1B} = \widehat{AC''B} = \widehat{A'C'B'}$ (theo $(1)$). *(Chú ý: trên đoạn $BC$, $\widehat{ACB} < \widehat{AC_1B}$ nếu $C_1 \ne C$.)*
  - *Khả năng 2:* Tia $AC''$ nằm trong góc $\widehat{BAC_1}$ (h. 1). Gọi $C''x$ là tia đối của tia $C''C$. Ta có
    $$\widehat{ACB} = \widehat{ACC''} + \widehat{BCC''} < \widehat{AC''x} + \widehat{BC''x} = \widehat{AC''B} = \widehat{A'C'B'} \quad (\text{theo } (1)).$$
  - *Khả năng 3:* Tia $AC''$ nằm trong góc $\widehat{CAC_1}$ (h. 2). Vì $AC'' = AC = AC_1$ nên $C''$ nằm ngoài tam giác $ACC_1$ $(2)$. Do đó
    $$\widehat{ACB} = \widehat{AC_1C} \text{ (vì } AC = AC_1\text{)} < \widehat{AC_1C''} \text{ (theo } (2)\text{)} = \widehat{AC''C_1} \text{ (vì } AC_1 = AC = A'C' = AC''\text{)} < \widehat{AC''B} \text{ (theo } (2)\text{)} = \widehat{A'C'B'} \text{ (theo } (1)\text{)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-12-t10-thcs-h1.svg' | relative_url }}" alt="Hình 1 — Khả năng 2 trong chứng minh Bổ đề 2 Bài T10/THCS">
  <figcaption>Hình 1 — Tia $AC''$ nằm trong góc $\widehat{BAC_1}$.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-12-t10-thcs-h2.svg' | relative_url }}" alt="Hình 2 — Khả năng 3 trong chứng minh Bổ đề 2 Bài T10/THCS">
  <figcaption>Hình 2 — Tia $AC''$ nằm trong góc $\widehat{CAC_1}$.</figcaption>
</figure>

Tóm lại, ta luôn có $\widehat{ACB} \le \widehat{A'C'B'}$. Đẳng thức xảy ra khi và chỉ khi $BC = B'C'$.

**Trở lại việc giải bài toán.** Kí hiệu $A, B, C$ theo thứ tự chỉ số đo của các góc $\widehat{BAC}, \widehat{CBA}, \widehat{ACB}$ của tam giác $ABC$. Vì tam giác $XYZ$ đều nên $ZX = XY = YZ$. Có hai trường hợp xảy ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-12-t10-thcs-h34.svg' | relative_url }}" alt="Hình 3 và Hình 4 — Hai trường hợp của Bài T10/THCS">
  <figcaption>Hình 3 (Trường hợp 1: $ZX \ge BX$) và Hình 4 (Trường hợp 2: $ZX \le BX$).</figcaption>
</figure>

- *Trường hợp 1:* $ZX = XY = YZ \ge BX = CY = AZ$ (h. 3). Không mất tính tổng quát giả sử $A \ge B \ge C \quad (1)$. Khi đó $BC \ge CA \ge AB$. Từ đó, với chú ý rằng $BX = CY = AZ$, ta có $XC \ge YA \ge ZB$. Từ Bổ đề 2 có $C \le A \le B \quad (2)$. Từ $(1)$ và $(2)$ suy ra $A = B$. Vì $A = B$ nên $BC = CA \Rightarrow XC = YA$ (vì $BX = CY$) $\Rightarrow \triangle XCY = \triangle YAZ$ (c.c.c). Do đó $C = A$. Tóm lại, tam giác $ABC$ đều.
- *Trường hợp 2:* $ZX = XY = YZ \le BX = CY = AZ$ (h. 4). Không mất tính tổng quát giả sử $A \ge B \ge C \quad (3)$. Tương tự như trường hợp 1: $XC \ge YA \ge ZB$. Vậy, theo Bổ đề 2, suy ra $\widehat{YXC} \le \widehat{ZYA} \le \widehat{XZB}$. Từ đó, với chú ý rằng $\widehat{YXZ} = \widehat{ZYX} = \widehat{XZY} = 60^\circ$, ta có $\widehat{ZXB} \le \widehat{XYC} \le \widehat{YZA}$. Vậy theo Bổ đề 1, ta có $BZ \ge CX \ge AY$. Chú ý rằng $AZ = BX = CY$ suy ra $AB \ge BC \ge CA \Rightarrow C \ge A \ge B \quad (4)$. Từ $(3)$ và $(4)$ suy ra $A = B = C$. Đpcm. $\square$

*Nhận xét.* Đây là một bài toán khó, rất tiếc không bạn nào giải đúng bài toán này *(Nguyễn Minh Hà)*.

---

### Bài T9/THPT

*Với bộ các số thực $A = (a_1, a_2, \dots, a_n)$ ta gọi bộ các $2$-tổng của nó là bộ tất cả các số có dạng $a_i + a_j$ với $1 \le i < j \le n$ và kí hiệu là $A^{(2)}$. Với bộ số thực $A$, biết rằng $A^{(2)} = (2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 6, 6)$. Hãy tìm tổng bình phương các phần tử của $A$.*

**Lời giải** *(theo bạn Nguyễn Thế Nam Huy, 10A, THPT Yên Phong, Bắc Ninh).*

Số các phần tử của $A^{(2)}$ là $C_n^2 = \dfrac{n(n - 1)}{2}$. Vậy ta có $\dfrac{n(n - 1)}{2} = 15 \Rightarrow n = 6$.

Ta có $A = (a_1, a_2, a_3, a_4, a_5, a_6)$ và

$$\sum_{1 \le i < j \le 6} (a_i + a_j)^2 = \left(\sum_{i=1}^{6} a_i\right)^2 + 4\left(\sum_{i=1}^{6} a_i^2\right).$$

Vế trái là $2 \cdot 2^2 + 3 \cdot 3^2 + 5 \cdot 4^2 + 3 \cdot 5^2 + 2 \cdot 6^2 = 262$. Vậy

$$\left(\sum_{i=1}^{6} a_i\right)^2 + 4\left(\sum_{i=1}^{6} a_i^2\right) = 262. \qquad (1)$$

Lại có

$$\sum_{i=1}^{6} a_i = \frac{\sum_{1 \le i < j \le 6} (a_i + a_j)}{5} = \frac{2 \cdot 2 + 3 \cdot 3 + \dots + 3 \cdot 5 + 2 \cdot 6}{5} = \frac{60}{5} = 12. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra

$$\sum_{i=1}^{6} a_i^2 = \frac{262 - 12^2}{4} = \frac{59}{2} = 29{,}5. \quad \square$$

*Nhận xét.* Đặc biệt có một số bạn đã chỉ ra rằng tập $A$ đã cho là tập sau $A = \left\{\dfrac{1}{2}, \dfrac{3}{2}, \dfrac{3}{2}, \dfrac{5}{2}, \dfrac{5}{2}, \dfrac{7}{2}\right\}$ (và chỉ có duy nhất tập này). Một câu hỏi đặt ra là: *Có phải tương ứng $A \to A^{(2)}$ luôn luôn là một đơn ánh hay không?* Ngoài bạn Huy, các bạn ở Hà Nam, Thanh Hóa, Hải Dương, Thừa Thiên – Huế, Bến Tre, Phú Yên, Đồng Nai có lời giải tốt *(Đặng Hùng Thắng)*.

---

### Bài T10/THPT

*Giả sử $M$ là một điểm nằm trên đoạn thẳng $AB$ cho trước. Về một phía của đường thẳng $AB$ dựng ba nửa đường tròn có đường kính lần lượt là $AM, BM, AB$. Gọi $I$ và $r$ lần lượt là tâm và bán kính đường tròn nội tiếp tam giác cong $ABM$ (có cạnh cong là các nửa đường tròn vừa dựng). Chứng minh rằng khi $M$ chuyển động trên đoạn $AB$ thì quỹ tích của $I$ là một cung elip mà dây cung của nó đi qua một trong hai tiêu điểm của elip đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-12-t10-thpt-arbelos.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/THPT — Quỹ tích tâm đường tròn nội tiếp tam giác cong Arbelos">
  <figcaption>Bài T10/THPT — Quỹ tích tâm $I$ của đường tròn nội tiếp tam giác cong $ABM$ là cung elip $A\gamma B$.</figcaption>
</figure>

**Lời giải.** Gọi $O$ và $H$ lần lượt là trung điểm của $AB$ và hình chiếu vuông góc của $I$ trên $AB$. Chọn $O$ làm gốc của hệ trục tọa độ Descartes vuông góc $Oxy$, với trục hoành $x'Ox$ mà $B \in Ox$ và trục tung $y'Oy$ là trung trực của $AB$.

Đặt $\overline{AB} = 2c$, $\overline{AM} = 2r_1$, $\overline{MB} = 2r_2$ và $\overline{OH} = x$, $\overline{HI} = y$. Thế thì $\overline{O_1O_2} = r_1 + r_2 = c$, $\overline{OO_2} = r_1$, $\overline{O_1O} = r_2$ và $\overline{O_1H} = r_2 + x$, $\overline{O_2H} = -r_1 + x$.

Ngoài ra $c - OI = O_1I - r_1 = O_2I - r_2 \; (= r)$, và $I(x; y)$.

Từ các tam giác $OIH$, $O_1IH$ và $O_2IH$ vuông ở $H$ ta được hệ ba PT bậc hai với ba ẩn $x, y$ và $r$:

$$(r + r_1)^2 - (x + r_2)^2 = (c - r)^2 - x^2 = (r + r_2)^2 - (x - r_1)^2 = y^2 \quad (\text{trong đó } c = r_1 + r_2). \qquad (*)$$

Khai triển rồi rút gọn hệ hai PT đầu của hệ $(*)$ ta được hệ hai PT bậc nhất sau:

$$\begin{cases} (c + r_1)r = r_2 x + cr_2 \\ (c + r_2)r = -r_1 x + cr_1 \end{cases} \Leftrightarrow \begin{cases} r = \dfrac{1}{T}(cr_1r_2) = \dfrac{c(c^2 - t^2)}{t^2 + 3c^2} & (1) \\ x = \dfrac{1}{T}c^2(r_1 - r_2) = \dfrac{4c^2 t}{t^2 + 3c^2} & (2) \end{cases}$$

trong đó $T = r_1^2 + r_1r_2 + r_2^2 = \dfrac{1}{4}(t^2 + 3c^2)$ và $t = r_1 - r_2$.

Từ $(1), (2)$ và $(*)$ suy ra $y = 2r$, với $r = \dfrac{c(c^2 - t^2)}{t^2 + 3c^2} \; (3)$ và $t = \dfrac{2cx}{y + 2c} \; (4)$.

Đặt $x_0 = x$, $y_0 = y + \dfrac{2}{3}c$. Sau khi khử tham số $t$ từ $(2)$ và $(3)$, ta thu được PT

$$\frac{x_0^2}{a_0^2} + \frac{y_0^2}{b_0^2} = 1 \qquad (**)$$

trong đó $a_0 = \dfrac{2}{3}c\sqrt{3}$, $b_0 = \dfrac{2}{3}a_0\sqrt{3} = \dfrac{4}{3}c$; và

$$-c \le x \le c, \qquad 0 \le y \le \frac{2}{3}c. \qquad (5)$$

Với $(**)$ và ĐK $(5)$ ta thấy $\{I\}$ là cung elip $A\gamma B$ có dây cung là $AB$ (xem khi $M \equiv A$ hoặc $M \equiv B$ thì $A$ và $B$ là hai đường tròn "điểm" và khi đó $I \equiv A$ hoặc $B$) của elip $(\varepsilon)$ có PT $(**)$ với trục lớn (chứa $2$ tiêu điểm) nằm trên $y'Oy$.

Dễ thấy $x = c \Leftrightarrow y = 0$, $x = 0 \Leftrightarrow y = \dfrac{2}{3}c \Leftrightarrow M \equiv O \Leftrightarrow I \equiv I_0$, xác định bởi $\overline{OI_0} = h = \dfrac{2}{3}c \; (6)$.

Cuối cùng, ta thấy rằng elip $(\varepsilon)$ có tâm là điểm $\omega\left(0; -\dfrac{2}{3}c\right)$ và các tiêu điểm $F_1(0; 0)$, tức là $F_1 \equiv O$ và $F_2\left(0; -\dfrac{4}{3}c\right)$ với tiêu cự $F_1F_2 = 2c_0 = \dfrac{4}{3}c$. $\square$

*Nhận xét.* (1) Từ hệ thức $(1)$ có $\dfrac{1}{r} = \dfrac{1}{r_1} + \dfrac{1}{r_2} - \dfrac{1}{c}$ ($r_1 + r_2 = c$). (2) Một số bạn sử dụng định lí Stewart và phép nghịch đảo $N(A, p = \mathscr{P}_{A/(O_2)} = \overline{AB}\cdot\overline{AM})$ để thiết lập $y = 2r$. (3) Bạn Võ Văn Huy (10A1, THPT Lê Hồng Phong, Tây Hòa, Phú Yên) chứng minh trực tiếp $\dfrac{IO}{IH'} = \dfrac{1}{2}$ với đường chuẩn $\Delta \parallel AB$, $d(\Delta, (AB)) = AB$. (4) Bạn Đặng Cảnh Thiện (11A1, THPT chuyên Phan Bội Châu, Nghệ An) dùng phép nghịch đảo chỉ ra cách dựng điểm $I$ rất gọn: về phía nửa đường tròn $(O)$ đường kính $AB$, dựng hai hình vuông $ACDM$ và $BEFM$, gọi $K, L$ là trung điểm $EF, CD$ thì $I = AK \cap BL$. Ngoài hai bạn Huy và Thiện, các bạn ở Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hà Tĩnh, Thừa Thiên – Huế, Quảng Nam, Bến Tre xứng đáng được biểu dương *(Nguyễn Đăng Phất)*.

---

> **THÔNG BÁO:** Bắt đầu từ tháng 11 năm 2009, địa chỉ trang Web của Tạp chí Toán học và Tuổi trẻ có điều chỉnh như sau: `http://www.nxbgd.vn/toanhoctuoitre`. Xin thông báo tới các bạn đọc. — *THTT*
