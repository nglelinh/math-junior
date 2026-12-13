---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 32/65 – Bài 36/65)"
slug: "04-giai-bai-ky-truoc"
section: "Giải bài kỳ trước"
author: "Cao Văn Kinh, N. Đ. T., Nguyễn Mạnh Cảng, Ngô Xuân Sơn, Hoàng Chúng"
issue: 13
month: "10"
year: 1965
magazine_pages: "5–8"
lang: vi
permalink: /thtt/13/04-giai-bai-ky-truoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 32/65

**Đề bài.** Xuân và Hạ cùng ở thành phố $A$, Thu ở thành phố $B$. Xuân đi từ $A$ lúc $10\text{g}36'$ đến $B$ lúc $16\text{g}21'$. Hạ đi từ $A$ lúc $10\text{g}$, đến $B$ lúc $13\text{g}30'$. Thu đi từ $B$ lúc $10\text{g}30'$ đến $A$ lúc $15\text{g}06'$. Hãy xác định:

1. Thời gian khi Xuân cách đều hai bạn.
2. Thời gian khi Hạ ở vào vị trí cách Thu một khoảng gấp hai lần khoảng cách đến Xuân.
3. Những vị trí nào của $AB$ sao cho khi Xuân, Hạ, Thu đi qua đấy thì khoảng thời gian người này cách người kia bằng nhau.

**Lời giải.** Gọi độ dài của quãng đường $AB$ là $L\text{ km}$.

Tốc độ của Xuân:

$$V_x = \frac{L}{16\text{g}21' - 10\text{g}36'} = \frac{4L}{23}\text{ km/giờ}.$$

Tốc độ của Hạ:

$$V_h = \frac{L}{13\text{g}30' - 10\text{g}} = \frac{2L}{7}\text{ km/giờ}.$$

Tốc độ của Thu:

$$V_t = \frac{L}{15\text{g}06' - 10\text{g}30'} = \frac{5L}{23}\text{ km/giờ}.$$

### Câu thứ nhất

**a)** Lúc Hạ gặp Thu là lúc Xuân cách đều hai bạn.

Gọi $x$ là thời điểm ấy:

$$(x - 10)V_h + (x - 10{,}50)V_t = L \Rightarrow x \approx 12\text{g}12'.$$

**b)** Lúc Xuân ở giữa Thu và Hạ.

Gọi $y$ là thời điểm mà Xuân gặp Thu và tính $y$:

$$(y - 10{,}6)V_x + (y - 10{,}5)V_t = L \Rightarrow y = 13\text{g}06'.$$

*(Nguyên văn bản in ghi nhầm là $10\text{g}06'$, tính chính xác là $y = \frac{131}{10} = 13{,}1\text{ giờ} = 13\text{g}06'$ như dùng ở bước kế tiếp.)*

Gọi $z$ là thời điểm mà Xuân cách đều Hạ và Thu; tìm khoảng cách giữa Xuân và Thu:

$$\frac{4L(z - 13{,}10)}{23} + \frac{5L(z - 13{,}10)}{23} = \frac{9L\left(z - \frac{131}{10}\right)}{23}.$$

Tìm khoảng cách giữa Xuân và Hạ:

$$\frac{(z - 10)2L}{7} - \frac{4L(z - 10{,}6)}{23} = \frac{L(18z - 163{,}2)}{161}.$$

Cho hai khoảng cách ấy bằng nhau để tìm ra:

$$\frac{9L\left(z - \frac{131}{10}\right)}{23} = \frac{L(18z - 163{,}2)}{161} \Rightarrow z \approx 14\text{g}43'.$$

