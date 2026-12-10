---
layout: thtt_article
title: "Giải các bài kì trước (T1/205 – T10/205, L1/205 – L2/205)"
slug: "03-giai-bai-ki-truoc-205"
section: "Giải bài kì trước"
issue: 209
month: 11
year: 1994
magazine_pages: "3–8"
lang: vi
permalink: /thtt/209/03-giai-bai-ki-truoc-205/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/photos/giai-bai-ki-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kì trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kì trước (THTT Số 209, tr. 3)</figcaption>
</figure>

## Bài T1/205

**Đề bài.** Tìm năm số khác nhau trong dãy tính sau đây:

$$(** + ** + **) : ** = **$$

Biết rằng:
a) Trong ba số hạng trong ngoặc thì có một số hạng là BSCNN của hai số hạng kia.
b) Số chia là số nguyên tố và là ƯSCLN của hai số nói trên.

**Lời giải (tóm tắt).** Đặt số chia là $p$ ($p$ là số nguyên tố, $11 \le p < 100$). Suy ra ba số hạng trong ngoặc sẽ là $pmn, pm, pn$ (với $(m, n) = 1$).

Mặt khác do các số phải tìm là khác nhau nên $mn \ge 6$. Từ đó ta có $p < \dfrac{100}{6} < 17 \Rightarrow p = 11$ hoặc $13$.

Ta có thương của phép tính đã cho luôn là $m + n + mn$. Xét hai trường hợp:

1. $p = 11$. Ta có $6 \le mn < 10 \Rightarrow mn = 6$ và do đó $m + n + mn = 11$. Không thỏa mãn do $p \ne m + n + mn$.
2. $p = 13$. Ta có $6 \le mn < 8 \Rightarrow mn = 6$ và $m + n + mn = 11$.

Vậy năm số phải tìm là: $78, 39, 26, 13, 11$. Ta được dãy tính như sau:

$$(78 + 39 + 26) : 13 = 11.$$

**Nhận xét:**
1. Các bạn đã giải tốt bài này: *Phạm Văn Dũng* (9T NK Nga Sơn, Thanh Hóa), *Cao Trần Kiên*, *Nguyễn Anh Hoàn* (8H Trưng Vương, Hà Nội), *Vũ Bách Khoa* (8M Mari Quyri, Hà Nội), *Nguyễn Thanh Bình* (9CT Chuyên Thanh Sơn, Vĩnh Phú), *Vũ Thị Hồng* (tổ 12A khu I Vàng Danh, Uông Bí, Quảng Ninh), *Nguyễn Đăng Minh* (9NK Thuận Thành, Hà Bắc), *Lê Quang Nắm* (8T Chuyên Đức Phổ), *Tạ Quang Vương* (9T Chuyên Nghĩa Hành, Quảng Ngãi).
2. Một số bạn đã nêu nhận xét đúng là: hoán vị $3$ số hạng trong ngoặc ta sẽ có $6$ dãy tính phải tìm.
3. Vài bạn kết luận không tìm được năm số như đầu bài yêu cầu (!).

*Vũ Kim Thủy*

## Bài T2/205

**Đề bài.** Chứng minh rằng, nếu $a \ne b$, $b \ne c$, $c \ne a$ và

$$\frac{\alpha(1 + bc) - b - c}{b - c} = \frac{\alpha(1 + ca) - c - a}{c - a} = \frac{\alpha(1 + ab) - a - b}{a - b} = \beta$$

thì $3\beta^2 - \alpha^2 + 1 = 0$.

**Lời giải.** Từ giả thiết của bài ra ta có:

$$\begin{cases}
(\alpha c - 1 - \beta)b = c(1 - \beta) - \alpha & (1) \\
a(\beta + 1) - \alpha = (\alpha a - 1 + \beta)b & (2) \\
\alpha(1 + ac) - (a + c) = (c - a)\beta & (3)
\end{cases}$$

Từ $(1)$ và $(2)$ suy ra:

$$[a(\beta + 1) - \alpha](\alpha c - 1 - \beta)b = [c(1 - \beta) - \alpha](\alpha a - 1 + \beta)b. \qquad (4)$$

Xét hai trường hợp sau:

i) $b = 0$. Khi đó $a, c \ne 0$. Mặt khác, từ $(1)$ và $(2)$ ta có $\alpha = c(1 - \beta) = a(1 + \beta)$. Suy ra $\alpha \ne 0$, $\beta \ne \pm 1$, và do đó $a = \dfrac{\alpha}{1 + \beta}$ $(5)$, $c = \dfrac{\alpha}{1 - \beta}$ $(6)$. Thế $(5)$ và $(6)$ vào $(3)$ ta được:

