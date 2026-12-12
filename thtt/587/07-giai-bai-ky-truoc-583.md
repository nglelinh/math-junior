---
layout: thtt_article
title: "Giải bài kì trước (Kỳ 583 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-583"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 587
month: 5
year: 2026
magazine_pages: "25–34"
pages: "25–34"
lang: vi
permalink: /thtt/587/giai-bai-ky-truoc-583/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/583

*Một ổ khóa có tổ hợp số là một số nguyên dương có bốn chữ số. Chữ số đầu tiên là $$4$$ và tổ hợp bốn chữ số này chia hết cho $$45$$. Hỏi có bao nhiêu tổ hợp khác nhau có thể có?*

**Lời giải.** Gọi tổ hợp số là số gồm bốn chữ số thỏa mãn yêu cầu đề bài là $$\overline{4abc}$$ thì $$4000 \le \overline{4abc} \le 4999$$, trong đó $$a, b, c$$ là các chữ số thập phân. Để thỏa mãn yêu cầu đề bài thì $$\overline{4abc} = 45n$$ với $$n$$ là số nguyên dương. Ta thấy số $$4005 = 45 \cdot 89$$ là số nhỏ nhất trong các số lớn hơn $$3999$$ mà chia hết cho $$45$$, còn số $$4995 = 45 \cdot 111$$ là số lớn nhất trong các số nhỏ hơn $$5000$$ mà chia hết cho $$45$$, suy ra $$89 \le n \le 111$$. Từ đó $$n = 111 - 89 + 1 = 23$$. Vậy có $$23$$ tổ hợp số gồm bốn chữ số thỏa mãn yêu cầu đề bài.

*Nhận xét.* Các bạn gửi lời giải bài này về Tòa soạn đều viết dài hơn cách trên, khi xét các số $$\overline{4abc}$$ chia hết cho $$5$$, tức là có dạng $$\overline{4ab0}$$ hoặc $$\overline{4ab5}$$, rồi xét các số đó chia hết cho $$9$$, tức là $$a + b$$ chia hết cho $$5$$ hoặc $$a + b$$ chia hết cho $$9$$ với điều kiện $$0 \le a + b \le 18$$. Có $$9$$ bạn đọc tại Phú Thọ, Nghệ An, Đà Nẵng, Quảng Ngãi và TP. Hồ Chí Minh gửi lời giải đúng.

*Nguyễn Việt Hải*

## Bài T2/583

*Cho tam giác $$ABC$$ có $$\widehat{BAC} = 125^\circ$$ và $$\widehat{ACB} = 30^\circ$$. Lấy điểm $$D$$ sao cho $$A$$ và $$D$$ nằm về hai phía của đường thẳng $$BC$$, ngoài ra $$\widehat{BAD} = 40^\circ$$, $$\widehat{CBD} = 75^\circ$$. Tính số đo của góc $$\widehat{ADC}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T2/583">
</figure>

**Lời giải.** Từ giả thiết, dễ thấy $$\widehat{ABC} = 25^\circ$$, $$\widehat{CAD} = 85^\circ$$ và $$\widehat{ABD} = 100^\circ$$. Tam giác $$ABD$$ có $$\widehat{BAD} = 40^\circ$$ và $$\widehat{ABD} = 100^\circ$$ nên $$\widehat{ADB} = \widehat{BAD} = 40^\circ$$. Do đó tam giác $$ABD$$ cân tại $$B$$, suy ra $$BA = BD$$.

Vì $$\widehat{ACB} = 30^\circ < 60^\circ$$ nên tồn tại điểm $$I$$ sao cho $$A$$ và $$I$$ nằm về hai phía của đường thẳng $$BC$$, ngoài ra tam giác $$ACI$$ đều. Do $$AC = IC$$ và $$\widehat{ACB} = \widehat{ICB}$$ ($$= 30^\circ$$) nên dễ thấy $$\triangle ABC = \triangle IBC$$ (c.g.c), suy ra $$BA = BI = BD$$. Ta cũng có $$\widehat{ABC} = \widehat{IBC} = 25^\circ$$ nên $$\widehat{ABI} = 50^\circ$$. Kết hợp $$\widehat{ABD} = 100^\circ$$ suy ra $$\widehat{ABI} = \widehat{DBI}$$ ($$= 50^\circ$$).

Từ đó dễ thấy $$\triangle ABI = \triangle DBI$$ (c.g.c), suy ra $$IA = ID = IC$$. Dẫn đến tam giác $$ICD$$ cân tại $$I$$.

Các tam giác $$ABI, DBI$$ cùng cân tại $$B$$ và có $$\widehat{ABI} = \widehat{DBI} = 50^\circ$$ nên $$\widehat{BIA} = \widehat{BID} = 65^\circ$$. Suy ra $$\widehat{AID} = 130^\circ$$. Kết hợp $$\widehat{AIC} = 60^\circ$$ suy ra $$\widehat{CID} = 170^\circ$$. Tam giác $$ICD$$ cân tại $$I$$ và có $$\widehat{CID} = 170^\circ$$ nên $$\widehat{ICD} = 5^\circ$$, suy ra $$\widehat{ACD} = 65^\circ$$.

Vậy trong tam giác $$ACD$$ có $$\widehat{CAD} = 85^\circ$$ và $$\widehat{ACD} = 65^\circ$$ nên $$\widehat{ADC} = 30^\circ$$.

*Nhận xét.* Một số bạn gửi bài đến Tòa soạn có lời giải tốt và giống với cách giải trên của tác giả. Tuyên dương $$6$$ bạn đọc tại Quảng Ngãi và Nghệ An có lời giải tốt.

*Trần Thị Kim Thanh*

## Bài T3/583

*Tìm số nguyên dương $$n$$ sao cho tồn tại các số nguyên dương $$a, b$$ thỏa mãn đồng thời các điều kiện:*

i) $$0 \le b \le 9$$.
ii) $$3^n = 10a + b$$.
iii) $$|ab - 12|$$ là số chính phương.

