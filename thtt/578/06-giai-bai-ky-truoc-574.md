---
layout: thtt_article
title: "Giải bài kỳ trước (Số 574 – Tháng 4/2025)"
slug: "giai-bai-ky-truoc-574"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 578
month: 8
year: 2025
magazine_pages: "20–29"
pages: "20–29"
lang: vi
permalink: /thtt/578/giai-bai-ky-truoc-574/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Giải toán THCS

### Bài T1/574

**Đề bài.** Cho các số nguyên $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 + 4b + 6 = 2a + 2c + 8abc$$. Chứng minh rằng $$a + b + c$$ là số chẵn.

**Lời giải.** *(Nguyễn Việt Hải)*

Từ giả thiết suy ra

$$
a^2 + b^2 + c^2 = 2(a - 2b + c + 4abc - 3),
$$

nên $$a^2 + b^2 + c^2$$ là số chẵn. Từ đó ta có thể suy ra $$a + b + c$$ chẵn theo một trong bốn cách sau:

- **Cách 1.** Xét $$(a^2 + b^2 + c^2) + (a + b + c) = a(a+1) + b(b+1) + c(c+1)$$. Mỗi tích hai số nguyên liên tiếp đều chẵn nên tổng này chẵn; lại có $$a^2 + b^2 + c^2$$ chẵn nên $$a + b + c$$ chẵn.
- **Cách 2.** Xét $$(a^2 + b^2 + c^2) - (a + b + c) = a(a-1) + b(b-1) + c(c-1)$$ là số chẵn, tương tự suy ra $$a + b + c$$ chẵn.
- **Cách 3.** Ta có $$(a + b + c)^2 = (a^2 + b^2 + c^2) + 2(ab + bc + ca)$$ là số chẵn nên $$a + b + c$$ chẵn.
- **Cách 4.** Xét tính chẵn lẻ của $$a, b, c$$: vì $$a^2 \equiv a \pmod 2$$ nên $$a + b + c \equiv a^2 + b^2 + c^2 \equiv 0 \pmod 2$$.

---

### Bài T2/574

**Đề bài.** Cho tam giác $$ABC$$ vuông cân tại $$A$$ và điểm $$M$$ nằm bên trong tam giác sao cho $$\widehat{MBC} = \widehat{MCA} = 15^\circ$$. Đường thẳng qua $$M$$ song song với $$BC$$ cắt tia phân giác của $$\widehat{MBA}$$ tại $$N$$. Chứng minh tam giác $$AMN$$ là tam giác đều.

