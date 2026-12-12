---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 424)"
slug: "10-giai-bai-ky-truoc-424"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 428
month: "02"
year: 2013
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/428/10-giai-bai-ky-truoc-424/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/424 (Lớp 6)

**Đề bài.** Tìm tất cả các số có hai chữ số sao cho khi nhân số đó với $2, 3, 4, 5, 6, 7, 8, 9$ thì tổng các chữ số của chúng đều bằng nhau.

**Lời giải.** Gọi số cần tìm là $x$. Vì $9x$ có tổng chữ số chia hết cho $9$ nên $2x$ cũng có tổng chữ số chia hết cho $9$, suy ra $9 \mid x$, tức $x \in \{18, 27, 36, 45, 54, 63, 72, 81, 90, 99\}$. Thử trực tiếp thấy $27, 36, 54, 63, 72, 81$ không thỏa mãn; các số thỏa mãn là $18, 45, 90, 99$. $\blacksquare$

*Nhận xét (Việt Hải):* Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Ngãi, Bình Định.

## Bài T2/424 (Lớp 7)

**Đề bài.** So sánh $S = \dfrac{2}{2013 + 1} + \dfrac{2^2}{2013^2 + 1} + \dfrac{2^3}{2013^{2^2} + 1} + \dots + \dfrac{2^{2014}}{2013^{2^{2013}} + 1}$ với $\dfrac{1}{1006}$.

**Lời giải.** Với $k \ne \pm 1$, ta có $\dfrac{m}{k + 1} = \dfrac{m}{k - 1} - \dfrac{2m}{k^2 - 1}$. Áp dụng cho từng số hạng rồi rút gọn kiểu sai phân:

$$S = \frac{2}{2013 - 1} - \frac{2^{2015}}{2013^{2^{2014}} - 1} = \frac{1}{1006} - \frac{2^{2015}}{2013^{2^{2014}} - 1} < \frac{1}{1006}. \quad \blacksquare$$

*Nhận xét (Tạ Ngọc Trí):* Trong 38 bài gửi về, phần lớn làm đúng; tuyên dương các bạn ở Phú Thọ, Nghệ An, Hà Tĩnh, Quảng Ngãi, Tiền Giang.

## Bài T3/424

**Đề bài.** Tìm nghiệm nguyên của phương trình $(y - 2)x^2 + (y^2 - 6y + 8)x = y^2 - 5y + 62$.

**Lời giải.** Biến đổi tương đương thành

$$(y - 2)(x - 1)(x + y - 3) = 56. \tag{*}$$

Nhận thấy $(x - 1) + (y - 2) = x + y - 3$, ta phân tích $56$ thành tích $3$ số nguyên sao cho tổng hai thừa số đầu bằng thừa số thứ ba:

$$56 = 1 \cdot 7 \cdot 8 = 7 \cdot 1 \cdot 8 = (-8) \cdot 1 \cdot (-7) = 1 \cdot (-8) \cdot (-7) = (-8) \cdot 7 \cdot (-1) = 7 \cdot (-8) \cdot (-1).$$

Từ đó thu được $6$ nghiệm nguyên $(x; y)$: $(2; 9), (8; 3), (-7; 3), (2; -6), (-7; 9), (8; -6)$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Nhiều bạn bỏ sót hai nghiệm $(-7; 9)$ và $(8; -6)$. Tuyên dương các bạn ở Bắc Ninh, Vĩnh Phúc, Phú Thọ, Hà Nam, Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh.

## Bài T4/424

**Đề bài.** Cho $x, y \in \mathbb{Q}$ thỏa mãn $x^2 + y^2 + \left(\dfrac{xy + 1}{x + y}\right)^2 = 2$. Chứng minh $\sqrt{1 + xy}$ là số hữu tỉ.

**Lời giải.** Với điều kiện $x + y \ne 0$, biến đổi giả thiết thành

$$(x + y)^2 - 2(xy + 1) + \left(\frac{xy + 1}{x + y}\right)^2 = 0 \Leftrightarrow \left(x + y - \frac{xy + 1}{x + y}\right)^2 = 0 \Leftrightarrow (x + y)^2 = xy + 1.$$