**Lời giải.** Giả sử có các số nguyên dương $$n, a, b$$ thỏa mãn yêu cầu bài toán. Do $$a, b$$ là số nguyên dương nên $$3^n = 10a + b > 10 \Rightarrow n \ge 3$$.

- Xét $$n = 3$$, khi đó $$10a + b = 27$$ nên $$b = 7$$ và $$a = 2$$. Có $$\vert ab - 12\vert = 2$$ không là số chính phương nên loại khả năng này.
- Xét $$n = 4$$, khi đó $$10a + b = 81$$ nên $$b = 1$$ và $$a = 8$$. Có $$\vert ab - 12\vert = 4$$ là số chính phương nên chọn $$n = 4$$.
- Xét $$n \ge 5$$, khi đó $$a = \dfrac{3^n - b}{10} \ge \dfrac{3^5 - 9}{10} \Rightarrow a \ge 24$$. Kết hợp điều kiện $$b$$ là số nguyên dương suy ra $$ab \ge 24$$, do đó $$\vert ab - 12\vert = ab - 12$$ là số chính phương. Đặt $$ab - 12 = c^2$$, với $$c$$ là số nguyên dương.

Vì $$n$$ là số nguyên dương và $$3^n = 10a + b$$ nên $$a \equiv -b \pmod{3}$$, suy ra $$ab - 12 \equiv -b^2 \pmod{3}$$ hay $$c^2 \equiv -b^2 \pmod{3}$$. Do $$3^n$$ có chữ số tận cùng là $$1, 3, 7$$ hoặc $$9$$; $$0 < b \le 9$$ và $$3^n = 10a + b \Rightarrow b \in \{1; 3; 7; 9\}$$.

- Nếu $$b = 1$$ hoặc $$b = 7$$ thì $$-b^2 \equiv 2 \pmod{3} \Rightarrow c^2 \equiv 2 \pmod{3}$$, điều này vô lí nên loại khả năng này.
- Nếu $$b = 3$$ hoặc $$b = 9$$ thì $$-b^2 \equiv 0 \pmod{9}$$. Mặt khác $$3^n \equiv 0 \pmod{9} \Rightarrow 10a + b \equiv 0 \pmod{9} \Rightarrow a \equiv -b \pmod{9} \Rightarrow ab - 12 \equiv -b^2 - 12 \pmod{9}$$ hay $$ab - 12 \equiv 6 \pmod{9}$$, điều này vô lí vì số chính phương chia cho $$9$$ chỉ có thể dư $$0, 1, 4$$ hoặc $$7$$ nên loại khả năng này. Do đó khi $$n \ge 5$$ thì không có số nguyên dương $$a, b$$ nào thỏa mãn yêu cầu bài toán.

Vậy $$n = 4$$ thì có $$a = 8, b = 1$$ thỏa mãn yêu cầu bài toán.

*Nhận xét.* Ngoài cách làm trên, các bạn có thể tính $$a = \dfrac{3^n - b}{10}$$ rồi thay vào điều kiện $$\vert ab - 12\vert = c^2$$ để giải phương trình nghiệm nguyên $$\vert(3^n - b)b - 120\vert = 10c^2$$ với $$b \in \{1; 3; 7; 9\}$$. Tuyên dương $$6$$ bạn đọc tại Cộng hòa Áo, Lâm Đồng, Nghệ An và Hà Nội có lời giải tốt.

*Trịnh Hoài Dương*

## Bài T4/583

*Cho tam giác nhọn $$ABC$$ nội tiếp đường tròn $$(O)$$. Hai đường cao $$BE, CF$$ cắt nhau tại $$H$$. Đường thẳng $$AH$$ cắt đường tròn $$(O)$$ tại $$K$$ ($$K$$ khác $$A$$). Đường tròn ngoại tiếp tam giác $$CHK$$ cắt $$AC$$ tại $$I$$ ($$I$$ khác $$C$$). Gọi $$D$$ là trung điểm của $$AI$$. Chứng minh các điểm $$D, F, K, C$$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T4/583">
</figure>

**Lời giải.**

**Cách 1.** Gọi $$M$$ là trung điểm của $$AH$$. Ta có $$MD \parallel HI$$. Vì tứ giác $$BCEF, CKHI$$ nội tiếp, ta có:

$$\widehat{ADM} = \widehat{AIH} = \widehat{HKC} = \widehat{CBA} = \widehat{AEF}.$$

Vậy tứ giác $$DCKM$$ nội tiếp $$(1)$$ và $$MD \parallel HI \parallel EF$$. Lại có tứ giác $$AFHE$$ nội tiếp, ta có:

$$\widehat{MFH} = \widehat{MHF} = \widehat{AEF} = \widehat{CKM}.$$

Từ đó suy ra tứ giác $$MFKC$$ nội tiếp $$(2)$$. Từ $$(1)$$ và $$(2)$$ suy ra tứ giác $$DFKC$$ nội tiếp.

**Cách 2.** Gọi $$N$$ là giao điểm của $$AH$$ với $$BC$$. Ta có $$\widehat{CBK} = \widehat{CAK} = \widehat{CBH}$$. Suy ra $$BC$$ là trung trực của $$HK$$. Do đó $$N$$ là trung điểm của $$HK$$. Sử dụng phương tích cho các tứ giác nội tiếp $$BCEF, ACNF$$ ta có:

$$HF \cdot HC = HN \cdot HA = HM \cdot HK.$$

Từ đó suy ra tứ giác $$MFKC$$ nội tiếp. Mặt khác, tứ giác $$CKHI$$ nội tiếp, ta có $$AI \cdot AC = AH \cdot AK$$, suy ra $$2AD \cdot AC = 2AM \cdot AK$$. Do $$AD \cdot AC = AM \cdot AK$$, suy ra tứ giác $$DMKC$$ nội tiếp. Từ đó suy ra $$C, D, M, F, K$$ cùng thuộc một đường tròn, nên $$DFKC$$ là tứ giác nội tiếp.

*Nhận xét.* Tuyên dương $$7$$ bạn đọc tại TP. Hồ Chí Minh, Lâm Đồng, Nghệ An, Thanh Hóa, Cộng hòa Áo và Hà Nội có lời giải tốt.