$$\alpha\left(1 + \frac{\alpha^2}{1 - \beta^2}\right) - \left(\frac{\alpha}{1 + \beta} + \frac{\alpha}{1 - \beta}\right) = \left(\frac{\alpha}{1 - \beta} - \frac{\alpha}{1 + \beta}\right)\beta$$

$$\Leftrightarrow 1 - \beta^2 + \alpha^2 - 2 = 2\beta^2 \Leftrightarrow 3\beta^2 - \alpha^2 + 1 = 0 \quad (\text{đpcm}).$$

ii) $b \ne 0$. Khi đó, từ $(4)$ ta có:

$$[a(1 + \beta) - \alpha](\alpha c - 1 - \beta) = [c(1 - \beta) - \alpha](\alpha a - 1 + \beta)$$

$$\Leftrightarrow 2\beta[\alpha(1 + ac) - (a + c)] + (a - c)(\alpha^2 - \beta^2 - 1) = 0$$

$$\Rightarrow 2\beta^2(c - a) + (a - c)(\alpha^2 - \beta^2 - 1) = 0 \quad (\text{do } (3))$$

$$\Leftrightarrow (c - a)(3\beta^2 - \alpha^2 + 1) = 0 \Leftrightarrow 3\beta^2 - \alpha^2 + 1 = 0 \quad (\text{đpcm}).$$

**Nhận xét:**
1. Tòa soạn chỉ nhận được lời giải của ba bạn. Trong số đó chỉ có lời giải của bạn *Bùi Quang Minh* (PTCS Giảng Võ, Hà Nội) là đúng, tuy rườm rà và thiếu sáng sủa.
2. Do khuôn khổ của Tạp chí có hạn và do cơ cấu về nội dung của số Tạp chí này, nên thắc mắc, kiến nghị của bạn *Phạm Tuấn Anh* (9T, Phan Bội Châu, Nghệ An) về bài toán này chúng tôi sẽ giải đáp sau.

*Nguyễn Khắc Minh*

## Bài T3/205

**Đề bài.** Giải phương trình

$$(\sqrt{1 + x} - 1)(\sqrt{1 - x} + 1) = 2x.$$

**Lời giải** *(theo Phạm Huy Tùng, 8A, Bế Văn Đàn, Đống Đa, Hà Nội)*.

Điều kiện: $-1 \le x \le 1$.

Đặt $\sqrt{1 + x} = u$ ($0 \le u \le \sqrt{2}$) $\Rightarrow x = u^2 - 1$ và khi đó $1 - x = 2 - u^2$.

Vậy phương trình đã cho trở thành:

$$(u - 1)(\sqrt{2 - u^2} + 1) = 2(u^2 - 1)$$

hay $(u - 1)[(\sqrt{2 - u^2} + 1) - 2(u + 1)] = 0$

$$\Rightarrow \left[\begin{aligned}
& u - 1 = 0 \\
& \sqrt{2 - u^2} + 1 - 2(u + 1) = 0.
\end{aligned}\right.$$

a) $u - 1 = 0 \Rightarrow u = 1$ thỏa mãn $u \ge 0$. Khi đó $x = 0$. Thay vào ta thấy $x = 0$ là nghiệm của phương trình đã cho.

b) $\sqrt{2 - u^2} + 1 = 2(u + 1) \Rightarrow \sqrt{2 - u^2} = 2u + 1$ (vì $u \ge 0$ nên $2u + 1 \ge 0$) ta có:

$$2 - u^2 = (2u + 1)^2 \quad \text{hay} \quad 5u^2 + 4u - 1 = 0.$$

Giải phương trình này ta được $u_1 = -1$, $u_2 = \dfrac{1}{5}$. Do $u \ge 0$ nên ta loại nghiệm $u_1$.

Ta có $x = u_2^2 - 1 = (1/5)^2 - 1 = -24/25$. Thử lại, ta thấy $x = -24/25$ là nghiệm của phương trình đã cho.

Vậy phương trình đã cho có $2$ nghiệm: $x_1 = 0$, $x_2 = -\dfrac{24}{25}$.

**Nhận xét:** Có rất nhiều bạn gửi lời giải. Hầu hết các bạn đều giải đúng. Đa số có cách giải như trên.

*Tố Nguyên*

## Bài T4/205

**Đề bài.** Tam giác $ABC$ vuông ở $A$ có $AB = 6\,\text{cm}$, $AC = 8\,\text{cm}$. Gọi $I$ là giao điểm các đường phân giác, $M$ là trung điểm của $BC$. Tính số đo góc $BIM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-03-t4-205.svg' | relative_url }}" alt="Tam giác vuông ABC tại A có tâm nội tiếp I, các chân phân giác A', B', C' và trung điểm M của BC">
  <figcaption>Hình vẽ Bài T4/205</figcaption>
</figure>

**Lời giải.** Theo định lí Pitago tính được $BC = 10\,\text{cm}$. Suy ra $MC = 5\,\text{cm}$. Áp dụng tính chất đường phân giác ta có:

