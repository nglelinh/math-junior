---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 581 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-581"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 585
month: 3
year: 2026
magazine_pages: "23–33"
pages: "23–33"
lang: vi
permalink: /thtt/585/giai-bai-ky-truoc-581/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>
**Bài T1/581.** *Tìm ba chữ số cuối cùng của số $$A = 2003^{2004}$$.*

**Lời giải.** Chú ý: Với $$a, b, c, e$$ là các số nguyên dương thì $$(1000a + b)(1000c + e) = 1000d + be$$, trong đó $$d = 1000ac + ae + cb$$ là số nguyên.

Sử dụng chú ý trên ta thấy $$A = 2003^{2004} = (2000 + 3)^{2004} = 1000g + 3^{2004}$$ với $$g \in \mathbb{Z}$$. Từ đó ba chữ số cuối cùng của $$A$$ chính là ba chữ số cuối cùng của $3^{2004}$.

Dễ thấy $3^2 = 9$; $3^4 = 81$ và ba chữ số cuối cùng của các số $3^8; 3^{10}; 3^{20}; 3^{40}; 3^{80}; 3^{100}$ theo thứ tự là $561; 049; 401; 801; 601; 001$.

Từ $$3^{100} = 1000k + 1$$ ($$k \in \mathbb{Z}$$) suy ra $$3^{2000} = (3^{100})^{20} = (1000k + 1)^{20} = 1000h + 1$$ ($$h \in \mathbb{Z}$$).

Từ đó $$3^{2004} = 3^{2000} \cdot 3^4 = (1000h + 1) \cdot 3^4 = 1000r + 81$$ ($$r \in \mathbb{Z}$$).

Vậy ba chữ số cuối cùng của $$A = 2003^{2004}$$ là $081$.

*Nhận xét:* Tuyên dương các bạn có lời giải đúng đến từ Hà Nội, Nghệ An, Đà Nẵng, Quảng Ngãi. — **Nguyễn Việt Hải**

---

**Bài T2/581.** *Cho tam giác đều $$ABC$$. Bên trong tam giác $$ABC$$ lấy điểm $$M$$ sao cho $$\widehat{BMC} = 120^\circ$$, ngoài ra $$MC = 2MB$$. Tính số đo góc $$\widehat{AMC}$$.*

**Lời giải.**

*Cách 1 (của tác giả bài toán).* Kẻ tia $$Mx$$ là tia phân giác của $$\widehat{BMC}$$, khi đó $$\widehat{BMx} = \widehat{xMC} = 60^\circ$$. Trên tia $$Mx$$ lấy điểm $$D$$ sao cho $$MD = MB$$, khi đó tam giác $$BMD$$ đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art06-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T2/581 Cách 1 — Dựng tam giác đều BMD">
</figure>

Suy ra $$DB = BM$$ và $$\widehat{MBD} = \widehat{MDB} = 60^\circ$$ $(1)$. Lúc này $$\widehat{MBD} = \widehat{ABC} = 60^\circ$$ nên $$\widehat{ABM} = \widehat{CBD}$$. Từ đó $$\triangle ABM = \triangle CBD$$ (c.g.c), suy ra $$\widehat{AMB} = \widehat{CDB}$$.

Kết hợp với $$MC = 2MB = 2MD$$ và $$\widehat{CMD} = 60^\circ$$, suy ra $$\triangle CMD$$ là nửa tam giác đều nên $$\widehat{MDC} = 90^\circ$$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $$\widehat{CDB} = 150^\circ = \widehat{AMB}$$. Do đó $$\widehat{AMC} = 360^\circ - 120^\circ - 150^\circ = 90^\circ$$.

*Cách 2 (của bạn Phạm Thị Bảo Uyên và một số bạn khác).* Gọi $$G$$ là trung điểm của đoạn $$MC$$, ta có $$CG = GM = MB = \dfrac{1}{2}MC$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art06-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T2/581 Cách 2 — Trung điểm G của MC">
</figure>

Khi đó $$\triangle BMG$$ cân tại $$M$$ nên $$\widehat{MBG} = \widehat{MGB} = \dfrac{180^\circ - 120^\circ}{2} = 30^\circ$$. Do đó $$\widehat{BGC} = 150^\circ$$.

Suy ra $$\widehat{GBC} + \widehat{GCB} = 30^\circ$$ và $$\widehat{GBC} + \widehat{MBA} = 60^\circ - 30^\circ = 30^\circ$$, nên $$\widehat{GCB} = \widehat{MBA}$$. Suy ra $$\triangle BAM = \triangle CBG$$ (c.g.c), nên $$\widehat{BMA} = \widehat{BGC} = 150^\circ$$.

Vậy $$\widehat{AMC} = 360^\circ - (150^\circ + 120^\circ) = 90^\circ$$.