*Nguyễn Thanh Hồng*

## Bài T5/583

*Cho $$a, b, c$$ là các số thực dương thỏa mãn $$ab + bc + ca = 3abc$$. Chứng minh rằng:*

$$\frac{1}{a^4 + b + c} + \frac{1}{b^4 + c + a} + \frac{1}{c^4 + a + b} \le 1.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy, ta có:

$$a^4 + b + c \ge 3\sqrt[3]{a^4bc}; \qquad \frac{1}{\sqrt[3]{a^4bc}} = \sqrt[3]{\frac{1}{a^2} \cdot \frac{1}{ab} \cdot \frac{1}{ac}} \le \frac{1}{3}\left(\frac{1}{a^2} + \frac{1}{ab} + \frac{1}{ac}\right).$$

Do đó:

$$\frac{1}{a^4 + b + c} \le \frac{1}{3\sqrt[3]{a^4bc}} \le \frac{1}{9}\left(\frac{1}{a^2} + \frac{1}{ab} + \frac{1}{ac}\right).$$

Tương tự ta có:

$$\frac{1}{b^4 + c + a} \le \frac{1}{9}\left(\frac{1}{b^2} + \frac{1}{bc} + \frac{1}{ab}\right); \qquad \frac{1}{c^4 + a + b} \le \frac{1}{9}\left(\frac{1}{c^2} + \frac{1}{ca} + \frac{1}{bc}\right).$$

Cộng theo vế ba bất đẳng thức trên ta thu được:

$$\frac{1}{a^4 + b + c} + \frac{1}{b^4 + c + a} + \frac{1}{c^4 + a + b} \le \frac{1}{9}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 = \left(\frac{ab + bc + ca}{3abc}\right)^2 = 1.$$

Chứng minh hoàn tất.

*Nhận xét.* Ngoài cách giải trên, đa số các bạn đánh giá $$\dfrac{1}{a^4 + b + c} \le \dfrac{1}{3a}$$ (với giả thiết viết lại dưới dạng $$\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$$) hoặc dùng bất đẳng thức Bunyakovsky. Có nhiều bạn đọc tại TP. Hồ Chí Minh, Cộng hòa Áo, Thanh Hóa, Vĩnh Long, Phú Thọ, Nghệ An, Đà Nẵng, Lâm Đồng, Hà Nội và Thái Bình gửi lời giải đúng.

*Hoàng Ngọc Minh*

## Bài T6/583

*Giải phương trình*

$$\sqrt[3]{1 - 4x + 3x^2} + \sqrt[3]{1 - 5x + 2x^2} = 2 - x + x^4 \quad (*).$$

**Lời giải.**

- Với $$x \ge 1$$ thì $$x - 1 \ge 0$$ và $$x^3 + x^2 + x - 2 > 0$$. Ta xét:

$$x^3 - (1 - 4x + 3x^2) = (x - 1)^3 + x > 0 \Rightarrow 1 - 4x + 3x^2 < x^3 \Rightarrow \sqrt[3]{1 - 4x + 3x^2} < x \quad (1).$$

$$x^3 - (1 - 5x + 2x^2) = x(1 - x)^2 + 4x - 1 > 0 \Rightarrow 1 - 5x + 2x^2 < x^3 \Rightarrow \sqrt[3]{1 - 5x + 2x^2} < x \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\text{VT}(*) < x + x = 2x$$. Mặt khác $$\text{VP}(*) = 2 - x + x^4 = (x^4 - 3x + 2) + 2x = (x - 1)(x^3 + x^2 + x - 2) + 2x \ge 2x$$. Từ đó $$\text{VT}(*) < 2x \le \text{VP}(*)$$. Vậy phương trình $$(*)$$ không có nghiệm với $$x \ge 1$$.

- Xét $$x < 1$$: Biến đổi phương trình $$(*)$$ như sau:

$$\begin{aligned}
(*) &\Leftrightarrow \left(\sqrt[3]{1 - 4x + 3x^2} - (1 - x)\right) + \left(\sqrt[3]{1 - 5x + 2x^2} - (1 - x)\right) = x^4 + x \\
&\Leftrightarrow \frac{1 - 4x + 3x^2 - (1 - x)^3}{A} + \frac{1 - 5x + 2x^2 - (1 - x)^3}{B} = x^4 + x
\end{aligned}$$

với $$A = \sqrt[3]{(1 - 4x + 3x^2)^2} + \sqrt[3]{1 - 4x + 3x^2}(1 - x) + (1 - x)^2$$ và $$B = \sqrt[3]{(1 - 5x + 2x^2)^2} + \sqrt[3]{1 - 5x + 2x^2}(1 - x) + (1 - x)^2$$.

$$\begin{aligned}
&\Leftrightarrow \frac{x^3 - x}{A} + \frac{x^3 - x^2 - 2x}{B} = x^4 + x \\
&\Leftrightarrow \frac{x(x + 1)(x - 1)}{A} + \frac{x(x + 1)(x - 2)}{B} - x(x + 1)(x^2 - x + 1) = 0 \\
&\Leftrightarrow x(x + 1)\left(\frac{x - 1}{A} + \frac{x - 2}{B} - (x^2 - x + 1)\right) = 0 \quad (**).
\end{aligned}$$

Nhận thấy, với $$x < 1$$ thì $$x - 1 < 0$$; $$x - 2 < 0$$;

$$A = \left(\sqrt[3]{1 - 4x + 3x^2} + \frac{1}{2}(1 - x)\right)^2 + \frac{3}{4}(1 - x)^2 > 0;$$

$$B = \left(\sqrt[3]{1 - 5x + 2x^2} + \frac{1}{2}(1 - x)\right)^2 + \frac{3}{4}(1 - x)^2 > 0;$$

$$x^2 - x + 1 = \left(x - \frac{1}{2}\right)^2 + \frac{3}{4} > 0 \Rightarrow -(x^2 - x + 1) < 0.$$