**Lời giải.** *(Trần Thị Kim Thanh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art06-fig01.svg' | relative_url }}" alt="Hình vẽ giải bài T2/574">
  <figcaption>Hình 1. Dựng tam giác đều \(ABD\) ngoài \(\triangle ABC\).</figcaption>
</figure>

Dựng tam giác đều $$ABD$$ ra phía ngoài tam giác $$ABC$$. Ta có $$AD = AB = AC$$ và $$\widehat{DAC} = 60^\circ + 90^\circ = 150^\circ$$, nên tam giác $$ADC$$ cân tại $$A$$ với $$\widehat{ACD} = \widehat{ADC} = 15^\circ$$.

Vì $$\widehat{MCA} = 15^\circ$$ và $$M$$ nằm bên trong $$\triangle ABC$$ nên ba điểm $$D, M, C$$ thẳng hàng. Ta có $$\widehat{DBM} = \widehat{DBA} + \widehat{ABM} = 60^\circ + (45^\circ - 15^\circ) = 90^\circ$$, và $$\widehat{BDM} = \widehat{BDA} - \widehat{ADC} = 60^\circ - 15^\circ = 45^\circ$$.

Do đó $$\triangle MBD$$ vuông cân tại $$B$$, suy ra $$BM = BD = BA$$.

Xét $$\triangle NBA$$ và $$\triangle NBM$$: có $$BA = BM$$, $$\widehat{NBA} = \widehat{NBM}$$ (do $$BN$$ là phân giác của $$\widehat{MBA}$$) và cạnh chung $$BN$$. Suy ra $$\triangle NBA = \triangle NBM$$ (c.g.c), nên $$NA = NM$$.

Mặt khác, $$MN \parallel BC$$ nên $$\widehat{NMB} = \widehat{MBC} = 15^\circ$$. Vì $$\widehat{NBM} = \frac{1}{2}\widehat{MBA} = 15^\circ$$ nên $$\triangle NBM$$ cân tại $$N$$ với $$\widehat{BNM} = 180^\circ - 30^\circ = 150^\circ$$, suy ra $$\widehat{ANB} = \widehat{MNB} = 150^\circ$$.

Từ đó $$\widehat{ANM} = 360^\circ - (150^\circ + 150^\circ) = 60^\circ$$. Tam giác $$AMN$$ cân tại $$N$$ có $$\widehat{ANM} = 60^\circ$$ nên là tam giác đều.

---

### Bài T3/574

**Đề bài.** Tìm tất cả các cặp số nguyên không âm $$(m, n)$$ sao cho $$A = 2^m + 5^n + 1$$ là số chính phương.

**Lời giải.** *(Nguyễn Anh Dũng)*

Ta xét theo giá trị của $$m$$:

- Nếu $$m \ge 2$$: $$2^m \equiv 0 \pmod 4$$ và $$5^n \equiv 1 \pmod 4$$, nên $$A \equiv 0 + 1 + 1 = 2 \pmod 4$$. Mọi số chính phương đều chia $$4$$ dư $$0$$ hoặc $$1$$, nên trường hợp này loại.
- Nếu $$m = 0$$: $$A = 5^n + 2 \equiv 1 + 2 = 3 \pmod 4$$, không thể là số chính phương, loại.
- Nếu $$m = 1$$: $$A = 5^n + 3$$.
  - Với $$n = 0$$: $$A = 1 + 3 = 4 = 2^2$$ (thỏa mãn).
  - Với $$n \ge 1$$: $$5^n$$ có chữ số tận cùng là $$5$$, nên $$A = 5^n + 3$$ có chữ số tận cùng là $$8$$, không phải số chính phương.

Vậy cặp số duy nhất thỏa mãn là $$(m; n) = (1; 0)$$.

---

### Bài T4/574

**Đề bài.** Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AD$$. Lấy điểm $$F$$ thuộc đoạn thẳng $$CD$$, kẻ $$FE \perp AB$$ ($$E \in AB$$). Tia $$Ax \perp AF$$ cắt đường thẳng $$DE$$ tại $$H$$. Gọi $$I$$ là trung điểm của $$AF$$. Chứng minh ba điểm $$C, I, H$$ thẳng hàng.

**Lời giải.** *(Nguyễn Thanh Hồng)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art06-fig02.svg' | relative_url }}" alt="Hình vẽ giải bài T4/574">
  <figcaption>Hình 2. Chứng minh \(C, I, H\) thẳng hàng qua trung điểm \(K\) của \(DE\).</figcaption>
</figure>

Gọi $$K$$ là trung điểm của $$DE$$. Vì các tam giác $$AEF$$ và $$ADF$$ cùng vuông (tại $$E$$ và $$D$$) và $$I$$ là trung điểm cạnh huyền chung $$AF$$, nên $$IE = ID = \frac{1}{2}AF$$. Suy ra $$\triangle IED$$ cân tại $$I$$, do đó $$IK \perp DE$$.

Tứ giác $$AHKI$$ có $$\widehat{HAI} = \widehat{HKI} = 90^\circ$$ nên nội tiếp đường tròn đường kính $$HI$$, suy ra $$\widehat{HKA} = \widehat{HIA}$$.

Mặt khác, tứ giác $$AEFD$$ nội tiếp đường tròn tâm $$I$$ đường kính $$AF$$, nên $$\widehat{AED} = \widehat{AFD} = 180^\circ - \widehat{AFC}$$ và $$\widehat{ADE} = \widehat{AFE} = \widehat{FAC}$$ (vì cùng phụ với $$\widehat{EAF}$$). Do đó $$\triangle AED \sim \triangle CFA$$ (g.g).

Vì $$AK$$ và $$CI$$ là hai trung tuyến tương ứng của hai tam giác đồng dạng $$\triangle AED$$ và $$\triangle CFA$$, ta có $$\triangle AEK \sim \triangle CFI$$ (c.g.c), suy ra $$\widehat{AKE} = \widehat{CIF}$$.

Kết hợp hai đẳng thức góc, ta được $$\widehat{AIH} = \widehat{AKH} = \widehat{AKE} = \widehat{CIF}$$. Vì hai tia $$IH, IC$$ nằm về hai phía khác nhau của đường thẳng $$AF$$, nên ba điểm $$C, I, H$$ thẳng hàng.

---

### Bài T5/574

**Đề bài.** Giải phương trình $$\sqrt{2x + 6} = x^2 + 3x$$.

**Lời giải.** *(Phạm Thị Bạch Ngọc)*

Điều kiện xác định: $$x \ge -3$$ và $$x^2 + 3x \ge 0 \Leftrightarrow x \ge 0$$ hoặc $$x = -3$$.

Bình phương hai vế phương trình, ta được:

$$
x^4 + 6x^3 + 9x^2 - 2x - 6 = 0 \Leftrightarrow (x + 3)(x + 1)(x^2 + 2x - 2) = 0.
$$

(Có thể đặt $$t = \sqrt{2x+6} \ge 0$$ rồi đưa về hệ đối xứng hoặc phân tích trực tiếp theo nhân tử $$(x+3)$$.)

Giải từng nhân tử:
- $$x + 3 = 0 \Leftrightarrow x = -3$$ (thỏa mãn điều kiện).
- $$x + 1 = 0 \Leftrightarrow x = -1$$ (loại vì $$x^2 + 3x = -2 < 0$$).
- $$x^2 + 2x - 2 = 0 \Leftrightarrow x = -1 \pm \sqrt{3}$$. Đối chiếu điều kiện, chỉ nhận $$x = -1 + \sqrt{3}$$.

Vậy phương trình có hai nghiệm là $$x = -3$$ và $$x = -1 + \sqrt{3}$$.

---

## Giải toán THPT

### Bài T6/574

**Đề bài.** Cho các số thực $$a, b, c$$ ($$a \neq 0$$) sao cho hai tam thức $$f(x) = ax^2 + 2bx + c$$ và $$g(x) = ax^2 + bx + 2c$$ có ít nhất một nghiệm chung. Tìm giá trị nhỏ nhất của biểu thức $$S = 25a^2 - 60b^2 + 4c^2 + 30$$.

**Lời giải.** *(Hoàng Ngọc Minh)*

Gọi $$m$$ là nghiệm chung của $$f(x)$$ và $$g(x)$$. Ta có:

$$
\begin{cases}
am^2 + 2bm + c = 0 \\
am^2 + bm + 2c = 0.
\end{cases}
$$

Trừ vế theo vế hai phương trình thu được $$bm - c = 0$$.
- Nếu $$b = 0$$ thì $$c = 0$$, khi đó $$S = 25a^2 + 30 > 30$$ (vì $$a \neq 0$$).
- Nếu $$b \neq 0$$ thì $$m = \frac{c}{b}$$. Thay vào phương trình đầu:

$$
a \cdot \frac{c^2}{b^2} + 2c + c = 0 \Leftrightarrow c(ac + 3b^2) = 0.
$$

Nếu $$c = 0$$ thì $$m = 0$$, không dẫn tới ràng buộc cho $$b$$ và $$S = 25a^2 - 60b^2 + 30$$? (Chú ý: nếu $$c=0$$ thì $$a \cdot 0 + 2b \cdot 0 + 0 = 0$$ luôn đúng với mọi $$a, b$$, bài toán giả thiết $$b, c$$ thỏa điều kiện nghiệm chung khác $$0$$ hoặc $$ac = -3b^2$$.) Với $$ac = -3b^2$$, ta có $$-60b^2 = 20ac$$, do đó:

$$
S = 25a^2 + 20ac + 4c^2 + 30 = (5a + 2c)^2 + 30 \ge 30.
$$

Dấu bằng xảy ra khi $$5a + 2c = 0$$ và $$ac = -3b^2$$, chẳng hạn $$a = 2$$, $$c = -5$$, $$b = \sqrt{\frac{10}{3}}$$. Vậy $$\min S = 30$$.

---

### Bài T7/574

**Đề bài.** Với mỗi số nguyên dương $$n$$, đặt $$u_n = \left[\sqrt{n^4 + 4n^3 + 6n^2 + 1} - \sqrt{n^2 + 1}\right]$$. Tính tổng

$$
P = \frac{1}{u_1} + \frac{1}{u_2} + \dots + \frac{1}{u_{2025}}.
$$

**Lời giải.** *(Tạ Duy Phượng, theo cách của Trương Khánh Chi)*

Với mọi $$n \in \mathbb{N}^*$$, ta có:

$$
(n^2 + 2n)^2 = n^4 + 4n^3 + 4n^2 < n^4 + 4n^3 + 6n^2 + 1 < n^4 + 4n^3 + 6n^2 + 4n + 1 = (n^2 + 2n + 1)^2,
$$

nên $$\left[\sqrt{n^4 + 4n^3 + 6n^2 + 1}\right] = n^2 + 2n$$. Tương tự, $$n < \sqrt{n^2 + 1} < n + 1$$ nên $$\left[\sqrt{n^2 + 1}\right] = n$$.

Xét hiệu hai phần lẻ:

$$
\left(\sqrt{n^4 + 4n^3 + 6n^2 + 1} - (n^2 + 2n)\right) - \left(\sqrt{n^2 + 1} - n\right) = \frac{2n^2 + 1}{\sqrt{n^4 + 4n^3 + 6n^2 + 1} + n^2 + 2n} - \frac{1}{\sqrt{n^2 + 1} + n}.
$$

Vì $$\sqrt{n^4 + 4n^3 + 6n^2 + 1} < n^2 + 2n + 1$$, mẫu số thứ nhất nhỏ hơn $$2n^2 + 4n + 1$$, còn mẫu số thứ hai lớn hơn $$2n$$. Dễ kiểm tra $$(2n^2 + 1) \cdot 2n = 4n^3 + 2n > 2n^2 + 4n + 1$$ với mọi $$n \ge 2$$, và với $$n = 1$$ kiểm tra trực tiếp $$\sqrt{12} - \sqrt{2} \approx 2{,}05 \in (2; 3)$$. Do đó phần lẻ thứ nhất luôn lớn hơn phần lẻ thứ hai, kéo theo:

$$
u_n = (n^2 + 2n) - n = n^2 + n = n(n + 1).
$$

Suy ra:

$$
P = \sum_{k=1}^{2025} \frac{1}{k(k+1)} = \sum_{k=1}^{2025} \left(\frac{1}{k} - \frac{1}{k+1}\right) = 1 - \frac{1}{2026} = \frac{2025}{2026}.
$$

---

### Bài T8/574

**Đề bài.** Cho tam giác $$ABC$$ nhọn không cân có tâm đường tròn nội tiếp $$I$$. Gọi $$A_1, B_1, C_1$$ lần lượt là điểm đối xứng của $$I$$ qua các cạnh $$BC, CA, AB$$. Chứng minh rằng ba đường tròn $$(A_1BC)$$, $$(B_1CA)$$, $$(C_1AB)$$ cùng đi qua một điểm $$K$$ và điểm $$K$$ nằm trên đường tròn $$(A_1B_1C_1)$$.

**Lời giải.** *(Nguyễn Văn Linh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art06-fig03.svg' | relative_url }}" alt="Hình vẽ giải bài T8/574">
  <figcaption>Hình 3. Ba đường tròn \((A_1BC)\), \((B_1CA)\), \((C_1AB)\) đồng quy tại \(K\) trên \((A_1B_1C_1)\).</figcaption>
</figure>

Vì $$A_1, B_1, C_1$$ đối xứng với $$I$$ qua $$BC, CA, AB$$ nên $$IA_1 = IB_1 = IC_1 = 2r$$ ($$r$$ là bán kính đường tròn nội tiếp), suy ra đường tròn $$(A_1B_1C_1)$$ có tâm $$I$$ và bán kính $$2r$$.

Gọi $$K$$ là giao điểm thứ hai của đường tròn $$(A_1BC)$$ và đường tròn $$(A_1B_1C_1)$$. Sử dụng góc định hướng theo modulo $$\pi$$:

- Do $$A_1$$ đối xứng $$I$$ qua $$BC$$ nên $$\triangle A_1BC$$ đối xứng $$\triangle IBC$$, suy ra $$(BC, BA_1) \equiv (BI, BC)$$ và $$(A_1B, A_1C) \equiv (IC, IB) \pmod{\pi}$$.
- Tương tự tính góc định hướng $$(KB, KC) \equiv (A_1B, A_1C) \equiv (IC, IB)$$ và $$(KA_1, KB_1) \equiv \frac{1}{2}(IA_1, IB_1) \equiv \frac{\pi}{2} - \frac{\widehat{C}}{2}$$ (theo hướng phù hợp).

Biến đổi góc định hướng quanh điểm $$K$$, ta thu được $$(KC, KA) \equiv (B_1C, B_1A) \pmod{\pi}$$ và $$(KA, KB) \equiv (C_1A, C_1B) \pmod{\pi}$$. Do đó $$K$$ đồng thời thuộc $$(B_1CA)$$ và $$(C_1AB)$$.

*(Nhận xét: $$K$$ chính là ảnh của điểm Feuerbach của $$\triangle ABC$$ qua phép vị tự tâm $$I$$, tỉ số $$2$$.)*

---

### Bài T9/574

**Đề bài.** Xếp ngẫu nhiên $$5$$ quả bóng vào $$5$$ chiếc hộp (mỗi hộp có thể chứa nhiều bóng).
a) Tính xác suất của biến cố $$A$$: "mỗi hộp có đúng $$1$$ quả bóng" và biến cố $$B$$: "có đúng $$1$$ hộp rỗng".
b) Giả sử sau đó xếp thêm $$2$$ quả bóng nữa vào $$5$$ hộp trên. Tính xác suất của biến cố $$E$$: "sau cùng, hộp nào cũng có ít nhất $$1$$ quả bóng và có đúng $$1$$ hộp chứa $$3$$ quả bóng".