Nghiệm này không thích hợp vì lúc bấy giờ Hạ đã đến $B$ ($13\text{g}30'$) và đề bài cũng không nói gì về Hạ có tiếp tục đi nữa không và đi theo hướng nào.

### Câu thứ hai

Gọi $t$ là thời điểm phải tìm. Xác định quãng đường giữa Hạ và Thu:

$$L - \left[(t - 10)\frac{2L}{7} + (t - 10{,}5)\frac{5L}{23}\right] = \frac{L(1977 - 162t)}{322}.$$

Xác định quãng đường giữa Hạ và Xuân:

$$\frac{L(18t - 163{,}2)}{161}.$$

Tìm $t$:

$$2 \cdot \frac{L(18t - 163{,}2)}{161} = \frac{L(1977 - 162t)}{322} \Rightarrow t \approx 11\text{g}15'.$$

Trường hợp này cũng có thể xảy ra lúc Xuân ở chính giữa Hạ và Thu, tức là lúc $14\text{g}43'$ (theo câu 1) nhưng lúc này Hạ đã đến $B$ rồi.

### Câu thứ ba

Có ba vị trí:
- Vị trí thứ nhất là $M$: đặt $AM = S$, Hạ đến trước, rồi Xuân rồi Thu.
- Vị trí thứ hai là $N$: đặt $AN = p$, Hạ, Thu rồi Xuân.
- Vị trí thứ ba là $H$: đặt $AH = q$, Thu, Hạ rồi Xuân.

1) Muốn đi hết quãng đường $S$, Hạ phải mất một thời gian là $\frac{7S}{2L}$. Trong thời gian này Xuân đã đi tới $A_1$:

$$AA_1 = \left(\frac{7S}{2L} - 0{,}6\right)\frac{4L}{23}.$$

Trong thời gian này Thu đã đi tới $B_1$:

$$BB_1 = \left(\frac{7S}{2L} - 0{,}5\right)\frac{5L}{23}.$$

Do đó Xuân còn cách $M$:

$$S - \left(\frac{7S}{2L} - 0{,}6\right)\frac{4L}{23} = \frac{9S + 2{,}4L}{23}.$$

Thu còn cách $M$ là:

$$(L - S) - \left(\frac{7S}{2L} - 0{,}5\right)\cdot\frac{5L}{23} = \frac{51L - 81S}{46}.$$

Bây giờ tìm $AM = S$:

$$\frac{(51L - 81S)\cdot 23}{46 \times 5L} = 2 \cdot \frac{(9S + 2{,}4L)\cdot 23}{23 \times 4L}$$

và

$$S = \frac{13L}{42}.$$

Tương tự như vậy, tính được:

2) $AN = p = \frac{14L}{123}$,

3) $AH = q = \frac{38L}{39}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-02-bai32-do-thi-chuyen-dong.svg' | relative_url }}" alt="Đồ thị biểu diễn sự chuyển động của Hạ, Thu và Xuân">
  <figcaption>Hình 2 — Giải Bài 32/65 bằng phương pháp đồ thị.</figcaption>
</figure>

Đó là phép giải theo phương pháp đại số. Có thể giải đơn giản hơn bằng hình học. Vẽ đồ thị biểu diễn sự chuyển động của ba người: đường $H$ (Hạ), $T$ (Thu), $X$ (Xuân). Giao điểm $C$ của $H$ và $T$ giúp ta xác định lúc Hạ gặp Thu và trả lời câu hỏi 1. Để trả lời câu 2, phải vẽ đường song song với $AB$, cắt $X, H, T$ tương ứng ở $N_1, N_3, N_2$ sao cho $N_2N_3 = 2 \cdot N_1N_3$. Muốn vậy chỉ cần vẽ $P_1P_2 \parallel AB$ ($P_1$ trên $X$, $P_2$ trên $T$), trên đó lấy $P_3$ sao cho $P_2P_3 = 2P_1P_3$. Đường thẳng $EP_3$ cắt $H$ ở $N_3$ phải tìm. Các bạn hãy vẽ tiếp hình để giải câu 3.