Suy ra $\sqrt{xy + 1} = |x + y| \in \mathbb{Q}$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Nhiều bạn quên trị tuyệt đối $|x + y|$ và điều kiện $x + y \ne 0$. Tuyên dương các bạn ở Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hà Nam, Nghệ An, Hà Tĩnh, Phú Yên, Quảng Ngãi, TP. Hồ Chí Minh.

## Bài T5/424

**Đề bài.** Tứ giác lồi $ABCD$ có $O = AC \cap BD$. Gọi $E, F, H$ là chân đường vuông góc hạ từ $B, C, O$ xuống $AD$. Chứng minh $AD \cdot BE \cdot CF \le AC \cdot BD \cdot OH$. Đẳng thức xảy ra khi nào?

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-t5-424.svg' | relative_url }}" alt="Hình vẽ Bài T5/424">
  <figcaption>Hình vẽ Bài T5/424</figcaption>
</figure>

Kẻ $AT \perp BD$ ($T \in BD$) thì $AT \le AO$, nên $AD \cdot BE = BD \cdot AT \le BD \cdot AO = AC \cdot BD \cdot \dfrac{AO}{AC}$ (1).

Mặt khác $OH \parallel CF \Rightarrow \dfrac{AO}{AC} = \dfrac{OH}{CF}$ (2). Từ (1) và (2) suy ra $AD \cdot BE \cdot CF \le AC \cdot BD \cdot OH$. Đẳng thức xảy ra khi và chỉ khi $T \equiv O$, tức $AC \perp BD$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Tuyên dương các bạn ở Bắc Ninh, Vĩnh Phúc, Phú Thọ, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Quảng Ngãi, TP. Hồ Chí Minh.

## Bài T6/424

**Đề bài.** Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $\dfrac{a^3 + 5}{a^3(b + c)} + \dfrac{b^3 + 5}{b^3(c + a)} + \dfrac{c^3 + 5}{c^3(a + b)} \ge 9$.

**Lời giải.** Đặt $x = bc, y = ca, z = ab$ thì $x, y, z > 0$ và $xyz = 1$. Theo AM-GM: $a^3 + 2 \ge 3a$, nên

$$\frac{a^3 + 5}{a^3(b + c)} \ge \frac{3a + 3}{a^3(b + c)} = \frac{3a^2bc + 3a^2b^2c^2}{a^3(b + c)} = \frac{3(x + x^2)}{y + z}.$$

Cộng ba bất đẳng thức tương tự rồi áp dụng BĐT Nesbitt $\sum \dfrac{x}{y + z} \ge \dfrac{3}{2}$ và $\sum \dfrac{x^2}{y + z} \ge \dfrac{x + y + z}{2} \ge \dfrac{3}{2}$ (vì $x + y + z \ge 3\sqrt[3]{xyz} = 3$), ta được tổng $\ge 3\left(\dfrac{3}{2} + \dfrac{3}{2}\right) = 9$. Đẳng thức khi $a = b = c = 1$. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Tuyên dương các bạn ở Tiền Giang, Nghệ An, Hà Tĩnh, Quảng Nam, Bình Định, Hưng Yên, Thanh Hóa, Long An, Bến Tre, Quảng Ngãi, Quảng Bình.

## Bài T7/424

**Đề bài.** Giải phương trình $\left(x^3 + \dfrac{1}{x^3} + 1\right)^4 = 3\left(x^4 + \dfrac{1}{x^4} + 1\right)^3$.

**Lời giải.** Theo BĐT Bunyakovsky cho $(1, 1, 1)$ và $(x^4, x^{-4}, 1)$: $3(x^4 + x^{-4} + 1) \ge (x^2 + x^{-2} + 1)^2$. Tiếp tục áp dụng Bunyakovsky cho $(x^2, x^{-2}, 1)$ và $(x^4, x^{-4}, 1)$:

$$3\left(x^4 + \frac{1}{x^4} + 1\right)^3 \ge \left(x^2 + \frac{1}{x^2} + 1\right)^2\left(x^4 + \frac{1}{x^4} + 1\right)^2 \ge \left(x^3 + \frac{1}{x^3} + 1\right)^4.$$