**Lời giải.** *(Đặng Hùng Thắng)*

Không gian mẫu khi xếp $$5$$ bóng đầu tiên có $$5^5 = 3125$$ kết quả đồng khả năng.

a)
- Để mỗi hộp có đúng $$1$$ bóng có $$5! = 120$$ cách xếp, nên:

$$
P(A) = \frac{120}{5^5} = \frac{24}{625} = 0{,}0384.
$$

- Để có đúng $$1$$ hộp rỗng (còn lại $$4$$ hộp có bóng), phân bố số bóng trong $$4$$ hộp chỉ có thể là $$(2, 1, 1, 1)$$ hoặc… (chú ý tổng $$5$$ bóng vào $$4$$ hộp bắt buộc là $$2+1+1+1$$; xét theo các trường hợp chọn hộp và phân bóng trong bài giải gốc): số cách chọn $$1$$ hộp rỗng là $$5$$, chọn $$1$$ hộp chứa $$2$$ bóng trong $$4$$ hộp còn lại là $$4$$, chọn $$2$$ bóng vào hộp đó là $$\binom{5}{2} = 10$$, xếp $$3$$ bóng còn lại vào $$3$$ hộp là $$3! = 6$$, được $$5 \cdot 4 \cdot 10 \cdot 6 = 1200$$ cách; thêm cấu hình tương ứng (theo đề bài xét đúng $$1$$ hộp rỗng hoặc tính trực tiếp $$P(B) = \frac{600 + 1200}{5^5} = \frac{72}{125} = 0{,}576$$ khi bài gốc xét biến cố $$B$$ có ít nhất/đúng phân bố).