Do đó $$\dfrac{x - 1}{A} + \dfrac{x - 2}{B} - (x^2 - x + 1) < 0$$ với $$x < 1$$. Từ đó $$(**) \Leftrightarrow x(x + 1) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = -1 \end{array}\right.$$ (thỏa mãn).

Vậy phương trình $$(*)$$ có hai nghiệm là $$x = 0$$ và $$x = -1$$.

*Nhận xét.* Tuyên dương $$7$$ bạn đọc tại Hưng Yên, Hà Tĩnh, Quảng Trị, Vĩnh Long, TP. Hồ Chí Minh và Cộng hòa Áo có lời giải tốt.

*Phạm Thị Bạch Ngọc*

## Bài T7/583

*Cho dãy số $$(u_n)$$ xác định bởi:*

$$\begin{cases}
u_1 = 2 \\
u_n = \dfrac{2n + 1}{2n}u_{n-1} + \dfrac{n}{n + 1}, \quad n \in \mathbb{N},\; n \ge 2.
\end{cases}$$

*Chứng minh rằng $$u_{2025} > 2026$$.*

**Lời giải.**

**Cách 1.** Do $$\dfrac{2n + 1}{2n} > 1$$ và $$\dfrac{n}{n + 1} > 0$$ nên $$u_n > u_{n-1}$$, $$\forall n \in \mathbb{N}, n \ge 2$$, do đó $$(u_n)$$ là dãy tăng. Mà $$u_n = \dfrac{2n + 1}{2n}u_{n-1} + \dfrac{n}{n + 1}$$, do đó:

$$u_n - u_{n-1} = \frac{1}{2n}u_{n-1} + \frac{n}{n + 1} \ge \frac{1}{2n} \cdot 2 + 1 - \frac{1}{n + 1} = 1 + \left(\frac{1}{n} - \frac{1}{n + 1}\right).$$

Cho $$n$$ lần lượt các giá trị $$2, 3, 4, \dots, 2025$$ rồi cộng các bất đẳng thức theo vế ta được:

$$u_{2025} - u_1 \ge 2024 + \left(\frac{1}{2} - \frac{1}{2026}\right) = 2024 + \frac{1012}{2026} > 2024.$$

Vậy $$u_{2025} > 2024 + u_1 = 2026$$ (đpcm).

**Cách 2.** Ta chứng minh bằng quy nạp rằng $$u_n > n + 1$$ $$(1)$$ với mọi $$n \in \mathbb{N}, n \ge 2$$.

Với $$n = 2$$ ta có $$u_2 = \dfrac{2 \cdot 2 + 1}{2 \cdot 2} \cdot 2 + \dfrac{2}{2 + 1} = \dfrac{19}{6} > 2 + 1$$. Vậy $$(1)$$ đúng với $$n = 2$$.

Giả sử $$(1)$$ đúng với $$n = k$$ ($$k \in \mathbb{N}, k \ge 2$$), tức là $$u_k > k + 1$$. Ta có:

$$u_{k+1} = \frac{2(k + 1) + 1}{2(k + 1)}u_k + \frac{k + 1}{k + 2} > \frac{2k + 3}{2(k + 1)}(k + 1) + \frac{k + 1}{k + 2} = \frac{2k + 3}{2} + \frac{k + 1}{k + 2} = k + 2 + \frac{k}{2(k + 2)} > k + 2.$$

Vậy $$(1)$$ đúng với $$n = k + 1$$. Theo nguyên lý quy nạp thì $$(1)$$ đúng với mọi $$n \in \mathbb{N}, n \ge 2$$. Với $$n = 2025$$ thì $$u_{2025} > 2026$$.

*Nhận xét.* Bài toán không khó nên hầu hết các bạn tham gia đều có lời giải đúng theo cách 2. Rất nhiều bạn đọc trên toàn quốc (Phú Thọ, Lào Cai, Hưng Yên, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Lâm Đồng, TP. Hồ Chí Minh, An Giang, Đồng Tháp, Tây Ninh, Vĩnh Long) đã gửi lời giải đúng.

*Trần Hữu Nam*

## Bài T8/583

*Cho hai đường tròn $$(I), (J)$$ cắt nhau tại hai điểm $$A, B$$, trong đó $$I, J$$ nằm về hai phía của đường thẳng $$AB$$ và $$IJ > AB$$. Tiếp tuyến của $$(I)$$ tại $$B$$ cắt $$(J)$$ tại điểm thứ hai là $$D$$. Tiếp tuyến của $$(J)$$ tại $$B$$ cắt $$(I)$$ tại điểm thứ hai là $$C$$. Đường thẳng $$CI$$ cắt $$(I)$$ tại $$P$$ ($$P$$ khác $$C$$), đường thẳng $$DJ$$ cắt $$(J)$$ tại $$Q$$ ($$Q$$ khác $$D$$).*

a) *Chứng minh $$B$$ là tâm đường tròn nội tiếp tam giác $$APQ$$.*

b) *Gọi $$K$$ là trung điểm của $$PQ$$. Chứng minh rằng $$KB \perp CD$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Bài T8/583">
</figure>

**Lời giải.** a) Ta có $$BD$$ là tiếp tuyến của $$(I)$$ nên $$\widehat{DBI} = 90^\circ$$. Mà $$\widehat{DBQ} = 90^\circ$$ nên $$I, B, Q$$ thẳng hàng. Chứng minh tương tự, $$J, B, P$$ thẳng hàng. Từ đó:

$$\widehat{PAB} = \frac{1}{2}\widehat{PIB} = 90^\circ - \widehat{IBP} = 90^\circ - \widehat{JBQ} = \frac{1}{2}\widehat{BJQ} = \widehat{BAQ}.$$

Ta thu được $$AB$$ là đường phân giác của $$\widehat{PAQ}$$, đồng thời $$\widehat{PAQ} = 2\widehat{PAB} = \widehat{PIQ}$$. Suy ra $$I$$ nằm trên đường tròn ngoại tiếp tam giác $$APQ$$. Mà $$IA = IP$$ nên $$QI$$ là đường phân giác của $$\widehat{AQP}$$. Vậy $$B$$ là tâm đường tròn nội tiếp của tam giác $$APQ$$.