*Nhận xét:* Tuyên dương các bạn có lời giải đúng đến từ Quảng Ngãi, Nghệ An, Hà Nội, Phú Thọ. — **Trần Thị Kim Thanh**

---

**Bài T3/581.** *Tìm tất cả các nghiệm nguyên dương của phương trình:*

$$x^{2026} + y^{2026} = 2027^{4052}(x + y).$$

**Lời giải (của tác giả bài toán và bạn Mai Thiên Ân).** Giả sử có các số nguyên dương $$x, y$$ thỏa mãn $(1)$. Suy ra $$(x^{2026} + y^{2026}) \vdots 2027$$ $(*)$.

Nếu $$x, y$$ đều không chia hết cho $2027$ thì $$(x; 2027) = (y; 2027) = 1$$ (vì $2027$ là số nguyên tố). Theo định lí Fermat nhỏ:

$$x^{2026} \equiv 1 \pmod{2027}, \quad y^{2026} \equiv 1 \pmod{2027} \Rightarrow x^{2026} + y^{2026} \equiv 2 \pmod{2027},$$

mâu thuẫn với $(*)$. Do đó trong hai số $$x, y$$ tồn tại một số chia hết cho $2027$. Không mất tính tổng quát giả sử $$x \vdots 2027$$; kết hợp với $(*)$ suy ra $$y \vdots 2027$$.

Đặt $$x = 2027 x_1, \; y = 2027 y_1$$ ($$x_1, y_1 \in \mathbb{N}^*$$). Thay vào $(1)$ ta có:

$$x_1^{2026} + y_1^{2026} = 2027^{2027}(x_1 + y_1).$$

Lặp lại quá trình trên với $$x_1 = 2027 x_2, \; y_1 = 2027 y_2$$, ta được $$x_2^{2026} + y_2^{2026} = 2027^2(x_2 + y_2)$$.

Lặp lại lần nữa với $$x_2 = 2027 x_3, \; y_2 = 2027 y_3$$ ($$x_3, y_3 \in \mathbb{N}^*$$), ta được:

$$2027^{2023}(x_3^{2026} + y_3^{2026}) = x_3 + y_3.$$

Điều này vô lí vì $$2027^{2023}(x_3^{2026} + y_3^{2026}) > x_3 + y_3$$ với mọi $$x_3, y_3 \in \mathbb{N}^*$$.

Vậy phương trình đã cho không có nghiệm nguyên dương.

*Nhận xét:* Tuyên dương các bạn có lời giải đúng đến từ Hà Nội, Cộng hòa Áo, Lâm Đồng, Hà Tĩnh, Nghệ An, TP. Hồ Chí Minh, Vĩnh Long, Thanh Hóa, Phú Thọ. — **Trịnh Hoài Dương**

---

**Bài T4/581.** *Cho ngũ giác đều cạnh bằng $$8\text{ cm}$$. Hỏi có thể đặt vào trong ngũ giác đó $6$ hình tròn có cùng bán kính $$2{,}2\text{ cm}$$ sao cho bất kỳ $2$ hình tròn nào trong $6$ hình tròn đó không có điểm trong chung không? (cho biết $$1{,}3 < \tan 54^\circ < 1{,}4$$).*

**Lời giải.** Giả sử $ABCDE$ là ngũ giác đều cạnh $$8\text{ cm}$$, tâm $$O$$, sao cho có thể đặt vào trong ngũ giác đó $6$ hình tròn cùng bán kính $$2{,}2\text{ cm}$$ thỏa mãn yêu cầu bài toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art06-fig03.svg' | relative_url }}" alt="Hình vẽ Bài T4/581 — Ngũ giác đều ABCDE và ngũ giác đều MNPQR">
</figure>

Dựng ngũ giác đều $MNPQR$ có các cạnh tương ứng song song với các cạnh của $ABCDE$ và cách các cạnh này $$2{,}2\text{ cm}$$. Khi đó tâm của $6$ hình tròn phải nằm trong hoặc trên các cạnh của $MNPQR$.

Gọi $$F, J, K, L, H$$ lần lượt là trung điểm $$MN, NP, PQ, QR, RM$$. Có $5$ tứ giác $OHMF, OFNJ, OJPK, OKQL, OLRH$ và $6$ tâm. Theo nguyên lý Dirichlet, tồn tại hai tâm $$O_1, O_2$$ cùng thuộc một tứ giác, giả sử là $OHMF$.

Gọi $$G, I$$ lần lượt là trung điểm $$AB, AE$$. Dễ thấy $$O, M, A$$; $$O, F, G$$; $$O, H, I$$ thẳng hàng. Tứ giác $OHMF$ nội tiếp đường tròn đường kính $$MO$$ nên $$MO \ge O_1 O_2 > 4{,}4$$ $(1)$.