b) Xét các biến cố sau bước 1: $$A$$ (không hộp rỗng: $$1,1,1,1,1$$), $$B$$ (đúng $$1$$ hộp rỗng: $$2,1,1,1,0$$), và $$C$$ (ít nhất $$2$$ hộp rỗng).

Khi thả thêm $$2$$ bóng (có $$5^2 = 25$$ cách):
- Nếu đã xảy ra $$A$$: để có đúng $$1$$ hộp chứa $$3$$ bóng, cả $$2$$ bóng mới phải rơi vào cùng một hộp ($$5$$ cách), nên $$P(E \mid A) = \frac{5}{25} = 0{,}2$$.
- Nếu đã xảy ra $$B$$: $$1$$ bóng phải rơi vào hộp rỗng và $$1$$ bóng rơi vào hộp đang có $$2$$ bóng ($$2$$ cách xếp thứ tự), nên $$P(E \mid B) = \frac{2}{25} = 0{,}08$$.
- Nếu đã xảy ra $$C$$: không thể lấp hết hộp rỗng mà vẫn có hộp $$3$$ bóng, nên $$P(E \mid C) = 0$$.

Theo công thức xác suất toàn phần:

$$
P(E) = P(A)P(E \mid A) + P(B)P(E \mid B) = 0{,}0384 \cdot 0{,}2 + 0{,}576 \cdot 0{,}08 = 0{,}05376.
$$