$$\frac{AB'}{AB} = \frac{CB'}{CB} \Rightarrow \frac{AB'}{CB'} = \frac{AB}{CB} = \frac{6}{10} = \frac{3}{5}.$$

Mặt khác $AB' + B'C = 8\,\text{cm}$. Nên $AB' = 3\,\text{cm}$, $CB' = 5\,\text{cm}$. Do đó $\triangle IMC = \triangle IB'C$ (c.g.c) $\Rightarrow \widehat{IB'C} = \widehat{IMC}$.

Từ đó $\widehat{AB'B} = \widehat{IMB}$ $(1)$.

Lại có $\widehat{ABB'} = \widehat{IBM}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{BIM} = \widehat{BAB'} = 90^\circ$. Vậy $\widehat{BIM} = 90^\circ$.

**Nhận xét:** Bài này được nhiều bạn giải với nhiều cách khác nhau.

Các bạn có lời giải tốt là: *Nguyễn Minh Tâm* (tổ 5 phường Hữu Nghị, Hòa Bình), *Nguyễn Ngọc Đông* (9NK Thuận Thành, Hà Bắc), *Vũ Thùy Dương* (8T PTNK Hải Hưng), *Nguyễn Phú Bình* (9A, PTCS Bế Văn Đàn), *Hoàng Kỳ Sơn*, *Phạm Gia Anh*, *Trần Bằng*, *Nguyễn Long*, *Cao Trần Kiên* (8H Trưng Vương, Hà Nội), *Bùi Anh Tuấn*, *Nguyễn Tiến Trung*, *Hoàng Mạnh Quang* (8T), *Trần Trung Nghĩa* (9T, Trần Đăng Ninh, Nam Định, Nam Hà), *Dương Đình Hùng* (9 Nga Liên, Nga Sơn), *Lê Xuân Hùng* (9T, Lam Sơn, Thanh Hóa), *Kiều Thu Hiền* (9T NK Quỳnh Lưu, Nghệ An), *Lê Huy*, *Lê Mậu Tùng* (9NK Đông Hà, Quảng Trị), *Lê Minh Trường* (91 Nguyễn Minh Phương, Thừa Thiên – Huế), *Nguyễn Hồng Nhân* (9 Lê Hồng Phong, Quảng Nam – Đà Nẵng), *Lê Quang Nắm* (8T Chuyên Đức Phổ, Quảng Ngãi), *Võ Thị Ly* (PTCS Lương Văn Chánh, Phú Yên), *Nguyễn Lê Lực* (8A1 Đầm Dơi, Minh Hải).

*Vũ Kim Thủy*

## Bài T5/205

**Đề bài.** Cho đường tròn $(O; R)$ đựng đường tròn $(O'; R')$ sao cho tâm $O$ nằm trên đường tròn $(O'; R')$. Dây $AB$ của đường tròn $(O; R)$ di động và tiếp xúc với đường tròn $(O'; R')$ tại điểm $C$. Xác định vị trí của dây $AB$ để $AC^2 + BC^2$ đạt giá trị lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-03-t5-205.svg' | relative_url }}" alt="Đường tròn (O; R) đựng đường tròn (O'; R') với O thuộc (O'), dây cung AB tiếp xúc (O') tại C">
  <figcaption>Hình vẽ Bài T5/205</figcaption>
</figure>

**Lời giải.** Gọi $H, K$ lần lượt là trung điểm của $AB$ và chân đường vuông góc hạ từ $O$ xuống $O'C$, ta có $OH \perp AB$ và hình chữ nhật $OHCK$. Do đó:

$$\begin{aligned}
AC^2 + BC^2 &= \left(\frac{AB}{2} + HC\right)^2 + \left(\frac{AB}{2} - HC\right)^2 = \frac{AB^2}{2} + 2HC^2 \\
&= 2(R^2 - OH^2) + 2(OO'^2 - O'K^2) \\
&= 2(R^2 - OH^2) + 2\left(R'^2 - (R' - OH)^2\right) \\
&= 2R^2 - 4OH^2 + 4R' \cdot OH = 2R^2 + R'^2 - (R' - 2OH)^2 \le 2R^2 + R'^2.
\end{aligned}$$

Vậy giá trị lớn nhất của $AC^2 + BC^2$ là $2R^2 + R'^2$, đạt được khi và chỉ khi $(R' - 2OH)^2 = 0$ hay $OH = \dfrac{R'}{2}$. Suy ra có $2$ vị trí cần tìm của $AB$ là khi nó là tiếp tuyến chung ngoài của các đường tròn $(O'; R')$ và $\left(O; \dfrac{R'}{2}\right)$.