Đẳng thức xảy ra khi và chỉ khi $x = 1$. Vậy phương trình có nghiệm duy nhất $x = 1$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn ở Thái Bình, Hà Nội, Nghệ An, Hà Tĩnh, Đồng Tháp, Phú Yên.

## Bài T8/424

**Đề bài.** Tam giác $ABC$ có $\widehat{BAC} < 90^\circ$; điểm $P$ nằm trong tam giác sao cho $\widehat{BAP} = \widehat{ACP}$ và $\widehat{CAP} = \widehat{ABP}$. Gọi $M, N$ là tâm nội tiếp $\triangle ABP, \triangle ACP$; $R$ là bán kính ngoại tiếp $\triangle AMN$. Chứng minh $\dfrac{1}{R} = \dfrac{1}{AB} + \dfrac{1}{AC} + \dfrac{1}{AP}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-t8-424.svg' | relative_url }}" alt="Hình vẽ Bài T8/424">
  <figcaption>Hình vẽ Bài T8/424</figcaption>
</figure>

Gọi $E = PM \cap AB$, $F = PN \cap AC$. Từ $\triangle APB \backsim \triangle CPA$ (g.g) suy ra $\widehat{APB} = \widehat{APC} = 180^\circ - \widehat{BAC}$, nên $\widehat{EPF} = 180^\circ - \widehat{BAC}$, tứ giác $AEPF$ nội tiếp và $AE = AF$.

Theo tính chất phân giác: $\dfrac{PM}{EM} = \dfrac{AP}{AE} = \dfrac{AP}{AF} = \dfrac{PN}{NF} \Rightarrow MN \parallel EF$. Do $EF = 2AE\sin\dfrac{\widehat{BAC}}{2}$ nên $MN = \dfrac{2AE \cdot AP}{AP + AE}\sin\dfrac{\widehat{BAC}}{2}$. Theo định lí sin trong $\triangle AMN$:

$$\frac{1}{R} = \frac{2\sin\widehat{MAN}}{MN} = \frac{1}{AP} + \frac{1}{AE}. \tag{1}$$

Lại có $AE = \dfrac{AB \cdot AP}{BP + AP} = AF = \dfrac{AC \cdot AP}{AP + CP}$ và $AB \cdot AP = AC \cdot BP$, $AC \cdot AP = AB \cdot CP$, suy ra $\dfrac{1}{AE} = \dfrac{1}{AB} + \dfrac{1}{AC}$ (2). Từ (1) và (2) có đpcm. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Tuyên dương các bạn ở Hà Nội, Hải Phòng, Hòa Bình, Vĩnh Phúc, Hưng Yên, Nam Định, Thái Bình, Nghệ An, Phú Yên, Long An, TP. Hồ Chí Minh.

## Bài T9/424

**Đề bài.** Giải phương trình $[x]^3 + 2x^2 = x^3 + 2[x]^2$.

**Lời giải.** Mọi $x \in \mathbb{Z}$ đều là nghiệm. Với $x \notin \mathbb{Z}$, viết PT dưới dạng $(x - [x])A = 0$ với $A = x^2 + x[x] + [x]^2 - 2(x + [x])$. Nếu $x < 0$ hoặc $x \ge 2$ thì $A > 0$. Do đó chỉ xét $0 \le x < 2$:
- $[x] = 0 \Rightarrow x^2 - 2x = 0 \Rightarrow x \in \{0; 2\}$ (loại vì $x \notin \mathbb{Z}$).
- $[x] = 1 \Rightarrow x^2 - x - 1 = 0 \Rightarrow x = \dfrac{1 + \sqrt{5}}{2}$ (thỏa mãn).

Vậy tập nghiệm là $\mathbb{Z} \cup \left\{\dfrac{1 + \sqrt{5}}{2}\right\}$. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Hoan nghênh các bạn THCS giải đúng ở Phú Thọ, Hà Nội, Vĩnh Phúc.

## Bài T10/424

**Đề bài.** Bên trong hình vuông $H$ cạnh $1$ có $n$ hình tròn $C_1, \dots, C_n$ tổng diện tích lớn hơn $n - 1$. Chứng minh tồn tại một điểm thuộc tất cả $n$ hình tròn.