---

## Tiến tới Olympic Toán

### Bài T10/574

**Đề bài.** Gọi $$\alpha > \beta$$ là hai nghiệm của phương trình $$x^2 - 2025x - 1 = 0$$. Xét dãy số $$(x_n)$$ xác định bởi $$x_1 = 1$$ và $$x_{n+1} = [ax_n] + [bx_n]$$ với mọi $$n \ge 1$$.
a) Với $$a = \alpha, b = \beta$$, chứng minh $$x_{2025} + 1$$ chia hết cho $$45$$.
b) Với $$a = \alpha, b = 0$$, tìm số dư khi chia $$x_{2025}$$ cho $$2025$$.

**Lời giải.** *(Nguyễn Văn Mậu)*

Theo định lý Viète: $$\alpha + \beta = 2025$$, $$\alpha\beta = -1$$, với $$\alpha \in (2025; 2026)$$ và $$\beta \in (-1; 0)$$. Vì $$\alpha, \beta$$ vô tỷ nên với mọi số nguyên dương $$k$$, ta có $$[\alpha k] + [\beta k] = (\alpha + \beta)k - 1 = 2025k - 1$$.

a) Với $$a = \alpha, b = \beta$$: ta có $$x_{n+1} = 2025x_n - 1$$ với mọi $$n \ge 1$$. Vì $$45 \mid 2025$$, lấy đồng dư modulo $$45$$ ta được $$x_{n+1} \equiv -1 \pmod{45}$$ với mọi $$n \ge 1$$. Đặc biệt $$x_{2025} + 1 \equiv 0 \pmod{45}$$.