**Nhận xét:**
1. Có $21$ bài giải trong số đó có $16$ bài giải đúng. Lời giải tốt gồm có: *Trần Bằng* (8H – Trưng Vương – Hà Nội), *Khiến Việt Dũng* (9CT, Thái Bình), *Trần Minh Đông* (9A Lương Văn Chánh).
2. Nhiều bạn không để ý điều kiện đường tròn $(O; R)$ đựng đường tròn $(O'; R')$ nên nêu thừa việc biện luận.

*Đặng Viễn*

## Bài T6/205

**Đề bài.** Cho $10$ số nguyên dương $a_1, \dots, a_{10}$. Chứng minh rằng tồn tại các số $c_i \in \{-1, 0, 1\}$ ($i = 1, \dots, 10$), không đồng thời bằng $0$ sao cho số $\sum_{i=1}^{10} c_i a_i$ chia hết cho $1023$.

**Lời giải** *(theo Nguyễn Thanh Thiện, 10CT, Lê Hồng Phong, TP Hồ Chí Minh)*.

Xét tất cả các số $A_j = \sum_{i=1}^{10} b_{ji} a_i$ trong đó $b_{ji} \in \{0, 1\}$, $i = 1, \dots, 10$. Có tất cả là $2^{10} = 1024$ các số $A_j$ ($j = 1, \dots, 1024$) như thế. Khi chia $A_j$ ($j = 1, \dots, 1024$) cho $1023$ có thể được các số dư là $0, 1, \dots, 1022$ ($1023$ số dư). Vậy theo nguyên lí Dirichlê ắt phải có hai số $A_k$ và $A_h$ ($k \ne h$) khi chia cho $1023$ có cùng số dư. Giả sử đó là $A_k = \sum_{i=1}^{10} b_{ki} a_i$ và $A_h = \sum_{i=1}^{10} b_{hi} a_i$. Ta có:

$$A_k - A_h = \sum_{i=1}^{10} b_{ki} a_i - \sum_{i=1}^{10} b_{hi} a_i = \sum_{i=1}^{10} (b_{ki} - b_{hi}) a_i \vdots 1023.$$

Đặt $c_i = b_{ki} - b_{hi}$. Vì $b_{ki}, b_{hi} \in \{0, 1\}$ nên suy ra $c_i \in \{-1, 0, 1\}$. Và vì $k \ne h$ (hai bộ hệ số khác nhau) nên các $c_i$ không đồng thời bằng không. Đpcm.

**Nhận xét:** Các bạn sau đây cũng có lời giải tốt: *Lê Minh Hiếu*, *Hoàng Sao Đỏ* (10T, Lam Sơn, Thanh Hóa), *Lê Huy Khanh* (12T, Phan Bội Châu, Vinh, Nghệ An), *Lê Trường Giang* (12CT, ĐHSP I), *Hà Khánh Linh* (9A, Chu Văn An, Hà Nội).

*Tố Nguyên*

## Bài T7/205

**Đề bài.** Cho $P(x) = a_0 + a_1 \cos x + a_2 \cos 2x + \dots + a_n \cos nx$ nhận giá trị dương $\forall x \in \mathbb{R}$. Chứng minh: $a_0 > 0$.

**Lời giải.**

*Cách 1* *(của Bùi Quang Minh, PTCS Giảng Võ, Hà Nội)*: Xét nguyên hàm

$$F(x) = a_0 x + \frac{a_1}{1}\sin x + \frac{a_2}{2}\sin 2x + \dots + \frac{a_n}{n}\sin nx$$

trên $\mathbb{R}$. Có $F'(x) = P(x) > 0\;\forall x \in \mathbb{R} \Rightarrow$ hàm $F(x)$ đồng biến trên $\mathbb{R} \Rightarrow F(\pi) > F(0) \Leftrightarrow a_0 \pi > 0 \Leftrightarrow a_0 > 0$ (Đpcm).

*Cách 2* *(của Phan Hoàng Việt, Quốc học Quy Nhơn, Bình Định)*: Với mỗi $k = 1, 2, \dots, n$ đặt:

$$A_k = \sum_{l=0}^n \cos \frac{l \cdot 2k\pi}{n + 1}.$$

Có:

$$\begin{aligned}
\left(2\sin\frac{k\pi}{n+1}\right) A_k &= 2\sin\frac{k\pi}{n+1} + \sin\frac{3k\pi}{n+1} - \sin\frac{k\pi}{n+1} + \sin\frac{5k\pi}{n+1} - \sin\frac{3k\pi}{n+1} + \dots \\
&\quad + \sin\frac{(2n+1)k\pi}{n+1} - \sin\frac{(2n-1)k\pi}{n+1} \\
&= \sin\frac{k\pi}{n+1} + \sin\frac{(2n+1)k\pi}{n+1} = \sin\frac{k\pi}{n+1} + \sin\left(2k\pi - \frac{k\pi}{n+1}\right) = 0.
\end{aligned}$$