Dễ thấy $$\widehat{OAB} = \widehat{OMN} = 54^\circ$$, ta có $$AM = \dfrac{2{,}2}{\sin 54^\circ}$$ $(2)$. Từ $(1)$ và $(2)$ ta có:

$$\begin{aligned}
AB = 2AG = 2 \cdot OA \cos 54^\circ &> 2\cos 54^\circ \left(4{,}4 + \frac{2{,}2}{\sin 54^\circ}\right) \\
&= \frac{2}{\tan 54^\circ}\left(2{,}2 + \frac{4{,}4}{\sqrt{\dfrac{1}{\tan^2 54^\circ} + 1}}\right) \\
&> \frac{2}{1{,}4}\left(2{,}2 + \frac{4{,}4}{\sqrt{\dfrac{1}{1{,}3^2} + 1}}\right) > 8.
\end{aligned}$$

Điều này mâu thuẫn với $$AB = 8\text{ cm}$$. Do đó không thể đặt $6$ hình tròn thỏa mãn yêu cầu bài toán.

*Nhận xét:* Chỉ có hai bạn Hoàng Ngọc Tùng (Thanh Hóa) và Lê Vũ Quỳnh Như (Nghệ An) làm tốt bài toán này. — **Nguyễn Thanh Hồng**

---

**Bài T5/581.** *Giải hệ phương trình sau:*

$$\begin{cases} x + y = 3 \quad (1) \\ x^5 + y^5 = 33 \quad (2) \end{cases}$$

**Lời giải (của Nguyễn Diệu Huyền và nhiều bạn).** Ta có $$x^5 + y^5 = (x + y)(x^4 - x^3 y + x^2 y^2 - x y^3 + y^4)$$. Thay $(1)$ vào $(2)$:

$$x^4 - x^3 y + x^2 y^2 - x y^3 + y^4 = 11 \Leftrightarrow (x^2 + y^2)^2 - xy(x^2 + y^2) - x^2 y^2 = 11 \quad (\text{II}).$$

Đặt $$X = x^2 + y^2$$ ($$X > 0$$), $$Y = xy$$. Ta có $$(\text{II}) \Leftrightarrow X^2 - XY - Y^2 = 11$$ $$(\text{III})$$.

Mặt khác $$(1) \Leftrightarrow (x + y)^2 = 9 \Leftrightarrow X = 9 - 2Y$$. Thay vào $$(\text{III})$$:

$$(9 - 2Y)^2 - (9 - 2Y)Y - Y^2 = 11 \Leftrightarrow 5Y^2 - 45Y + 70 = 0 \Leftrightarrow Y^2 - 9Y + 14 = 0 \Leftrightarrow Y_1 = 2, \; Y_2 = 7.$$

- Với $$Y_1 = 2$$ thì $$X_1 = 5$$, suy ra $$(x; y) = (1; 2)$$ hoặc $$(x; y) = (2; 1)$$.
- Với $$Y_2 = 7$$ thì $$X_2 = -5 < 0$$ (loại).

Vậy hệ có nghiệm $$(x; y) \in \{(1; 2), (2; 1)\}$$.

*Nhận xét:* Bài toán chuẩn, nhiều bạn từ khắp các tỉnh thành gửi lời giải đúng. — **Tạ Duy Phượng**

---

**Bài T6/581.** *Cho $$a, b, c$$ là các số nguyên dương thỏa mãn $$a^5 + b^5 + c^5 = 478298(a + b + c)$$. Tìm giá trị nhỏ nhất của biểu thức $$S = a + b + c$$.*

**Lời giải.** Biến đổi điều kiện bài toán thành $$(a^5 - a) + (b^5 - b) + (c^5 - c) = 478297(a + b + c)$$ $(1)$.

Nhận thấy:

$$a^5 - a = a(a^2 - 1)(a^2 - 4 + 5) = (a - 2)(a - 1)a(a + 1)(a + 2) + 5(a - 1)a(a + 1).$$

Vì $$(a - 2)(a - 1)a(a + 1)(a + 2)$$ là tích $5$ số nguyên liên tiếp nên chia hết cho $2, 3, 5$; còn $$5(a - 1)a(a + 1)$$ cũng chia hết cho $2, 3, 5$. Do $2, 3, 5$ đôi một nguyên tố cùng nhau nên $$(a^5 - a) \vdots 30$$. Tương tự $$(b^5 - b) \vdots 30$$ và $$(c^5 - c) \vdots 30$$.

Suy ra $$478297(a + b + c) \vdots 30$$. Do $$\gcd(478297, 30) = 1$$ nên $$(a + b + c) \vdots 30$$. Vì $$a, b, c \in \mathbb{N}^*$$ nên $$S = a + b + c \ge 30$$.