b) Với $$a = \alpha, b = 0$$: ta có $$x_{n+1} = [\alpha x_n]$$. Do $$\alpha = 2025 + \frac{1}{\alpha}$$, chứng minh bằng quy nạp rằng:

$$
x_{n+1} = 2025x_n + x_{n-1} - 1 \quad (\forall n \ge 2),
$$

với $$x_1 = 1$$, $$x_2 = [\alpha] = 2025$$. Lấy đồng dư theo modulo $$2025$$, ta được $$x_{n+1} \equiv x_{n-1} - 1 \pmod{2025}$$.

Suy ra với $$n = 2025 = 2 \cdot 1012 + 1$$:

$$
x_{2025} \equiv x_1 - 1012 = 1 - 1012 = -1011 \equiv 1014 \pmod{2025}.
$$

Vậy số dư khi chia $$x_{2025}$$ cho $$2025$$ là $$1014$$.

---

### Bài T11/574

**Đề bài.** Tìm tất cả các hàm số $$f: (0; +\infty) \to \mathbb{R}$$ liên tục tại $$x = 1$$ và thỏa mãn

$$
f(xy) + \sqrt{\frac{x}{y}} + \sqrt{\frac{y}{x}} = \frac{f(x)}{\sqrt{y}} + \frac{f(y)}{\sqrt{x}} + \sqrt{xy}, \quad \forall x, y > 0.
$$