**Lời giải (theo Chu Tự Tài, THPT Diễn Châu 2, Nghệ An).** Ta có $S(C_i) = 1 - S(H \setminus C_i)$, nên $\sum_{i=1}^n S(H \setminus C_i) < 1$. Suy ra

$$S\!\left(H \setminus \bigcap_{i=1}^n C_i\right) = S\!\left(\bigcup_{i=1}^n (H \setminus C_i)\right) \le \sum_{i=1}^n S(H \setminus C_i) < 1 \Rightarrow S\!\left(\bigcap_{i=1}^n C_i\right) > 0.$$

Do đó $\bigcap_{i=1}^n C_i \ne \varnothing$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Bạn Hoàng Đỗ Kiên (Vĩnh Phúc) nhận xét đúng rằng kết quả vẫn đúng cho $n$ hình phẳng bất kì. Tuyên dương các bạn ở Hà Nội, Thừa Thiên - Huế, Hải Phòng, Vĩnh Phúc.

## Bài T11/424

**Đề bài.** Phương trình $a_0x^n + a_1x^{n-1} + \dots + a_n = 0$ có $n$ nghiệm thực phân biệt ($a_1 \ne 0$). Chứng minh $\dfrac{n - 1}{n} > \dfrac{2a_0a_2}{a_1^2}$.

**Lời giải.** Theo định lí Viète: $\sum x_i = -\dfrac{a_1}{a_0}$, $\sum_{i < j} x_ix_j = \dfrac{a_2}{a_0}$, suy ra $\sum x_i^2 = \dfrac{a_1^2 - 2a_0a_2}{a_0^2}$. Theo BĐT Bunyakovsky nghiêm ngặt (do các nghiệm phân biệt): $n\sum x_i^2 > \left(\sum x_i\right)^2$, tức $\dfrac{n(a_1^2 - 2a_0a_2)}{a_0^2} > \dfrac{a_1^2}{a_0^2} \Leftrightarrow \dfrac{n - 1}{n} > \dfrac{2a_0a_2}{a_1^2}$. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Có thể chứng minh bằng định lí Rolle lấy đạo hàm $n - 2$ lần.

## Bài T12/424

**Đề bài.** Tam giác $ABC$ có tâm ngoại tiếp $O$, tâm nội tiếp $I$, tâm bàng tiếp góc $A$ là $I_a$. $AI \cap BC = D$, $BI \cap CA = E$. Đường thẳng qua $I$ vuông góc $OI_a$ cắt $AC$ tại $M$. Chứng minh $DE$ đi qua trung điểm của $IM$.

**Lời giải.** Dùng hai bổ đề:
- *Bổ đề 1 (h. 1):* Trong tam giác nhọn $ABC$ có tâm đường tròn Euler $E$, các đường cao $AX, BY, CZ$ đồng quy tại $H$, $M = BH \cap XZ$, $N = CH \cap XY$ thì $AE \perp MN$. *(Chứng minh qua trục đẳng phương của $(E)$ và $(K) = (HBC)$, kết hợp $E$ là trung điểm $AK$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-t12-424-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1 Bài T12/424">
  <figcaption>Hình 1 (Bổ đề 1)</figcaption>
</figure>

- *Bổ đề 2 (h. 2):* Với hai phân giác trong $BE, CF$ của $\triangle ABC$ thì $I_aO \perp EF$. *(Áp dụng Bổ đề 1 cho $\triangle I_aI_bI_c$ với tâm Euler $O$ và trực tâm $I$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-t12-424-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2 Bài T12/424">
  <figcaption>Hình 2 (Bổ đề 2)</figcaption>
</figure>

*Trở lại bài toán (h. 3):* Gọi $L = AD \cap EF$. Ta có hàng điểm điều hòa $(IADL) = -1 \Rightarrow E(IADL) = -1$. Theo Bổ đề 2 có $I_aO \perp EF$, suy ra $IM \parallel EF$. Do tính chất chùm điều hòa, $ED$ đi qua trung điểm của $IM$. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-t12-424-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài T12/424">
  <figcaption>Hình 3</figcaption>
</figure>

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương các bạn ở Nghệ An, Hưng Yên, Thái Bình, Thừa Thiên - Huế, Đà Nẵng, Long An, Hà Tĩnh, Hà Nội.

## Bài L1/424

**Đề bài.** Theo sơ đồ hình vẽ ($c = 540\text{ m}$, $AD \parallel BM$, $AB \perp AD$): người thứ nhất đi từ $A$ tới $D$ với vận tốc $v = 4\text{ m/s}$ trong thời gian $t$; người thứ hai đi từ $B$ tới $M$ với $v' = 13\text{ m/s}$ rồi từ $M$ tới $D$ với $v'' = 5\text{ m/s}$. Hai người xuất phát cùng lúc và gặp nhau tại $D$. Tìm: 1) Thời gian $t$ nhỏ nhất; 2) Độ dài $AD, BM, MD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-l1-424.svg' | relative_url }}" alt="Sơ đồ chuyển động Bài L1/424">
  <figcaption>Hình vẽ Bài L1/424</figcaption>