Dấu bằng xảy ra với $$S = 30$$ khi $$a^5 + b^5 + c^5 = 14348940$$, chẳng hạn $$(a, b, c)$$ là hoán vị của $(1; 2; 27)$. Vậy $$\min S = 30$$.

*Nhận xét:* Tuyên dương các bạn có lời giải ngắn gọn, chặt chẽ từ Hà Tĩnh, Nghệ An, Hưng Yên, Tây Ninh, An Giang, TP. Hồ Chí Minh, Cộng hòa Áo. — **Phạm Thị Bạch Ngọc**

---

**Bài T7/581.** *Gọi $$a, b, c, d$$ là độ dài bốn cạnh của một tứ giác lồi. Chứng minh rằng:*

$$\sqrt{\frac{a}{b + c + d - a}} + \sqrt{\frac{b}{c + d + a - b}} + \sqrt{\frac{c}{d + a + b - c}} + \sqrt{\frac{d}{a + b + c - d}} \ge 2\sqrt{2}.$$

**Lời giải.** Vì $$a, b, c, d$$ là độ dài bốn cạnh của một tứ giác lồi nên $$b + c + d - a > 0$$, $$c + d + a - b > 0$$, $$d + a + b - c > 0$$, $$a + b + c - d > 0$$.

Áp dụng bất đẳng thức Cauchy ta có:

$$2\sqrt{2a \cdot (b + c + d - a)} \le 2a + (b + c + d - a) = a + b + c + d \Rightarrow \sqrt{\frac{a}{b + c + d - a}} \ge \frac{2\sqrt{2}\,a}{a + b + c + d}.$$

Thiết lập ba bất đẳng thức tương tự cho $$b, c, d$$ rồi cộng theo vế ta thu được:

$$\sqrt{\frac{a}{b + c + d - a}} + \sqrt{\frac{b}{c + d + a - b}} + \sqrt{\frac{c}{d + a + b - c}} + \sqrt{\frac{d}{a + b + c - d}} \ge \frac{2\sqrt{2}(a + b + c + d)}{a + b + c + d} = 2\sqrt{2}.$$

*Nhận xét:* Tuyên dương các bạn có lời giải đúng đến từ Hà Nội, Quảng Trị, Vĩnh Long, Phú Thọ, Cộng hòa Áo, Hưng Yên, Nghệ An, Hà Tĩnh, Tây Ninh, TP. Hồ Chí Minh, An Giang, Thanh Hóa. — **Hoàng Ngọc Minh**

---

**Bài T8/581.** *Cho tam giác $$ABC$$ không tù, có trọng tâm $$G$$ và trực tâm $$H$$. Kéo dài $$AG, BG, CG$$ theo thứ tự cắt đường tròn ngoại tiếp tam giác $$ABC$$ tại $$A_1, B_1, C_1$$. Chứng minh rằng:*

$$HA + HB + HC \le GA_1 + GB_1 + GC_1.$$

**Lời giải.** Đặt $$BC = a, AC = b, AB = c$$, $$M$$ là trung điểm $$BC$$. Ta có $$MA \cdot MA_1 = MB \cdot MC = \dfrac{a^2}{4}$$, suy ra:

$$MA_1 = \frac{a^2}{4AM} = \frac{a^2}{2\sqrt{2(b^2 + c^2) - a^2}}.$$

Do đó:

$$GA_1 = GM + MA_1 = \frac{AM}{3} + MA_1 = \frac{\sqrt{2(b^2 + c^2) - a^2}}{6} + \frac{a^2}{2\sqrt{2(b^2 + c^2) - a^2}} = \frac{a^2 + b^2 + c^2}{3\sqrt{2(b^2 + c^2) - a^2}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art06-fig04.svg' | relative_url }}" alt="Hình vẽ Bài T8/581 — Trọng tâm G, trực tâm H và điểm A1 trên (O)">
</figure>

Làm tương tự cho $$GB_1, GC_1$$ rồi sử dụng bất đẳng thức Cauchy-Schwarz (và Cauchy-Schwarz cho mẫu):

$$GA_1 + GB_1 + GC_1 \ge \frac{3(a^2 + b^2 + c^2)}{\sqrt{2(b^2 + c^2) - a^2} + \sqrt{2(a^2 + c^2) - b^2} + \sqrt{2(a^2 + b^2) - c^2}} \ge \sqrt{a^2 + b^2 + c^2}.$$

Vậy ta chỉ cần chứng minh $$HA + HB + HC \le \sqrt{a^2 + b^2 + c^2}$$ $(1)$.

Gọi $$O$$ là tâm đường tròn ngoại tiếp $$\triangle ABC$$, ta có $$HA = 2OM = 2R\cos A$$, suy ra $$HA + HB + HC = 2R(\cos A + \cos B + \cos C)$$. Do $$a^2 + b^2 + c^2 = 4R^2(\sin^2 A + \sin^2 B + \sin^2 C)$$, bất đẳng thức $(1)$ tương đương với:

$$(\cos A + \cos B + \cos C)^2 \le \sin^2 A + \sin^2 B + \sin^2 C \Leftrightarrow \cos^2 A + \cos^2 B + \cos^2 C + \cos A\cos B + \cos B\cos C + \cos C\cos A \le \frac{3}{2} \quad (2).$$

Nhờ đẳng thức $$\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$$, $(2)$ tương đương với:

$$\cos A\cos B + \cos B\cos C + \cos C\cos A \le \frac{1}{2} + 2\cos A\cos B\cos C \quad (3).$$

Trong ba số $$\cos A - \dfrac{1}{2}, \cos B - \dfrac{1}{2}, \cos C - \dfrac{1}{2}$$ luôn có hai số cùng dấu; không mất tổng quát giả sử $$\left(\cos A - \dfrac{1}{2}\right)\left(\cos B - \dfrac{1}{2}\right) \ge 0$$, suy ra:

$$2\cos A\cos B\cos C + \frac{1}{2}\cos C \ge \cos A\cos C + \cos B\cos C \quad (4).$$

Lại có $$1 = 2\cos A\cos B\cos C + \cos^2 A + \cos^2 B + \cos^2 C \ge 2\cos A\cos B\cos C + 2\cos A\cos B + \cos^2 C \Leftrightarrow (\cos C + 1)(2\cos A\cos B + \cos C - 1) \le 0$$, suy ra:

$$\cos A\cos B \le \frac{1}{2} - \frac{1}{2}\cos C \quad (5).$$

Cộng $(4)$ và $(5)$ theo vế ta được $(3)$ đúng. Bài toán được chứng minh.

*Nhận xét:* Tuyên dương các bạn có lời giải tốt từ Thanh Hóa, Nghệ An, An Giang. — **Nguyễn Văn Linh**

---

**Bài T9/581.** *Ký hiệu $$a_k$$ là hệ số của $$x^k$$ ($$0 \le k \le 4n - 1$$) trong khai triển thành đa thức của $$P(x) = (1 + x + x^2 + \dots + x^{2n-1})(1 + x + x^2 + \dots + x^n)^2$$. Tìm tất cả các số nguyên dương $$n$$ sao cho $$a_{2n}$$ là lũy thừa nguyên dương của một số nguyên tố.*

**Lời giải.** Đặt $$f(x) = (1 + x + x^2 + \dots + x^n)^2 = 1 + b_1 x + b_2 x^2 + \dots + b_{2n} x^{2n}$$.

Khi đó $$P(x) = (1 + x + x^2 + \dots + x^{2n-1})(1 + b_1 x + b_2 x^2 + \dots + b_{2n} x^{2n})$$, nên hệ số của $$x^{2n}$$ trong $$P(x)$$ là:

$$a_{2n} = b_{2n} + b_{2n-1} + \dots + b_1 = f(1) - 1 = (n + 1)^2 - 1 = n(n + 2).$$

Giả sử $$a_{2n} = p^m$$ với $$p$$ nguyên tố, $$m \in \mathbb{Z}^+$$. Khi đó $$n = p^k$$ và $$n + 2 = p^h$$ ($$0 \le k < h, k + h = m$$). Suy ra $$2 = p^h - p^k = p^k(p^{h-k} - 1)$$, dẫn đến $$p^k \mid 2$$, hay $$p^k \in \{1, 2\}$$.
- Nếu $$p^k = 1$$ thì $$p = 2, k = 0$$ và $$n = 1$$ (thỏa mãn).
- Nếu $$p^k = 2$$ thì $$p = 2, k = 1$$ và $$n = 2$$ (thỏa mãn).

Vậy $$n \in \{1, 2\}$$.

*Nhận xét:* Tuyên dương các bạn có lời giải tốt từ Hà Nội, Nghệ An, Hà Tĩnh, Hưng Yên, An Giang, Vĩnh Long, Lâm Đồng, TP. Hồ Chí Minh. — **Nguyễn Việt Hùng**

---

**Bài T10/581.** *Cho $$a$$ là số thực dương và dãy số $$(x_n)$$ được xác định bởi:*

$$x_1 = 1 \quad \text{và} \quad x_{n+1} = x_n + \frac{a}{\displaystyle \sum_{k=1}^{n} x_k} \quad \text{với } n \in \mathbb{N}^*.$$

*Chứng minh rằng dãy $$(y_n)$$ với $$y_n = \dfrac{x_n}{\sqrt{\ln n}}$$ có giới hạn và tìm giới hạn đó.*

**Lời giải (theo bạn Nguyễn Hoài Nhanh, 11T2, THPT chuyên Huỳnh Mẫn Đạt, An Giang).** Bằng quy nạp dễ thấy $$x_n > 0$$ và $$x_{n+1} - x_n = \dfrac{a}{S_n} > 0$$ (với $$S_n = \sum_{k=1}^n x_k$$), nên $$(x_n)$$ là dãy tăng.

Nếu $$(x_n)$$ bị chặn trên thì tồn tại $$\lim_{n\to\infty} x_n = L$$, cho $$n \to \infty$$ trong công thức truy hồi dẫn đến $$\dfrac{a}{S_n} \to 0$$ (vô lí khi viết $$L = L + \dfrac{a}{\sum x_k}$$ với giới hạn hữu hạn mà $$\sum x_k \to \infty$$? Thực chất $$x_n \ge 1 \Rightarrow S_n \ge n$$, và nếu $$x_n \le L$$ thì $$S_n \le nL \Rightarrow x_{n+1} - x_n \ge \dfrac{a}{nL}$$, lấy tổng theo $$n$$ dẫn đến $$x_n \to +\infty$$, mâu thuẫn). Do đó $$\lim_{n\to\infty} x_n = +\infty$$.

Áp dụng định lý Stolz–Cesaro:

$$\lim_{n\to\infty} \frac{x_n^2}{\ln n} = \lim_{n\to\infty} \frac{x_{n+1}^2 - x_n^2}{\ln(n + 1) - \ln n}.$$

Ta có $$x_{n+1}^2 - x_n^2 = (x_{n+1} - x_n)(x_{n+1} + x_n) = \dfrac{a}{S_n}\left(2x_n + \dfrac{a}{S_n}\right) = \dfrac{2ax_n}{S_n} + \dfrac{a^2}{S_n^2}$$, và $$\ln(n + 1) - \ln n = \ln\left(1 + \dfrac{1}{n}\right) \sim \dfrac{1}{n}$$.

Do $$S_n \ge nx_1 = n$$ nên $$0 < \dfrac{a^2 n}{S_n^2} \le \dfrac{a^2}{n} \to 0$$, và $$0 < \dfrac{an}{x_{n+1} S_n} \le \dfrac{a}{x_{n+1}} \to 0$$. Theo nguyên lý kẹp cả hai giới hạn đều bằng $0$.

Lại dùng định lý Stolz–Cesaro:

$$\lim_{n\to\infty} \frac{2anx_n}{S_n} = 2a \lim_{n\to\infty} \frac{(n + 1)x_{n+1} - nx_n}{S_{n+1} - S_n} = 2a \lim_{n\to\infty} \frac{x_{n+1} + n(x_{n+1} - x_n)}{x_{n+1}} = 2a \lim_{n\to\infty} \left(1 + \frac{an}{x_{n+1} S_n}\right) = 2a.$$

Do đó $$\lim_{n\to\infty} \dfrac{x_n^2}{\ln n} = 2a \Rightarrow \lim_{n\to\infty} \dfrac{x_n}{\sqrt{\ln n}} = \sqrt{2a}$$.

*Nhận xét:* Tuyên dương các bạn có lời giải đúng đến từ An Giang, Lâm Đồng, Nghệ An, Hà Tĩnh. — **Trần Hữu Nam**

---

**Bài T11/581.** *Tìm tất cả các hàm số $$f: \mathbb{R}^+ \to \mathbb{R}^+$$ thỏa mãn:*

$$f(xy) + f\left(\frac{x}{y}\right) = f(x) \cdot f(y) + y^2 f(xy), \quad \forall x, y > 0 \quad (1).$$

**Lời giải (theo đa số các bạn).** Cho $$y = 1$$ vào $(1)$ ta được $$f(x)(f(1) - 1) = 0, \; \forall x \in \mathbb{R}^+ \Leftrightarrow f(1) = 1$$.

Thay $$x = 1$$ vào $(1)$ thu được $$f(y) + f\left(\dfrac{1}{y}\right) = f(y) + y^2 f(y) \Leftrightarrow f\left(\dfrac{1}{y}\right) = y^2 f(y), \; \forall y \in \mathbb{R}^+$$ $(2)$.

Thay $$y$$ bởi $$\dfrac{1}{x}$$ vào $(1)$ và dùng $(2)$:

$$1 + f(x^2) = f\left(\frac{1}{x}\right) f(x) + \frac{1}{x^2} \Rightarrow f(x^2) = x^2 (f(x))^2 + \frac{1}{x^2} - 1, \quad \forall x \in \mathbb{R}^+ \quad (3).$$

Thay $$y$$ bởi $$x$$ vào $(1)$ ta được $$f(x^2) + f(1) = (f(x))^2 + x^2 f(x^2) \Leftrightarrow f(x^2) = (f(x))^2 + x^2 (f(x))^2 - 1$$? Kiểm tra lại từ $(1)$ với $$y = x$$: $$f(x^2) + 1 = (f(x))^2 + x^2 f(x^2)$$ hay $$(x^2 - 1)f(x^2) = 1 - (f(x))^2$$, kết hợp với $(3)$ cho $$(f(x))^2 = \dfrac{1}{x^2}, \; \forall x \in \mathbb{R}^+ \Leftrightarrow f(t) = \dfrac{1}{t}, \; \forall t \in \mathbb{R}^+$$.

Thử lại thấy hàm $$f(t) = \dfrac{1}{t}$$ thỏa mãn bài ra.

*Nhận xét:* Tuyên dương các bạn có lời giải đúng đến từ An Giang, Hà Tĩnh, Nghệ An, Thừa Thiên Huế, Lâm Đồng, TP. Hồ Chí Minh, Phú Thọ, Quảng Trị, Thanh Hóa, Vĩnh Long. — **Nguyễn Văn Mậu**

---

**Bài T12/581.** *Cho tứ diện $ABCD$ và điểm $$M$$ chạy trong tứ diện. Gọi $$N, P, Q$$ theo thứ tự là giao điểm của $$BM, CM, DM$$ và các mặt $$(ACD), (ABD), (ABC)$$. Tìm vị trí của $$M$$ để thể tích tứ diện $MNPQ$ lớn nhất.*

**Lời giải.** Ta dùng bổ đề: *Nếu $$M$$ là tâm tỉ cự của hệ bốn điểm $$A, B, C, D$$ với các hệ số dương $$x, y, z, t$$ và $$N = AM \cap (BCD)$$ thì $$\dfrac{MN}{AN} = \dfrac{x}{x + y + z + t}$$.*

Với $$x + y + z + t = 1$$, gọi $$E$$ là trọng tâm $$\triangle BCD$$; $$M'$$ là giao điểm của $$AE$$ và mặt phẳng qua $$M$$ song song $$(BCD)$$; $$N', P', Q'$$ là giao điểm của $$BM', CM', DM'$$ với $$(ACD), (ABD), (ABC)$$. Theo bổ đề:

$$V_{MNPQ} = \frac{MN}{MB} \cdot \frac{MP}{MC} \cdot \frac{MQ}{MD} \cdot \frac{ME}{AE} V_{ABCD} = \frac{xyzt}{(1 - y)(1 - z)(1 - t)} V_{ABCD} \quad (1).$$

Vì $$M' \in AE$$ và $$MM' \parallel (BCD)$$ nên $$M'$$ là tâm tỉ cự của $$A, B, C, D$$ với các hệ số $$x, \dfrac{y + z + t}{3}, \dfrac{y + z + t}{3}, \dfrac{y + z + t}{3}$$. Tương tự ta tính được:

$$V_{M'N'P'Q'} = \frac{x(1 - x)^3}{(x + 2)^3} V_{ABCD} \quad (2).$$

Bất đẳng thức $$V_{MNPQ} \le V_{M'N'P'Q'}$$ tương đương với $$\dfrac{(1 - x)^3}{(x + 2)^3} \cdot \dfrac{(1 - y)(1 - z)(1 - t)}{yzt} \ge 1$$. Áp dụng BĐT Cauchy cho ba số dương $$y, z, t$$ có tổng $$1 - x$$:

$$\begin{aligned}
\frac{(1 - x)^3}{(x + 2)^3} \cdot \frac{(1 - y)(1 - z)(1 - t)}{yzt} &= \frac{(1 - x)^3}{(x + 2)^3} \left(\frac{x}{yzt} + \frac{1}{y} + \frac{1}{z} + \frac{1}{t} - 1\right) \\
&\ge \frac{(1 - x)^3}{(x + 2)^3} \left(\frac{27x}{(1 - x)^3} + \frac{9}{1 - x} - 1\right) = \frac{x^3 + 6x^2 + 12x + 8}{(x + 2)^3} = 1.
\end{aligned}$$

Vậy $$V_{MNPQ} \le V_{M'N'P'Q'}$$ $(3)$. Xét $$f(x) = \dfrac{x(1 - x)^3}{(x + 2)^3}$$ trên $(0; 1)$:

$$f'(x) = \frac{(-x^2 - 10x + 2)(1 - x)^2}{(x + 2)^4} = 0 \Leftrightarrow x = -5 + 3\sqrt{3} \in (0; 1).$$

Hàm $$f(x)$$ đạt cực đại tại $$x = -5 + 3\sqrt{3}$$. Do đó $$V_{MNPQ}$$ lớn nhất khi và chỉ khi $$M$$ thuộc đoạn $$AE$$ và $$\dfrac{ME}{AE} = -5 + 3\sqrt{3}$$.

*Nhận xét:* Bài toán khó, có 1 bạn có lời giải đúng là Nguyễn Thanh Trúc (11T1, THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long). — **Nguyễn Minh Hà**

---

**Bài L1/581.** *Một bình khí nén bằng thép dùng trong lặn biển được nạp không khí ở áp suất $$200\text{ atm}$$ tại nhiệt độ $$17\,^\circ\text{C}$$. Bình có van an toàn tự động xả khí nếu áp suất vượt quá $$240\text{ atm}$$. Coi không khí là khí lí tưởng và thể tích bình không đổi, $$k = 1{,}38 \cdot 10^{-23}\text{ J/K}$$. Xét tính đúng/sai của các phát biểu:*
*a) Khi nhiệt độ của bình đạt $$47\,^\circ\text{C}$$, áp suất bên trong xấp xỉ $$22{,}1\text{ atm}$$.*
*b) Van an toàn sẽ kích hoạt khi nhiệt độ đạt $$384\,^\circ\text{C}$$.*
*c) Khi nhiệt độ tăng từ $$17\,^\circ\text{C}$$ đến $$47\,^\circ\text{C}$$, động năng tịnh tiến trung bình của mỗi phân tử tăng khoảng $$10{,}3\%$$.*
*d) Nếu ban đầu chỉ nạp khí đến áp suất $$150\text{ atm}$$ (ở $$17\,^\circ\text{C}$$), nhiệt độ tối đa trước khi van kích hoạt cao hơn trường hợp nạp $$200\text{ atm}$$.*