**Nhận xét.** Hầu hết bài giải đều không đầy đủ, thiếu mặt này hoặc mặt khác, cũng có những bài giải không đúng. Tuy thế cũng có bạn như bạn Nguyễn Hữu Chiến (10B Hải Hậu, Nam Định) đã giải đúng. Trong bài giải này bạn Chiến đã có những suy nghĩ về những giả thiết phụ của bài toán, nhưng vẫn chưa có ý nghĩ nên tìm cách nào giải cho gọn tức là cách dùng đồ thị kèm theo hình học. Bạn Nguyễn Tố Như (10D Diễn Châu, Nghệ An) cũng làm đúng được phần lớn. Bạn Mai Ngoan đã có ý nghĩ dùng đồ thị nhưng giải không rõ ràng, không đầy đủ.

*Cao Văn Kinh*

## Bài 33/65

**Đề bài.** Qua hai điểm $A, B$ vẽ hai nửa đường thẳng chéo nhau $d_1$ và $d_2$. Hai điểm $M$ và $N$ tương ứng chạy trên $d_1$ và $d_2$. $I$ là trung điểm của $MN$. Tìm quỹ tích của $I$ trong các trường hợp:

a) $AM = BN$.

b) $AM + BN = 2l$ ($l$ là độ dài không đổi cho trước).

**Lời giải của các bạn Nguyễn Viết Thạch (10A cấp 3 thị xã Hưng Yên), Trần Văn Vàng (10A Hùng Vương Phú Thọ):**

### a) $AM = BN$

Qua $d_2$ vẽ mặt phẳng $P \parallel d_1$. Chiếu $d_1$ theo phương $\parallel AB$ xuống $P$ được $d_1'$. Khi đó $M$ chiếu thành $M'$ và $I$ chiếu thành $I'$ (Hình 1). Do $AM = BN$ nên $BM' = BN$. Tam giác $M'BN$ cân, $I'$ là trung điểm của $M'N$ (vì là hình chiếu của trung điểm $I$). Như vậy khi $M, N$ di động sao cho $AM = BN$ thì $M', N$ di động và có $M'B = BN$, tức $I'$ luôn di động trên đường phân giác của góc $\widehat{M'BN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-03-bai33-hinh1.svg' | relative_url }}" alt="Bài 33/65 Hình 1: Phép chiếu xuống mặt phẳng P song song với d1">
  <figcaption>Hình 1 — Trường hợp $AM = BN$.</figcaption>
</figure>

Ta lại có $II' \parallel \frac{MM'}{2} \parallel \frac{AB}{2}$ (và $II' = \frac{MM'}{2} = \frac{AB}{2}$) cho nên khi $I'$ chạy trên đường phân giác của $\widehat{M'BN}$ thì $I$ chạy trên đường $\Delta \parallel$ đường phân giác ấy và đi qua trung điểm $J$ của $AB$.

Ngược lại lấy bất kỳ điểm $I$ nào trên $\Delta$, chiếu theo phương $\parallel AB$ xuống $P$ được $I'$ thì $I'$ luôn nằm trên đường phân giác của góc hợp bởi $d_1'$ và $d_2$. Qua $I'$ ta vẽ đường vuông góc với phân giác này, cắt $d_1'$ và $d_2$ ở $M'$ và $N$. Kẻ $M'M \parallel AB$, ta thấy ngay $II' \parallel \frac{M'M}{2}$ và $II' = \frac{M'M}{2}$. Vậy $I$ là trung điểm của $MN$.

Tóm lại: khi $M, N$ chạy trên $d_1$ và $d_2$ sao cho $AM = BN$ thì quỹ tích của $I$ sẽ là nửa đường thẳng $\Delta$ đi qua trung điểm $J$ của đoạn $AB$ và $\parallel$ đường phân giác của góc hợp bởi $d_1'$ và $d_2$.

### b) $AM + BN = 2l$

Ta cũng làm phép chiếu như trường hợp a).

Trên $Bd_1'$ lấy điểm $E$ và trên $Bd_2$ lấy điểm $F$ sao cho $EB = BF = l$. Tam giác $EBF$ là cân. Từ $N$ kẻ $NC \parallel Bd_1'$. Tam giác $CNF$ cũng cân nên $NC = NF$. Mặt khác do $M'B + BN = 2l$ nên thấy ngay $EM' = NF$. Như vậy $NC \parallel EM'$ và $NC = EM'$. Tứ giác $ENCM'$ là hình bình hành, do đó $EC$ cắt $NM'$ đúng ở trung điểm $I'$. Vì $M$ bất kỳ cho nên ta bảo trung điểm $I'$ của $NM'$ luôn nằm trên $EF$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-04-bai33-hinh2.svg' | relative_url }}" alt="Bài 33/65 Hình 2: Trường hợp AM + BN = 2l">
  <figcaption>Hình 2 — Trường hợp $AM + BN = 2l$.</figcaption>