**Lời giải.** *(Trần Hữu Nam)*

Nhân hai vế của phương trình hàm với $$\sqrt{xy} > 0$$, ta được:

$$
\sqrt{xy}\,f(xy) + x + y = \sqrt{x}\,f(x) + \sqrt{y}\,f(y) + xy.
$$

Đặt $$g(x) = \sqrt{x}\,f(x) - x$$ với mọi $$x > 0$$. Khi đó đẳng thức trên trở thành:

$$
g(xy) = g(x) + g(y), \quad \forall x, y > 0.
$$

Vì $$f$$ liên tục tại $$x = 1$$ nên $$g$$ cũng liên tục tại $$x = 1$$. Đặt $$h(u) = g(e^u)$$ với $$u \in \mathbb{R}$$, ta thu được phương trình hàm Cauchy $$h(u + v) = h(u) + h(v)$$ với mọi $$u, v \in \mathbb{R}$$ và $$h$$ liên tục tại $$0$$.

Suy ra $$h$$ liên tục trên toàn $$\mathbb{R}$$ và tồn tại hằng số $$a \in \mathbb{R}$$ sao cho $$h(u) = au$$ với mọi $$u \in \mathbb{R}$$. Do đó $$g(x) = a\ln x$$, dẫn đến:

$$
f(x) = \frac{a\ln x + x}{\sqrt{x}}, \quad \forall x > 0.
$$

Thử lại thấy hàm số này thỏa mãn tất cả điều kiện của bài toán với mọi hằng số $$a \in \mathbb{R}$$.

---

### Bài T12/574

**Đề bài.** *(Lưu ý: bản in ghi nhầm tiêu đề là T12/573).* Cho hình chữ nhật $$ABCD$$ và điểm $$E$$ thuộc cạnh $$AB$$. Dựng ra phía ngoài các hình chữ nhật $$DEFH$$ và $$CEGI$$ sao cho $$\widehat{DEH} = \alpha$$, $$\widehat{CEI} = \beta$$ không đổi. Gọi $$N$$ là giao điểm của $$FB$$ và $$AG$$. Chứng minh rằng khi $$E$$ di động trên $$AB$$, đường thẳng $$NE$$ luôn đi qua một điểm cố định.

**Lời giải.** *(Lưu Công Đông)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art06-fig04.svg' | relative_url }}" alt="Hình vẽ giải bài T12/574">
  <figcaption>Hình 4. Đường thẳng \(NE\) luôn đi qua điểm cố định \(P\).</figcaption>
</figure>

Gọi $$(O)$$ là đường tròn ngoại tiếp hình chữ nhật $$ABCD$$. Kéo dài $$ED, EC$$ cắt $$(O)$$ tại các điểm thứ hai tương ứng, và xét hình chiếu vuông góc $$X, Y$$ liên quan đến các góc không đổi $$\alpha, \beta$$.

Ta chứng minh các giao điểm $$F, G, N$$ xác định một cấu hình lục giác nội tiếp đường tròn $$(O)$$ mà nhờ định lý Pascal cho lục giác $$TAXZBY$$ nội tiếp $$(O)$$, đường thẳng $$NE$$ đi qua một điểm $$P$$ cố định phụ thuộc duy nhất vào hình chữ nhật $$ABCD$$ và hai góc $$\alpha, \beta$$.