b) **Cách 1.** $$CD$$ cắt lại $$(I), (J)$$ theo thứ tự tại $$M, N$$. Ta có $$\widehat{BMN} = \widehat{IPB} = \widehat{IBP} = \widehat{JBQ} = \widehat{JQB} = \widehat{BNM}$$ nên $$BM = BN$$. Suy ra $$B$$ nằm trên đường trung trực của $$MN$$. Mà $$\widehat{PMN} = \widehat{QNM} = 90^\circ$$ nên $$PMNQ$$ là hình thang vuông. Suy ra $$B$$ nằm trên đường trung bình của hình thang vuông $$PMNQ$$. Suy ra $$BK \perp MN$$ hay $$BK \perp CD$$.

**Cách 2.** $$BK \perp CD$$ khi và chỉ khi $$\overrightarrow{BK} \cdot \overrightarrow{CD} = 0$$. Điều này tương đương $$\dfrac{1}{2}(\overrightarrow{BP} + \overrightarrow{BQ}) \cdot (\overrightarrow{CB} + \overrightarrow{BD}) = 0$$. Chú ý rằng $$BP \perp BC, BQ \perp BD$$ nên ta cần chứng minh $$\overrightarrow{BP} \cdot \overrightarrow{BD} = \overrightarrow{BQ} \cdot \overrightarrow{BC}$$.

Do $$(\overrightarrow{BP}, \overrightarrow{BD}) = 90^\circ + \widehat{CBD} = (\overrightarrow{BQ}, \overrightarrow{BC})$$ nên ta chỉ cần chứng minh $$BP \cdot BD = BQ \cdot BC \Leftrightarrow \dfrac{BP}{BC} = \dfrac{BQ}{BD}$$. Nhưng điều này hiển nhiên đúng do hai tam giác $$PBC$$ và $$QBD$$ đồng dạng.

*Nhận xét.* Bản chất của ý b là bài toán quen thuộc: dựng ra ngoài hai tam giác $$ABE, ACF$$ vuông tại $$A$$ và đồng dạng, gọi $$M$$ là trung điểm $$BC$$ thì $$AM \perp EF$$. Tuyên dương nhiều bạn đọc tại Hưng Yên, Thanh Hóa, Quảng Trị, An Giang, TP. Hồ Chí Minh, Hà Tĩnh, Vĩnh Long, Lâm Đồng và Tây Ninh có lời giải tốt.

*Nguyễn Văn Linh*

## Bài T9/583

*Cho số nguyên dương $$n \ge 3$$. Gọi $$M$$ là một số nguyên dương chỉ gồm các chữ số $$1$$ và $$2$$ thỏa mãn $$M$$ chia hết cho $$10^n - 7$$. Hỏi $$M$$ có ít nhất bao nhiêu chữ số?*

**Lời giải.** *(Của tác giả đề toán)* Đặt $$d = 10^n - 7$$; $$M = \overline{a_m \dots a_1}$$, $$a_i \in \{1, 2\}$$ với mọi $$i = 1, \dots, m$$.

Vì $$M$$ chia hết cho $$d$$ nên $$M = qd \ge 2d$$. Vì $$M$$ chỉ gồm toàn các chữ số $$1$$ và $$2$$ nên:

$$2d \le M \le \underbrace{2\dots 2}_{m} = 2 \times \underbrace{1\dots 1}_{m} = 2 \times \frac{10^m - 1}{9} \quad (1).$$

Suy ra $$10^n - 7 = d \le \dfrac{10^m - 1}{9} \le 10^m \Rightarrow m \ge n + 1$$.

Hơn nữa, $$m \ge 2n + 1$$. Thật vậy, giả sử $$n < m < 2n$$. Ta có:

$$M = \overline{a_m \dots a_1} = \overline{a_m \dots a_{n+1}} \times 10^n + \overline{a_n \dots a_1} = \overline{a_m \dots a_{n+1}} \times d + S$$

với $$S = 7 \times \overline{a_m \dots a_{n+1}} + \overline{a_n \dots a_1}$$.

$$M$$ chia hết cho $$d$$ nên $$S$$ chia hết cho $$d$$. Vì $$S \le 7 \times \underbrace{2\dots 2}_{n-1} + \underbrace{2\dots 2}_{n} < 2d$$ (do $$m < 2n$$), suy ra $$S = d$$ $$(2)$$. Mặt khác, $$S \equiv 7a_{n+1} + a_1 \pmod{10}$$ và vì $$a_{n+1}, a_1 \in \{1; 2\}$$ nên $$S - 3$$ không thể là bội của $$10$$. Do đó $$(2)$$ không thể xảy ra. Vậy $$m \ge 2n + 1$$.

Ta chỉ ra số $$M = 2\underbrace{1\dots 1}_{n-1}\underbrace{2\dots 2}_{n-2}111$$ chia hết cho $$d$$. Ta có:

$$\begin{aligned}
M &= 2 \times 10^{2n} + \underbrace{1\dots 1}_{n-1}2 \times 10^n + \underbrace{2\dots 2}_{n-3}111 \\
&\equiv 2 \times 7^2 + \underbrace{11\dots 1}_{n-1}2 \times 7 + \underbrace{22\dots 2}_{n-3}111 \pmod{d} \\
&\equiv \underbrace{77\dots 7}_{n-2}84 + \underbrace{22\dots 2}_{n-2}09 = \underbrace{9\dots 9}_{n-1}3 = 10^n - 7 \equiv 0 \pmod{d}.
\end{aligned}$$

Vậy đáp số là $$m = 2n + 1$$. *(Thử lại: $$n = 3 \Rightarrow 2112111 : 993 = 2127$$; $$n = 4 \Rightarrow 211122111 : 9993 = 21127$$; tổng quát thương là $$2\underbrace{11\dots 1}_{n-2}27$$).*

*Nhận xét.* Bài này khó nên chỉ có $$3$$ bạn gửi lời giải (Lâm Đồng, Hà Tĩnh, TP. Hồ Chí Minh) nhưng vẫn còn thiếu sót.