</figure>

Khi $MN$ di động với điều kiện $MA + BN = 2l$ thì $I'$ luôn chạy trên $EF$. Như vậy $I$ trung điểm của $MN$ sẽ luôn chạy trên đoạn thẳng $\parallel EF$ và nằm trong mặt phẳng cách đều hai nửa đường thẳng $Ad_1$ và $Bd_2$.

Ngược lại lấy một điểm $I$ bất kỳ nằm trên đoạn thẳng này thì bất kỳ các đoạn $MN$ nào có $M$ chạy trên $Ad_1$ và $N$ chạy trên $Bd_2$ mà nhận $I$ làm trung điểm thì đều thỏa mãn $AM + BN = 2l$.

Thật vậy, chiếu $MN$ xuống $P$ ta có hình chiếu $I'$ của $I$ cũng là trung điểm của $M'N$. Kẻ $NC \parallel Bd_1'$: ta thấy hai tam giác $EI'M'$ và $CI'N$ bằng nhau vì có $I'N = I'M'$, $\widehat{I'NC} = \widehat{I'M'E}$ (so le), $\widehat{CI'N} = \widehat{EI'M'}$ (đối đỉnh). Vậy $NC = EM'$, nhưng vì $NC \parallel BE$ nên $\triangle FNC$ cân tức $NC = NF$, như thế ta có $NF = EM'$.

Vậy $BM' + BN = BE + BF = 2l$, do đó $AM + BN = 2l$.

Tóm lại: quỹ tích trung điểm $I$ của đoạn $MN$ khi $M$ chạy trên $Ad_1$ và $N$ chạy trên $Bd_2$ sao cho $AM + BN = 2l$ ($l$ là độ dài không đổi) là đoạn thẳng $\parallel EF$ và nằm trong mặt phẳng cách đều hai nửa đường thẳng $Ad_1$ và $Bd_2$.

**Cách giải khác** (của bạn Hồ Trọng Chi, 10A cấp 3 Đống Đa Hà Nội và Vũ Hoài Chương, lưu học sinh Việt Nam ở Hungari):

- *Trường hợp $AM = BN$:* Từ điểm giữa $J$ của $AB$ kẻ hai nửa đường thẳng $Jd_1' \parallel Ad_1$ và $Jd_2' \parallel Bd_2$. Chiếu $M$ và $N$ theo phương song song với $AB$ xuống $Jd_1'$ và $Jd_2'$ có $M'$ và $N'$. Thấy ngay $JM' = JN'$ và $MN$ cắt $M'N'$ tại trung điểm $I$. Rõ ràng quỹ tích của $I$ là đường phân giác của góc $\widehat{M'JN'}$ (Hình 3).
- *Trường hợp $AM + BN = 2l$:* Cũng lý luận tương tự như ở cách giải trên nhưng ở mặt phẳng hợp bởi $d_1'$ và $d_2'$. Thấy ngay quỹ tích của $I$ là cạnh đáy của tam giác cân có đỉnh là $J$, cạnh bên nằm trên $d_1'$, $d_2'$ và có độ dài bằng $l$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-05-bai33-hinh3.svg' | relative_url }}" alt="Bài 33/65 Hình 3: Cách giải qua trung điểm J của AB">
  <figcaption>Hình 3 — Cách giải qua trung điểm $J$ của $AB$.</figcaption>
</figure>

*N. Đ. T.*

## Bài 34/65

**Đề bài.** Chứng minh rằng tổng tất cả các số (nguyên, dương) có $n$ chữ số ($n > 2$) bằng:

$$494\underbrace{99\ldots 9}_{n-3}55\underbrace{00\ldots 0}_{n-2}.$$

**Lời giải.** Tất cả các số (nguyên, dương) có $n$ chữ số lập thành một cấp số cộng có: công sai là $1$, số hạng đầu $10^{n-1}$, số hạng cuối $10^n - 1$, số các số hạng $(10^n - 1) - 10^{n-1} + 1 = 9 \cdot 10^{n-1}$.

Tổng $S$ của chúng là:

$$\begin{aligned}
S &= \frac{1}{2}(10^{n-1} + 10^n - 1) \cdot 9 \cdot 10^{n-1} \\
  &= (10^{n-1} + 10^n - 1) \cdot 45 \cdot 10^{n-2} \\
  &= (11 \cdot 10^{n-1} - 1) \cdot 45 \cdot 10^{n-2} \\
  &= (495 \cdot 10^{n-1} - 45) \cdot 10^{n-2}. \tag{1}
\end{aligned}$$

Với điều kiện $n > 2$ thì

$$495 \cdot 10^{n-1} - 45 = 494\underbrace{99\ldots 9}_{n-3}55$$

và do đó:

$$S = 494\underbrace{99\ldots 9}_{n-3}55\underbrace{00\ldots 0}_{n-2}. \tag{1'}$$

**Nhận xét.**
1. Nói chung các bạn đều giải theo cách này, song trong bài giải của mình, các bạn chưa chỉ rõ giả thiết $n > 2$ được dùng ở đâu. Theo cách giải trên, giả thiết $n > 2$ được dùng khi chuyển từ công thức $(1)$ tới công thức $(1')$. (Công thức $(1)$ có hiệu lực cho mọi $n$ nguyên, dương).
2. Có bạn biến đổi từ số $494\underbrace{99\ldots 9}_{n-3}55\underbrace{00\ldots 0}_{n-2}$ để đi đến $\frac{1}{2}(10^{n-1} + 10^n - 1) \cdot 9 \cdot 10^{n-1}$, cách này dài hơn cách trên.

*Nguyễn Mạnh Cảng*

## Bài 35/65

**Đề bài.** Cho hàm số:

$$f(x) = \left(x^2 \frac{\sin 2x \cdot \cot x}{1 + \cos 2x}\right)^{3/2}.$$

Tính đạo hàm tại điểm $x = -1$ và $x = 0$ nếu có.

**Lời giải của Trần Trung Hiếu (10D trường Lê Hồng Phong Nam Định).**

Đặt điều kiện:

$$\begin{cases}
\cot x \text{ xác định khi } \sin x \ne 0 \Rightarrow x \ne k\pi, \\
\cos x \ne 0 \Rightarrow x \ne \frac{\pi}{2} + k\pi.
\end{cases}$$

Tóm lại: $x \ne k\frac{\pi}{2}$.

Vì $\frac{\sin 2x \cot x}{2\cos^2 x} = \frac{2\sin x \cos x \cot x}{2\cos^2 x} = 1$, vậy

$$f(x) = (x^2)^{3/2} = \sqrt{(x^2)^3} = |x|^3.$$

Tìm đạo hàm tại $x = -1 < 0$: $f'(x) = -3x^2 \Rightarrow f'(-1) = -3$.

Tại $x = 0$ hàm số không xác định vì $\cot x$ không xác định.

**Nhận xét.**
- Trong lập luận bạn Hiếu còn có thiếu sót sau:
  Không phải ta có $f(x) = x^3$ khi $x \ge 0$ và $f(x) = -x^3$ khi $x < 0$, mà ta có:

$$f(x) = \begin{cases}
x^3 & \text{với } x > 0,\ x \ne k\frac{\pi}{2}\ (k \text{ nguyên dương}), \\
{}-x^3 & \text{với } x < 0,\ x \ne k\frac{\pi}{2}\ (k \text{ nguyên âm}).
\end{cases}$$

  Tại $x = 0$ phải kết luận là hàm số không có đạo hàm.
- Trong số các bài gửi về chỉ có bài của bạn Hiếu và bạn Lê Văn Hốt (10C trường cấp III Hưng Yên) là giải đúng (tuy lập luận còn đôi chỗ thiếu sót). Các bài khác sai là vì cho rằng $f(x) = (x^2)^{3/2} = x^3$ hay cho rằng $f(0) = 0$.

*Ngô Xuân Sơn*

## Bài 36/65

**Đề bài.** Cho một vòng tròn và 3 điểm bất kỳ nằm trên nó. Dựng một tứ giác ngoại tiếp vòng tròn đó, có ba cạnh đi qua 3 điểm đã cho đồng thời tứ giác ấy có thể nội tiếp được trong một vòng tròn khác.

**Lời giải.** Giả sử đã dựng được tứ giác $ABCD$ thỏa mãn điều kiện của đầu bài (Hình 1) ($M, N, P$ là ba điểm cho trước trên vòng tròn đã cho). Ta có $\widehat{A} + \widehat{C} = 180^\circ$, do đó

$$\text{số đo } (\overset{\frown}{MP'P} - \overset{\frown}{MP}) + \text{số đo } (\overset{\frown}{P'MN} - \overset{\frown}{P'N}) = \text{số đo } 2(\overset{\frown}{MP'} + \overset{\frown}{NP}) = 180^\circ,$$

tức là $MN \perp PP'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-06-bai36-hinh1.svg' | relative_url }}" alt="Bài 36/65 Hình 1: Tứ giác ABCD ngoại tiếp và nội tiếp với MN vuông góc PP'">
  <figcaption>Hình 1 — Điều kiện vuông góc $MN \perp PP'$.</figcaption>
</figure>

Suy ra cách dựng: qua $P$ dựng đường vuông góc với $MN$, cắt vòng tròn đã cho ở $P'$; qua bốn điểm $M, N, P, P'$ dựng tiếp tuyến với vòng tròn, ta được tứ giác $ABCD$.

Có thể chứng minh dễ dàng rằng $ABCD$ là tứ giác nội tiếp được đường tròn, tức là tứ giác cần dựng.

Tứ giác $ABCD$ dựng được nếu $I$, giao điểm của $MN$ và $PP'$, nằm ở trong vòng tròn. Do đó: nếu tam giác $MNP$ có ba góc nhọn thì ta có ba nghiệm hình (các tứ giác xác định bởi tiếp tuyến tại $M, N, P, P'$ — $M, N, P, M'$ — $M, N, P, N'$) (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-07-bai36-hinh2.svg' | relative_url }}" alt="Bài 36/65 Hình 2: Ba nghiệm hình khi tam giác MNP nhọn">
  <figcaption>Hình 2 — Ba nghiệm hình khi $\triangle MNP$ nhọn.</figcaption>
</figure>

Nếu tam giác $MNP$ có một góc vuông hay tù thì ta chỉ có một nghiệm hình.

**Nhận xét.** Các bạn Trần Thanh Vân (trại nuôi cá cửa Hữu Thanh Hóa) và Trịnh Thị Hiền (Ty thủy sản Thanh Hóa) có lời giải đúng và đầy đủ, nhưng chưa gọn. Các bạn khác giải chưa chặt, phổ biến là thiếu biện luận về số nghiệm hình.

*Hoàng Chúng*