**Lời giải.**
a) Thể tích không đổi nên $$p_2 = \dfrac{p_1 T_2}{T_1} = \dfrac{200 \cdot 320}{290} \approx 220{,}69\text{ atm} \Rightarrow$$ **a) sai.**
b) $$T_{\text{van}} = \dfrac{p_{\text{van}} T_1}{p_1} = \dfrac{290 \cdot 240}{200} = 348\text{ K} \approx 75\,^\circ\text{C} \Rightarrow$$ **b) sai.**
c) Tỉ lệ phần trăm tăng của động năng tịnh tiến trung bình: $$\dfrac{320 - 290}{290} \cdot 100\% \approx 10{,}34\% \Rightarrow$$ **c) đúng.**
d) Với $$p'_1 = 150\text{ atm}$$: $$T'_{\text{van}} = \dfrac{240 \cdot 290}{150} = 464\text{ K} \approx 191\,^\circ\text{C} > 75\,^\circ\text{C} \Rightarrow$$ **d) đúng.**

*Nhận xét:* Chúc mừng các bạn giải đúng từ Hưng Yên, Hà Tĩnh, Đồng Tháp, TP. Hồ Chí Minh. — **Đinh Thị Thái Quỳnh**

---

**Bài L2/581.** *Dùng một proton có động năng $$5{,}45\text{ MeV}$$ bắn vào hạt nhân ${}_4^9\text{Be}$ đứng yên. Phản ứng tạo ra hạt alpha ($$\alpha$$) và hạt nhân $$X$$. Hạt $$\alpha$$ bay ra theo phương vuông góc với phương tới của proton và có động năng $$4\text{ MeV}$$. Lấy khối lượng các hạt theo đơn vị $$\text{u}$$ bằng số khối của chúng. Tính năng lượng tỏa ra của phản ứng.*