*Tạ Duy Phượng*

## Bài T10/583

*Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 14, u_2 = 20, u_3 = 32$$, $$u_{n+2} = 4u_{n+1} - 8u_n + 8u_{n-1}$$, $$n \in \mathbb{N}, n \ge 2$$. Tìm tất cả các số $$n$$ để $$u_n$$ chia hết cho $$2^{n+3}$$.*

**Lời giải.** *(Theo đa số các bạn)* Dãy đã cho có phương trình đặc trưng $$x^3 - 4x^2 + 8x - 8 = 0 \Leftrightarrow (x - 2)(x^2 - 2x + 4) = 0$$. Phương trình này có ba nghiệm lần lượt là:

$$x_1 = 2, \quad x_2 = 1 + i\sqrt{3} = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right), \quad x_3 = 1 - i\sqrt{3} = 2\left(\cos\frac{\pi}{3} - i\sin\frac{\pi}{3}\right).$$

Do đó số hạng tổng quát $$u_n$$ có dạng:

$$u_n = A \cdot 2^n + 2^n\left(B\cos\frac{n\pi}{3} + C\sin\frac{n\pi}{3}\right).$$

Thay lần lượt $$n = 1, 2, 3$$ ta được hệ:

$$\begin{cases}
2A + B + C\sqrt{3} = 14 \\
4A - 2B + 2C\sqrt{3} = 20 \\
8A - 8B = 32
\end{cases}
\Leftrightarrow \begin{cases} A = 6 \\ B = 2 \\ C = 0. \end{cases}$$

Vậy $$u_n = 2^n\left(6 + 2\cos\dfrac{n\pi}{3}\right)$$. Khi đó $$\dfrac{u_n}{2^{n+3}} = \dfrac{3 + \cos\frac{n\pi}{3}}{4}$$. Mà $$-1 \le \cos\dfrac{n\pi}{3} \le 1$$ nên $$\dfrac{1}{2} \le \dfrac{u_n}{2^{n+3}} \le 1$$. Do vậy $$\dfrac{u_n}{2^{n+3}} \in \mathbb{Z}$$ khi và chỉ khi $$\cos\dfrac{n\pi}{3} = 1$$, tức $$n = 6k$$, $$k \in \mathbb{Z}^+$$, và đây là tất cả các giá trị nguyên dương của $$n$$ thỏa mãn yêu cầu.

*Nhận xét.* Nhiều bạn đọc trên toàn quốc gửi lời giải đúng cho bài toán cơ bản về phương trình đặc trưng này.

*Nguyễn Việt Hùng*

## Bài T11/583

*Tìm tất cả các hàm số $$f: \mathbb{R} \to \mathbb{R}$$ sao cho:*

$$f(f(x - y)) + xy = f(x) - f(y) + f(x)f(y), \quad \forall x, y \in \mathbb{R}.$$

**Lời giải.** *(Của bạn Nguyễn Bảo Nguyên Chương và một số bạn khác)*

Gọi $$P(u, v)$$ là phép thế $$x = u, y = v$$. Ta có:

- $$P(0, 0)$$: $$f(f(0)) = f^2(0)$$.
- $$P(f(0), f(0))$$: $$2f^2(0) = f^4(0) \Leftrightarrow f(0) = 0$$ hoặc $$f(0) = \sqrt{2}$$ hoặc $$f(0) = -\sqrt{2}$$.

**TH1:** $$f(0) = 0$$. Khi đó:

- $$P(x, 0)$$: $$f(f(x)) = f(x)$$, $$\forall x \in \mathbb{R}$$.
- $$P(0, x)$$: $$f(f(-x)) = -f(x)$$, $$\forall x \in \mathbb{R}$$. Suy ra $$f(f(x)) + f(f(-x)) = 0$$, $$\forall x \in \mathbb{R}$$.

Ở đây, thay $$x$$ bởi $$x - y$$ có:

$$\begin{aligned}
f(f(x - y)) + f(f(y - x)) &= 0, \quad \forall x, y \in \mathbb{R} \\
\Rightarrow f(x) - f(y) + f(x)f(y) - xy + f(y) - f(x) + f(x)f(y) - xy &= 0, \quad \forall x, y \in \mathbb{R} \\
\Rightarrow f(x)f(y) - xy &= 0, \quad \forall x, y \in \mathbb{R} \\
\Rightarrow \frac{f(x)}{x} = \frac{f(y)}{y}, \quad \forall x, y &\in \mathbb{R} \setminus \{0\}.
\end{aligned}$$

Suy ra $$f(x) = kx$$, $$\forall x \in \mathbb{R} \setminus \{0\}$$ ($$k$$ là hằng số thực). Mà $$f(0) = 0$$ nên $$f(x) = kx$$, $$\forall x \in \mathbb{R}$$. Thử lại đề bài ta tìm được $$k = 1$$ nên $$f(x) = x$$, $$\forall x \in \mathbb{R}$$.

**TH2:** $$f(0) = \sqrt{2}$$ hoặc $$f(0) = -\sqrt{2}$$. Khi đó:

- $$P(x, 0)$$: $$f(f(x)) = f(x) - f(0) + f(x)f(0)$$, $$\forall x \in \mathbb{R}$$.
- $$P(0, x)$$: $$f(f(-x)) = f(0) - f(x) + f(0)f(x)$$, $$\forall x \in \mathbb{R}$$.

Suy ra $$f(f(x)) + f(f(-x)) = 2f(x)f(0)$$, $$\forall x \in \mathbb{R}$$, do đó:

$$f^2(f(x)) + f^2(f(-x)) + 2f(f(x))f(f(-x)) = 4f^2(x)f^2(0) = 8f^2(x), \quad \forall x \in \mathbb{R} \quad (1).$$

$$P(x, x)$$: $$f^2(x) = x^2 + f(f(0)) = x^2 + f^2(0) = x^2 + 2$$, $$\forall x \in \mathbb{R}$$.