Rõ ràng, $\sin\dfrac{k\pi}{n+1} \ne 0\;\forall k \in \{1, 2, \dots, n\}$ nên $A_k = 0$, $\forall k = \overline{1, n}$. Do đó:

$$T = \sum_{l=0}^n P\left(\frac{2l\pi}{n+1}\right) = \sum_{l=0}^n \sum_{k=0}^n a_k \cos\frac{k \cdot 2l\pi}{n+1} = \sum_{k=0}^n a_k \sum_{l=0}^n \cos\frac{l \cdot 2k\pi}{n+1} = (n+1)a_0 + \sum_{k=1}^n a_k A_k = (n+1)a_0.$$

Vì $P(x) > 0\;\forall x \in \mathbb{R}$ nên $T > 0$, hay $(n+1)a_0 > 0 \Rightarrow a_0 > 0$ (Đpcm).

**Nhận xét:**
1. Cùng giải theo cách 1 và cho lời giải đúng còn có các bạn: *Vũ Thành Long*, *Vũ Huy Phương* (11CT PTNK Hải Hưng), *Đỗ Lê Tân* (12K PTTH Thăng Long, Hà Nội), *Lê Trường Giang* (12 CT ĐHSPI Hà Nội), *Nguyễn Minh Trí* (11CT ĐHTH Hà Nội), *Đinh Trung Hằng* (11M Marie Curie, Hà Nội), *Nguyễn Văn Hiếu* (12A ĐHSP Vinh), *Lê Huy Khanh* (12T, PTTH Phan Bội Châu, Nghệ An), *Nguyễn Văn Hoàng* (11A, Quốc học Qui Nhơn, Bình Định) và *Võ Hoàng Trung* (11A PTTH, chuyên Trà Vinh).
2. Rất nhiều bạn đã giải bài toán theo phương pháp của cách 2. Một số bạn cho lời giải sai do mắc phải các sai lầm cơ bản trong biến đổi lượng giác.
3. Bằng phương pháp của Cách 2, bạn *Nguyễn Vũ Hưng* (10C PT Chuyên ngoại ngữ ĐHSPNN Hà Nội) đã giải đúng Bài toán khái quát sau: *«Cho $P(x) = a_0 + a_1 \cos x + b_1 \sin x + \dots + a_n \cos nx + b_n \sin nx$ nhận giá trị dương $\forall x \in \mathbb{R}$. Chứng minh: $a_0 > 0$»*. Tuy nhiên, bài toán vừa nêu còn có thể giải một cách ngắn gọn theo phương pháp của cách 1.
4. Ngoài các bạn đã nêu tên ở trên, các bạn sau đây cũng có lời giải tốt: *Vương Vũ Thắng* (9A1 PTCS Giảng Võ II, Hà Nội), *Phạm Huy Tùng* (8A PTCS Bế Văn Đàn, Hà Nội), *Trần Văn Bình* (11TK4, Bắc Thái), *Nguyễn Trọng Nghĩa* (11A1 PTTH Việt Trì, Vĩnh Phú), *Ngô Đức Duy*, *Vũ Hoa Mai* (10CT, Trần Phú, Hải Phòng), *Phạm Mạnh Cường* (11A2, Chu Văn An, Hà Nội), *Nguyễn Quang Nghĩa* (10CT ĐHTH Hà Nội), *Vũ Chí Cường*, *Trịnh Thế Huynh* (10A, Lê Hồng Phong, Nam Hà), *Thanh Hương* (11T, Lương Văn Tụy, Ninh Bình), *Như Quí Thơ*, *Lê Minh Hiếu* (10T, Lam Sơn, Thanh Hóa), *Kiều Văn Ty* (11CT ĐHSP Vinh), *Nguyễn Tri Phương* (11T PTNK Hà Tĩnh), *Hồ Sĩ Hiền* (PTNK Vĩnh Linh, Quảng Trị), *Lê Anh Vũ* (11CT Quốc học Huế), *Bùi Quang Hùng* (10T, Lê Quí Đôn, Khánh Hòa), *Cao Đăng Khang* (11A1 PTTH Dĩ An, Sông Bé) và *Trương Thuận* (11A, Phan Ngọc Hiển, Minh Hải).

*Nguyễn Khắc Minh*

## Bài T8/205

**Đề bài.** Cho tam giác $ABC$ có các cạnh $a, b, c$. Chứng minh rằng trên đường tròn Ơ-le của tam giác có tồn tại đúng hai điểm $P$ để:

$$PA^2(b^2 - c^2) + PB^2(c^2 - a^2) + PC^2(a^2 - b^2) = 0.$$

**Lời giải.** Kẻ hệ trục tọa độ vuông góc $Oxy$ với $A(x_1, y_1)$, $B(x_2, y_2)$, $C(x_3, y_3)$ và $P(x, y)$. Từ giả thiết ta có:

$$\left[(x - x_1)^2 + (y - y_1)^2\right](b^2 - c^2) + \left[(x - x_2)^2 + (y - y_2)^2\right](c^2 - a^2) + \left[(x - x_3)^2 + (y - y_3)^2\right](a^2 - b^2) = 0. \qquad (1)$$

Sau khi rút gọn ta có các hệ số của $x^2, y^2$ đều bằng $0$ nên $(1)$ là phương trình bậc nhất và là phương trình đường thẳng, gọi là $d$. Gọi $O, H$ theo thứ tự là tâm đường tròn ngoại tiếp và trực tâm tam giác $ABC$. Do $OA = OB = OC = R$ nên $O$ thỏa mãn phương trình đã cho và $O \in d$; hơn nữa

$$HA^2 + a^2 = HB^2 + b^2 = HC^2 + c^2 = 4R^2$$

($R$ – bán kính đường tròn $(O; OA)$) nên $H$ cũng thỏa mãn phương trình đã cho và ta có $H \in d$. Nếu $\triangle ABC$ không đều thì $H \ne O$ và tập hợp điểm $P$ là đường thẳng $d$. Do $P$ nằm trên đường tròn Ơ-le nên là giao của đường tròn đó với đường thẳng $d$ và có đúng hai vị trí của $P$. Nếu $\triangle ABC$ đều thì mọi điểm trên đường tròn Ơ-le đều thỏa mãn điều kiện đã cho.

**Nhận xét:** Có $20$ bạn giải bài này và đều giải đúng. Lời giải tốt gồm có các bạn: *Trần Tất Khiêm* (10T Lam Sơn, Thanh Hóa), *Nguyễn Thị Quỳnh Hoa* (11T PTTH Năng khiếu Hà Tĩnh), *Phạm Lê Hùng* (10CT ĐHTH Hà Nội), *Hồ Sĩ Thái* (CT, PTTH, Đông Hà, Quảng Trị).

*Đặng Viễn*

## Bài T9/205

**Đề bài.** Cho điểm $M$ bất kì trong tam giác $ABC$. Nối $AM, BM, CM$ cắt các cạnh đối diện tương ứng tại $A_1, B_1, C_1$. Chứng minh rằng:

$$T = \sqrt{\frac{AM}{MA_1}} + \sqrt{\frac{BM}{MB_1}} + \sqrt{\frac{CM}{MC_1}} > 4.$$

**Lời giải.** Đề nghị bạn đọc xem lời giải bài T3/199 trong tạp chí TH và TT số 203 (tháng 5/1994).

**Nhận xét:** Rất đông các bạn tham gia giải bài này, có tới $138$ bạn, cả PTTH và PTCS. Nhiều bạn thường xuyên giải toán trên báo đã có nhận xét rằng bài toán T9/205 này chỉ là một hệ quả hiển nhiên của bài T3/199 đã có lời giải trong số 203, ở đó đã chỉ ra: $T \ge 3\sqrt{2}$.

Rất hoan nghênh các bạn sau đây đã đề xuất việc khai thác bài toán T3/199 cũng như bài T9/205 ở trên theo hướng khái quát hóa (thay căn bậc hai bằng căn bậc $n$) hay đặt bài toán tương tự trong không gian: thay tam giác $ABC$ bởi tứ diện $ABCD$ thì bất đẳng thức cần chứng minh sẽ thay đổi ra sao: *Lê Quang Nắm* (8T chuyên, Đức Phổ, Quảng Ngãi), *Nguyễn Vũ Hưng* (10C PT Chuyên ngữ ĐHSPNN Hà Nội), *Phạm Thy Hùng* (11A PTTH Chuyên Thái Bình), *Lê Xuân Hùng* (9T Lam Sơn, Thanh Hóa), *Nguyễn Thị Hải Yến* (10CT, Quốc Học Huế), *Lê Quang Minh* (Toán 11K5, PTTH Năng khiếu, Bắc Thái).

*Nguyễn Đăng Phất*

## Bài T10/205

**Đề bài.** Mặt cầu nội tiếp tứ diện $A_1 A_2 A_3 A_4$ tiếp xúc với mặt đối diện đỉnh $A_i$ tại $B_i$. Gọi $d_i$ là đường thẳng qua trọng tâm mặt đối diện đỉnh $B_i$ của tứ diện $B_1 B_2 B_3 B_4$ và vuông góc với mặt đối diện đỉnh $A_i$ của tứ diện $A_1 A_2 A_3 A_4$ ($i = \overline{1, 4}$). Chứng minh rằng các đường thẳng $d_i$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-03-t10-205.svg' | relative_url }}" alt="Tứ diện B_i B_j B_k B_l với trọng tâm G và trọng tâm mặt đối diện B'_i">
  <figcaption>Hình vẽ Bài T10/205</figcaption>