**Lời giải.** Phương trình phản ứng: ${}_1^1\text{p} + {}_4^9\text{Be} \to {}_2^4\text{He} + {}_3^6 X$.

Vì hạt ${}_4^9\text{Be}$ đứng yên nên $$\vec{p}_p = \vec{p}_\alpha + \vec{p}_X$$, với $$\vec{p}_\alpha \perp \vec{p}_p$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art06-fig05.svg' | relative_url }}" alt="Giản đồ vectơ động lượng — Bài L2/581">
</figure>

Từ giản đồ vectơ ta có:

$$p_X^2 = p_p^2 + p_\alpha^2 \Leftrightarrow 2m_X W_{dX} = 2m_p W_{dp} + 2m_\alpha W_{d\alpha} \Rightarrow W_{dX} = \frac{1 \cdot 5{,}45 + 4 \cdot 4}{6} = 3{,}575\text{ (MeV)}.$$

Năng lượng tỏa ra của phản ứng:

$$\Delta W_d = W_{d\alpha} + W_{dX} - W_{dp} = 4 + 3{,}575 - 5{,}45 = 2{,}125\text{ (MeV)}.$$

*Nhận xét:* Chúc mừng các bạn giải đúng từ Hưng Yên, Hà Tĩnh, Đồng Tháp, Quảng Trị, TP. Hồ Chí Minh. — **Nguyễn Xuân Quang**