Thay $$x$$ bởi $$f(x)$$ ta được $$f^2(f(x)) = f^2(x) + 2 = x^2 + 4$$, $$\forall x \in \mathbb{R}$$ $$(2)$$. Thay $$x$$ bởi $$-x$$ ta được $$f^2(f(-x)) = x^2 + 4$$, $$\forall x \in \mathbb{R}$$ $$(3)$$.

Khi đó từ $$(1)$$ ta được:

$$2x^2 + 8 + 2f(f(x))f(f(-x)) = 8f^2(x) \Rightarrow f(f(x))f(f(-x)) = 4f^2(x) - x^2 - 4 = 3x^2 + 4, \quad \forall x \in \mathbb{R}.$$

Suy ra $$[f(f(x))f(f(-x))]^2 = (3x^2 + 4)^2$$. Kết hợp với $$(2)$$ và $$(3)$$ ta có $$(x^2 + 4)^2 = (3x^2 + 4)^2$$, $$\forall x \in \mathbb{R}$$ (vô lý).

Vậy tất cả các hàm $$f: \mathbb{R} \to \mathbb{R}$$ thỏa mãn là $$f(x) = x$$, $$\forall x \in \mathbb{R}$$.

*Nhận xét.* Nhiều bạn đọc tại Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Trị, TP. Hồ Chí Minh, Tây Ninh, Vĩnh Long, Cà Mau và Lâm Đồng có lời giải đúng.

*Như Hoàng*

## Bài T12/583

*Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$ và ngoại tiếp đường tròn $$(I)$$. Đường tròn $$(I)$$ tiếp xúc với $$BC, CA, AB$$ lần lượt tại $$D, E, F$$. Lấy $$H$$ thuộc $$(I)$$ sao cho $$DH \perp EF$$. Gọi $$N$$ là giao điểm của $$AH$$ với $$(I)$$; $$T$$ là giao điểm của $$OI$$ với $$BC$$. Chứng minh rằng $$\widehat{ANT} = 90^\circ$$.*

**Lời giải.** Trong lời giải này, kí hiệu $$(XYZ)$$ chỉ đường tròn đi qua ba điểm $$X, Y, Z$$ và $$XX$$ kí hiệu tiếp tuyến tại $$X$$ với đường tròn $$(XYZ)$$. Ta cần có hai bổ đề.

**Bổ đề 1.** *Cho tam giác $$ABC$$, $$(O)$$ là đường tròn ngoại tiếp, $$H$$ là trực tâm. $$M$$ là trung điểm của $$BC$$. $$K, L$$ theo thứ tự là giao điểm thứ hai của $$AH, AO$$ và $$(O)$$. Khi đó: 1) $$K, H$$ đối xứng với nhau qua $$BC$$; 2) $$L, H$$ đối xứng với nhau qua $$M$$.* (Bổ đề 1 rất quen thuộc, không trình bày cách chứng minh ở đây.)

**Bổ đề 2.** *Cho tam giác $$ABC$$, $$O$$ là tâm đường tròn ngoại tiếp, $$(I)$$ là đường tròn nội tiếp. $$D, E, F$$ theo thứ tự là tiếp điểm của $$(I)$$ và $$BC, CA, AB$$. Khi đó $$OI$$ là đường thẳng Euler của tam giác $$DEF$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig04.svg' | relative_url }}" alt="Hình 1 — Bổ đề 2 Bài T12/583">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Gọi $$r$$ là bán kính đường tròn $$(I)$$; $$X, Y, Z$$ theo thứ tự là trung điểm của $$EF, FD, DE$$; $$W$$ là tâm đường tròn $$(XYZ)$$ (Hình 1). Gọi $$f$$ là phép nghịch đảo tâm $$I$$ phương tích $$r^2$$, dễ thấy $$f: A \leftrightarrow X$$, $$B \leftrightarrow Y$$, $$C \leftrightarrow Z$$. Do đó $$f: (ABC) \leftrightarrow (XYZ)$$. Vậy $$I, O, W$$ thẳng hàng. Từ đó, chú ý rằng $$IW$$ là đường thẳng Euler của tam giác $$DEF$$, suy ra $$OI$$ là đường thẳng Euler của tam giác $$DEF$$.

**Trở lại giải bài toán T12/583.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig05.svg' | relative_url }}" alt="Hình 2 — Lời giải Bài T12/583">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $$M$$ là trung điểm của $$EF$$; $$K$$ là trực tâm của tam giác $$DEF$$; $$P, Q$$ theo thứ tự là giao điểm thứ hai của $$DI, HI$$ và $$(I)$$; $$T'$$ là giao điểm của $$BC$$ và $$NQ$$ (Hình 2). Dễ thấy $$AI$$ vuông góc với $$EF$$ tại $$M$$.

Do đó $$\overline{AI} \cdot \overline{AM} = AF^2 = \overline{AH} \cdot \overline{AN}$$. Điều đó có nghĩa là tứ giác $$MHNI$$ nội tiếp. Kết hợp với $$IH = IN$$, suy ra $$MI$$ là phân giác ngoài của góc $$\widehat{HMN}$$.

Kết hợp với $$EF \perp MI$$, suy ra $$EF$$ là phân giác trong của góc $$\widehat{HMN}$$. Theo bổ đề 1, $$H, K$$ đối xứng với nhau qua $$EF$$. Theo bổ đề 2, $$M, P, K$$ thẳng hàng. Vậy $$N, P, K$$ thẳng hàng. Từ đó, áp dụng định lí Pascal cho sáu điểm $$\begin{pmatrix} D & N & H \\ Q & D & P \end{pmatrix}$$, chú ý rằng:

$$T' = BC \cap NQ = DD \cap NQ, \qquad K = NP \cap HD, \qquad I = DP \cap HQ$$

suy ra $$T', K, I$$ thẳng hàng. Theo bổ đề 2, $$K, I, O$$ thẳng hàng. Vậy $$T', I, O$$ thẳng hàng. Điều đó có nghĩa là $$T' = OI \cap BC = T$$. Từ đó, chú ý rằng $$T'Q \perp HN \equiv AN$$, suy ra $$\widehat{ANT} = 90^\circ$$.