</figure>

**Lời giải** *(của nhiều bạn)*. Gọi $I, G$ và $B_i'$ ($i = 1, 2, 3, 4$) lần lượt là tâm mặt cầu $(I, r)$ nội tiếp tứ diện $A_1 A_2 A_3 A_4$, trọng tâm tứ diện $B_1 B_2 B_3 B_4$ và trọng tâm mặt đối diện với đỉnh $B_i$ của tứ diện $B_1 B_2 B_3 B_4$. Thế thì $I$ cũng là tâm mặt cầu $(\mathcal{C})$ ngoại tiếp tứ diện $B_1 B_2 B_3 B_4$ và, theo tính chất trọng tâm của tứ diện, ta có:

$$\overrightarrow{GB_i'} = -\frac{1}{3}\overrightarrow{GB_i}.$$

Do đó $B_i'$ là ảnh của $B_i$ trong phép vị tự $V_{G, -\frac{1}{3}}$ tâm $G$, tỉ số $k = -\dfrac{1}{3}$.

Lại vì $d_i \parallel IB_i$ (vì cùng vuông góc với mặt $A_j A_k A_l$, đối diện với đỉnh $A_i$ của tứ diện $A_1 A_2 A_3 A_4$) và $d_i$ đi qua $B_i'$, nên từ đó suy ra $d_i$ là ảnh của đường thẳng $\Delta_i = (IB_i)$ trong phép vị tự $V_{G, -\frac{1}{3}}$ nói trên. Các đường thẳng $\Delta_i$ đồng quy tại tâm $I$ mặt cầu $\mathcal{C}(B_1 B_2 B_3 B_4)$; suy ra các đường thẳng $d_i$ đồng quy tại một điểm $I'$. Điểm đồng quy $I'$ này là ảnh của $I$ trong phép vị tự nói trên, và $I'$ cũng chính là tâm mặt cầu $\mathcal{C}'(B_1' B_2' B_3' B_4')$ có bán kính $r' = \dfrac{1}{3}r$.

**Nhận xét:** Đáng tiếc có một số bạn vì không biết sử dụng véctơ (hoặc độ dài đại số) nên lời giải thiếu chính xác khi kết luận $I'$ là một điểm cố định (chỉ từ tính chất $I' \in (GI)$ và $GI' = \dfrac{1}{3}GI$). Nhiều bạn chưa chỉ rõ được tính chất hình học của điểm đồng quy $I'$ do thiếu nhận xét từ đầu $I$ là tâm mặt cầu $\mathcal{C}(B_1 B_2 B_3 B_4)$ hoặc lời giải không sử dụng véctơ và biến hình. Các bạn sau đây có lời giải tốt hơn cả hoặc vì lời giải ngắn gọn chặt chẽ hoặc vì đã đề xuất và giải bài toán tổng quát hơn: *Nguyễn Thị Hải Yến* (10CT Quốc học Huế), *Lê Minh Hiếu* (10T, PTTH Lam Sơn, Thanh Hóa), *Phan Hoàng Việt* (Quốc học Quy Nhơn, Bình Định), *Võ Hoàng Trung* (11A, PTTH Chuyên Trà Vinh), *Lê Quang Minh* (11K5 PTTH Năng khiếu Bắc Thái), *Phạm Huy Tùng* (8A Bế Văn Đàn, Đống Đa, Hà Nội).

Lời giải trên hoàn toàn đáp ứng được bài toán sau đây, một dạng tổng quát hóa của bài toán T10/205 ở trên: *«Gọi $B_i$ là hình chiếu (vuông góc) của một điểm $M$ cho trước trong không gian trên mặt phẳng chứa mặt $A_j A_k A_l$, đối diện với đỉnh $A_i$ ($i = 1, 2, 3, 4$) của một tứ diện $A_1 A_2 A_3 A_4$. Chứng minh rằng các đường thẳng $d_i$ đi qua trọng tâm $B_i'$ của mặt $B_j B_k B_l$, đối diện với đỉnh $B_i$ của tứ diện $B_1 B_2 B_3 B_4$ và vuông góc với mặt phẳng $A_j A_k A_l$, đồng quy ở một điểm»*.

*Nguyễn Đăng Phất*

## Bài L1/205

**Đề bài.** Trên hình vẽ dưới, $xy$ là trục chính của một thấu kính; $S$ là một điểm sáng thật, nằm trên $xy$; $S'$ là ảnh thật của $S$ qua thấu kính; $F$ là tiêu điểm vật của thấu kính. Bằng phép vẽ hình học, hãy tìm vị trí quang tâm $O$ của thấu kính.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-03-l1-205.svg' | relative_url }}" alt="Trục chính xy của thấu kính với các điểm S, F, S'">
  <figcaption>Hình vẽ Bài L1/205</figcaption>