</figure>

**Lời giải.** Gọi $t_1$ là thời gian đi đoạn $BM$, ta có $BM = 13t_1$, $MD = 5(t - t_1)$, $AD = 4t$. Từ hình vẽ: $4t = 13t_1 + \sqrt{25(t - t_1)^2 - 540^2} \Rightarrow t = \sqrt{25t_1^2 + 32400} - 3t_1$. Lấy đạo hàm theo $t_1$ tìm cực tiểu được $t_1 = 27\text{ s}$, $t_{\min} = 144\text{ s}$. Khi đó $AD = 576\text{ m}$, $BM = 351\text{ m}$, $MD = 585\text{ m}$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương các bạn ở Nghệ An, Thanh Hóa, Thái Nguyên, Hòa Bình, Phú Yên, Bắc Ninh, Hà Nội, Đồng Tháp.

## Bài L2/424

**Đề bài.** Hai thanh vật liệu khác nhau cùng độ dài $L$, tiết diện $S$, ghép nối đầu với nhau và kẹp cố định hai đầu ngoài ở nhiệt độ $T$ (không ứng suất ban đầu). Nung nóng cả hai thanh thêm $\Delta T$. Biết hệ số nở dài $\alpha_1, \alpha_2$ và suất Young $E_1, E_2$. a) Chứng minh mặt tiếp xúc dịch chuyển $\Delta L = \left(\dfrac{\alpha_1E_1 - \alpha_2E_2}{E_1 + E_2}\right)L\Delta T$. b) Tính lực nén tại mặt tiếp xúc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-10-l2-424.svg' | relative_url }}" alt="Hai thanh vật liệu ghép nối Bài L2/424">
  <figcaption>Hình vẽ Bài L2/424</figcaption>
</figure>

**Lời giải.**
a) Độ nén thực tế của hai thanh là $\Delta L_1 = \alpha_1 L\Delta T - \Delta L$ và $\Delta L_2 = \alpha_2 L\Delta T + \Delta L$. Tại mặt tiếp xúc cân bằng áp suất $\mathscr{P}_1 = \mathscr{P}_2$:

$$E_1\alpha_1\Delta T - \frac{\Delta L}{L}E_1 = E_2\alpha_2\Delta T + \frac{\Delta L}{L}E_2 \Rightarrow \Delta L = \left(\frac{E_1\alpha_1 - E_2\alpha_2}{E_1 + E_2}\right)L\Delta T.$$

b) Thay $\Delta L$ vào công thức áp suất suy ra $\mathscr{P}_1 = \dfrac{E_1E_2\Delta T(\alpha_1 + \alpha_2)}{E_1 + E_2}$ và lực nén tại mặt tiếp xúc là

$$F_1 = S\mathscr{P}_1 = \frac{SE_1E_2\Delta T(\alpha_1 + \alpha_2)}{E_1 + E_2}. \quad \blacksquare$$

*Nhận xét (Nguyễn Văn Thuận):* Tuyên dương các bạn ở Quảng Ngãi, Tiền Giang, Hưng Yên.