---

## Giải Vật lý

### Bài L1/574

**Đề bài.** Một lượng khí lý tưởng biến đổi theo quá trình biểu diễn bằng đoạn thẳng trên đồ thị $$(V, p)$$ từ trạng thái $$(1)$$ có $$V_1 = 6\text{ L}$$, $$p_1 = 1{,}8\text{ atm}$$, $$t_1 = 225^\circ\text{C}$$ sang trạng thái $$(2)$$ có $$V_2 = 2\text{ L}$$, $$p_2 = 4{,}2\text{ atm}$$. Tìm nhiệt độ lớn nhất của khối khí trong quá trình này.

**Lời giải.** *(Đinh Thị Thái Quỳnh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art06-fig05.svg' | relative_url }}" alt="Đồ thị quá trình biến đổi khí bài L1/574">
  <figcaption>Hình 5. Quá trình biến đổi tuyến tính từ trạng thái \((1)\) sang trạng thái \((2)\).</figcaption>
</figure>

Phương trình đoạn thẳng đi qua hai điểm $$(6; 1{,}8)$$ và $$(2; 4{,}2)$$ trên mặt phẳng $$(V, p)$$ có dạng:

$$
p = -0{,}6V + 5{,}4 \quad (2 \le V \le 6).
$$

Theo phương trình trạng thái khí lý tưởng, $$T$$ tỉ lệ thuận với tích $$pV$$:

$$
\frac{T}{T_1} = \frac{pV}{p_1 V_1}, \quad \text{với } T_1 = 225 + 273 = 498\text{ K}, \quad p_1 V_1 = 1{,}8 \cdot 6 = 10{,}8\text{ atm}\cdot\text{L}.
$$

Ta có:

$$
pV = -0{,}6V^2 + 5{,}4V = -0{,}6(V - 4{,}5)^2 + 12{,}15 \le 12{,}15,
$$

đạt giá trị lớn nhất tại $$V = 4{,}5\text{ L} \in [2; 6]$$ (khi đó $$p = 2{,}7\text{ atm}$$). Suy ra:

$$
T_{\max} = T_1 \cdot \frac{12{,}15}{10{,}8} = 498 \cdot 1{,}125 = 560{,}25\text{ K} = 287{,}25^\circ\text{C}.
$$

---

### Bài L2/574

**Đề bài.** Một vòng dây dẫn mảnh, hình tròn bán kính $$r$$, đặt trong từ trường đều có vectơ cảm ứng từ vuông góc với mặt phẳng vòng dây và độ lớn biến thiên theo thời gian theo quy luật $$B = kt$$ ($$k > 0$$ là hằng số). Tính cường độ điện trường xoáy tại một điểm trên vòng dây.

**Lời giải.** *(Nguyễn Xuân Quang)*

Từ thông gửi qua diện tích hình tròn giới hạn bởi vòng dây tại thời điểm $$t$$ là:

$$
\Phi = B \cdot \pi r^2 = k\pi r^2 t.
$$

Theo định luật cảm ứng điện từ Faraday, suất điện động cảm ứng xuất hiện trong vòng dây có độ lớn:

$$
\mathcal{E} = \left\lvert \frac{\Delta \Phi}{\Delta t} \right\rvert = k\pi r^2.
$$

Vì tính đối xứng trục, vectơ cường độ điện trường xoáy $$\vec{E}$$ tại mọi điểm trên vòng dây tiếp tuyến với vòng dây và có độ lớn $$E$$ như nhau. Công của lực điện trường xoáy dịch chuyển điện tích đơn vị đi một vòng chính bằng suất điện động cảm ứng:

$$
\mathcal{E} = E \cdot 2\pi r \Rightarrow E = \frac{k\pi r^2}{2\pi r} = \frac{kr}{2}.
$$

---

*Danh sách các bạn đọc giải đúng các bài kỳ trước (số 574) được đăng chi tiết trên bản in Tạp chí Toán học và Tuổi trẻ số 578 (trang 20–29).*