</figure>

**Hướng dẫn giải.** Dựa vào công thức thấu kính có thể chứng minh công thức (hầu hết các bài gửi đến đều làm được):

$$\overline{SO}^2 = \overline{SF} \cdot \overline{SS'}.$$

Với $3$ điểm $S, F, S'$ có vị trí đã cho, dùng phép vẽ hình học để dựng điểm $O$. Có nhiều cách vẽ khác nhau, nhưng cách vẽ của em *Nguyễn Trung Thành* là đơn giản hơn cả. Dựng đường thẳng $x'sy'$ vuông góc với $xy$ tại $S$, rồi lấy $2$ điểm $M$ và $N$ ở hai bên điểm $S$ trên đường thẳng này sao cho $SM = SF$ và $SN = SS'$. Sau đó vẽ đường tròn có đường kính $MN$, đường tròn này cắt $xy$ tại $O$.

**Nhận xét:** Có $18$ em gửi bài, trong đó có $6$ lời giải tốt: *Nguyễn Trung Thành* (12A, PTTHNK Bắc Giang, Hà Bắc), *Lê Văn Tụy* (9C Toán–Lí, PT cấp 2 Uy Nỗ, Hà Nội), *Hồng Lĩnh* (PTTH Lam Sơn, Thanh Hóa), *Nguyễn Xuân Thắng* (10T Đông Hà, Quảng Trị), *Trần Văn Bình* (Toán K4, PTTH Năng khiếu Bắc Thái), *Đỗ Trung Tuyến* (12T PTNK Hải Hưng).

*M.T*

## Bài L2/205

**Đề bài.** Cho mạch điện như hình vẽ: $R_1 = 2R_3 = 6R$; $R_2 = 2R_4 = 8R$. Hai đèn $Đ_1$ và $Đ_2$ giống nhau, có hiệu điện thế định mức là $24\,\text{V}$. Bỏ qua giá trị điện trở của dây nối, khóa $K$ và các ampe kế. Khi $K$ đóng, ampe kế $a_1$ chỉ $1{,}5\,\text{A}$; $a_2$ chỉ $0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-03-l2-205.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/205 với nguồn U, khóa K, điện trở R1, R2, R3, R4, đèn Đ1, Đ2 và ampe kế a1, a2">
  <figcaption>Sơ đồ mạch điện Bài L2/205</figcaption>
</figure>

1. Hãy xác định số chỉ của $a_1$ và $a_2$ khi $K$ mở.
2. Khi $K$ mở, hai đèn $Đ_1$ và $Đ_2$ sáng bình thường. Hãy tính:
   a) Hiệu điện thế nguồn $U$;
   b) Công suất điện tiêu thụ định mức của các bóng đèn.

**Hướng dẫn giải.** Khi $K$ đóng, vẽ lại mạch điện, ta có mạch cân bằng, suy ra $U = 16R$. Khi $K$ mở vẽ lại mạch điện, tìm điện trở toàn mạch $R_{\text{tm}} = 12{,}4R$. Suy ra dòng điện qua $a_1$:

$$I_1 = I_c = \frac{4}{3{,}1}\,\text{A};$$

dòng điện qua $a_2$:

$$I_2 = \frac{8}{31}\,\text{A}.$$

Vì đèn sáng bình thường nên $U_{DB} = 48\,\text{V}$, suy ra $R = 15{,}5\,\Omega$ và từ đó $U = 248\,\text{V}$. Công suất định mức:

$$P_{\text{Đ}} = U_{\text{Đ}} \cdot I_2 \approx 6{,}2\,\text{W}.$$

**Nhận xét:** Có $41$ em gửi bài giải, trong đó có $12$ bài giải tốt của các em: *Lê Bá Hoàng* (9T, Trường NK Đức Thọ, Hà Tĩnh), *Lê Quang Thành* (9 NKTN Đông Hà, Quảng Trị), *Trương Công Duẩn* (10Cl, PTTH Lam Sơn, Thanh Hóa), *Hứa Quang Huy* (11/1 PTTH Phan Châu Trinh, QN – Đà Nẵng), *Lưu Bảo Linh* (10/1 PTTH Trương Định, Gò Công, Tiền Giang), *Hoàng Dũng Sĩ* (PTTH Đông Hà, Quảng Trị), *Bùi Quang Hùng* (10T Lê Quý Đôn, Nha Trang, Khánh Hòa), *Nguyễn Lê Sa* (11A ĐHSP Vinh), *Phạm Đức Vinh* (10A Thanh Chương, Nghệ An), *Phan Hoàng Việt* (Quốc học Quy Nhơn, Bình Định), *Đạo Lí* (12A PTTH chuyên Thái Bình), *Đào Ngọc Luân* (10A PTTH Nguyễn Đức Cảnh, TX Thái Bình).

*M.T*