*Nhận xét.* Có $$7$$ bạn đọc tham gia giải bằng hai phương pháp: hình học thuần túy ($$5$$ bạn tại Phú Thọ, Hưng Yên, Thanh Hóa, TP. Hồ Chí Minh) và số phức ($$2$$ bạn tại Quảng Ninh, Tây Ninh).

*Nguyễn Minh Hà*

## Bài L1/583

*Trong quá trình vận hành tàu sân bay, việc hạ cánh an toàn cho máy bay không người lái (UAV) hạng nặng là một thách thức kĩ thuật lớn. Hải quân đã phát triển hệ thống giảm chấn khí nén hai buồng kết hợp lò xo trợ lực như hình vẽ. Hệ thống bao gồm: buồng chính (bên trái), có tiết diện $$4S$$, chứa khí nén; buồng phụ (bên phải), có tiết diện $$S$$, chứa khí nén và lò xo; giữa hai buồng khí có một kênh kết nối nhỏ cho phép khí di chuyển giữa hai buồng. Khi UAV hạ cánh, lực tác động lên hệ thống buồng chính làm pít-tông đẩy xuống, thể tích buồng chính giảm, áp suất khí tăng và chuyển sang buồng phụ. Pít-tông bên phải ở buồng phụ bị đẩy lên, giảm chấn cho hệ thống. Trong quá trình này độ giảm chấn tối đa cho phép ở buồng phụ là $$15\text{ cm}$$. Biết tiết diện $$S = 100\text{ cm}^2$$, chiều cao ban đầu của hai cột khí $$h_0 = 40\text{ cm}$$, áp suất ban đầu $$p_0 = 7,488\text{ bar}$$, nhiệt độ của khối khí coi như không đổi; $$1\text{ bar} = 10^5\text{ Pa}$$. Ban đầu lò xo không biến dạng. Các kĩ thuật viên hải quân cần phải sử dụng lò xo có độ cứng là bao nhiêu ($$\text{N/m}$$) để hành trình giảm chấn tối đa cho phép ở buồng chính bằng $$5\text{ cm}$$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig06.svg' | relative_url }}" alt="Hình vẽ Bài L1/583 — Hệ thống giảm chấn khí nén hai buồng">
</figure>

**Lời giải.**

- Thể tích ban đầu: $$V_{1,0} = 4Sh_0 = 4 \cdot 0,01 \cdot 0,4 = 0,016\text{ m}^3$$; $$V_{2,0} = Sh_0 = 0,01 \cdot 0,4 = 0,004\text{ m}^3$$.
- Khi pít-tông bên trái đi xuống $$x_1 = 5\text{ cm}$$ và pít-tông bên phải đi lên $$x_2 = 15\text{ cm}$$ (với lò xo đủ cứng để giới hạn buồng phụ dịch chuyển $$15\text{ cm}$$):
  - $$V_1 = 4S(h_0 - x_1)$$; $$V_2 = S(h_0 + x_2)$$.
- Do khí thông nhau nên áp suất khí ở hai buồng bằng nhau tại mọi thời điểm: $$p_1 = p_2 = p$$. Vì nhiệt độ không đổi nên:

$$p_0(V_{1,0} + V_{2,0}) = p(V_1 + V_2) \Rightarrow p = \frac{p_0(V_{1,0} + V_{2,0})}{V_1 + V_2} = 7,676 \cdot 10^5\text{ Pa}.$$

- Khi cân bằng: $$pS = p_0S + kx_2 \Rightarrow kx_2 = (p - p_0)S \Rightarrow k = \dfrac{(p - p_0)S}{x_2} = \dfrac{(7,676 - 7,488) \cdot 10^5 \cdot 10^{-2}}{0,15} \approx 1,25 \cdot 10^3\text{ N/m}$$.

*Nhận xét.* Chúc mừng $$3$$ bạn đọc tại Đồng Tháp và Hà Tĩnh đã có lời giải đúng.

*Đinh Thị Thái Quỳnh*

## Bài L2/583

*Đoạn dây $$CD$$ dài $$20\text{ cm}$$, khối lượng $$m = 10\text{ g}$$ được treo bằng hai dây mềm cách điện sao cho đoạn dây $$CD$$ nằm ngang. Dây ở trong từ trường đều có $$B = 0,2\text{ T}$$ và các đường sức từ là các đường thẳng đứng hướng lên. Mỗi dây treo chịu được lực kéo lớn nhất $$F_K = 0,06\text{ N}$$. Hỏi có thể cho dòng điện qua dây đồng $$CD$$ có cường độ lớn nhất bao nhiêu để dây treo không đứt? Coi khối lượng dây treo rất nhỏ; $$g = 10\text{ m/s}^2$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art07-fig07.svg' | relative_url }}" alt="Hình vẽ Bài L2/583 — Đoạn dây CD trong từ trường đều và sơ đồ lực">
</figure>

**Lời giải.** Các lực tác dụng lên đoạn dây $$CD$$ gồm trọng lực $$\vec{P}$$, lực từ $$\vec{F}$$ và hai lực căng dây $$\vec{T}$$ (như hình vẽ).

Ta có $$F_K = T_{\max} = 0,06\text{ N}$$. Để dây treo không bị đứt thì:

$$\begin{aligned}
(2T_{\max})^2 &\ge P^2 + F^2 \\
\Leftrightarrow (2 \cdot 0,06)^2 &\ge 0,1^2 + (BIL)^2 \\
\Leftrightarrow 0,12^2 &\ge 0,1^2 + (0,2 \cdot I \cdot 0,2)^2 \\
\Leftrightarrow 0,0144 &\ge 0,01 + (0,04 \cdot I)^2 \\
\Leftrightarrow 0,0044 &\ge (0,04 \cdot I)^2 \Rightarrow I \le \sqrt{\frac{0,0044}{0,04^2}} \approx 1,658\text{ A}.
\end{aligned}$$

*Nhận xét.* Chúc mừng $$3$$ bạn đọc tại Đồng Tháp và Hà Tĩnh đã có lời giải đúng.

*Nguyễn Xuân Quang*
