---
layout: thtt_article
title: "Suy nghĩ thêm về Định lý bốn điểm"
slug: 13-suy-nghi-them-ve-dinh-ly-bon-diem
section: "Diễn đàn phương pháp giải toán"
author: "Lê Thị Ngọc Thúy (GV Khoa Tự nhiên, CĐSP Nghệ An)"
issue: 466
month: "04"
year: 2016
magazine_pages: "32–34"
pages: [34, 35, 36]
lang: vi
permalink: /thtt/466/13-suy-nghi-them-ve-dinh-ly-bon-diem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

Tạp chí Toán học & Tuổi trẻ (số 237, Tháng 3 năm 1997) đã đăng một bài viết khá hay của tác giả Võ Kim Huệ về *"Định lý bốn điểm và cách chứng minh hai đường thẳng vuông góc với nhau"*. Sau đó, tạp chí có giới thiệu thêm một số bài viết xung quanh vấn đề này. Nội dung "Định lý bốn điểm" như sau:

**Mệnh đề 1.** *Với bốn điểm $A, B, C, D$ thì $AC \perp BD \Leftrightarrow AB^2 + CD^2 = AD^2 + BC^2$.*

Chúng tôi muốn bàn thêm một vài khía cạnh khác về định lý trên.

**1.** Khi sử dụng "Định lý bốn điểm" phải dùng các phép biến đổi đại số. Nếu các phép biến đổi ấy phức tạp, cần cân nhắc xem có thể giải thuần túy bằng hình học không. Xin nêu một vài thí dụ:

### Bài toán 1
Cho hình chữ nhật $ABCD$. Đường thẳng đi qua $D$ vuông góc với đường chéo $AC$ cắt $BC$ tại $N$. Gọi $E$ và $F$ tương ứng là trung điểm của $CD$ và $CN$. Chứng minh rằng $AE \perp DF$.

**Lời giải.** *Cách 1.* Sử dụng "Định lý bốn điểm" (TH&TT số 237 tháng 3 năm 1997). Đặt $DE = EC = x$, $CF = FN = y$, $AD = BC = a$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-13-1-bai1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 về hình chữ nhật ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $AB = 2x$, $BN = a - 2y$, $BF = a - y$. Vì $DN \perp AC$ theo giả thiết, nên

$$AD^2 + CN^2 = DC^2 + AN^2 \Leftrightarrow a^2 + 4y^2 = 4x^2 + 4x^2 + (a - 2y)^2 \Leftrightarrow 2x^2 = ay. \qquad (1)$$

Áp dụng "Định lý bốn điểm" cho tứ giác lồi $ADEF$ có

$$AE \perp DF \Leftrightarrow AD^2 + EF^2 = DE^2 + AF^2 \Leftrightarrow a^2 + x^2 + y^2 = x^2 + 4x^2 + (a - y)^2 \Leftrightarrow 2x^2 = ay,$$

đúng theo $(1)$.

*Cách 2* *(Dùng thuần túy hình học).* Vì hai tam giác vuông $DAC$ và $CDN$ đồng dạng, nên hai trung tuyến tương ứng $AE$ và $DF$ chia hai tam giác đó thành những tam giác tương ứng đồng dạng. Nói riêng, hai tam giác $AEC$ và $DFN$ đồng dạng. Từ đó $\widehat{CAE} = \widehat{NDF}$, mà $AC \perp DN$ theo giả thiết nên $AE \perp DF$.

### Bài toán 2
Cho tứ giác $ABCD$ nội tiếp đường tròn $(O; R)$ và ngoại tiếp đường tròn $(I; r)$. Gọi $M, N, P, Q$ tương ứng là các tiếp điểm của $(I; r)$ với $DA, AB, BC, CD$. Chứng minh rằng $MP \perp NQ$.

**Lời giải.** *Cách 1.* Dùng "Định lý bốn điểm" (TH&TT, số 367, 1/2008). Gọi $E, F$ lần lượt là giao điểm của $PQ$ với $CI$; $MN$ với $AI$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-13-2-bai2.svg' | relative_url }}" alt="Hình 2 — Tứ giác ABCD nội tiếp (O; R) và ngoại tiếp (I; r)">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó vì tứ giác $ABCD$ nội tiếp nên $\widehat{BAD} + \widehat{BCD} = 180^\circ$. Từ tính chất tiếp tuyến ta có

$$\widehat{IAM} + \widehat{ICQ} = \frac{1}{2}(\widehat{DAB} + \widehat{BCD}) = 90^\circ.$$

Từ đó $\widehat{IAM} = \widehat{CIQ} \Rightarrow \triangle IAM \sim \triangle CIQ \Rightarrow \dfrac{IM}{CQ} = \dfrac{MA}{QI} \Rightarrow IM^2 = AM \cdot CQ$.

Tương tự, hai tam giác $INB$ và $DMI$ đồng dạng với nhau nên $IN^2 = DQ \cdot BN$.

Đặt $AM = AN = x$, $BN = BP = y$, $CP = CQ = z$, $DQ = DM = t$. Từ đó $r^2 = xz = yt$.

Mặt khác $\dfrac{1}{MF^2} = \dfrac{1}{MA^2} + \dfrac{1}{MI^2} \Rightarrow \dfrac{4}{MN^2} = \dfrac{1}{x^2} + \dfrac{1}{r^2}$ nên $MN^2 = \dfrac{4x^2r^2}{x^2 + xz} = \dfrac{4x^2z}{x + z}$.

Tương tự, $PQ^2 = \dfrac{4xz^2}{x + z}$, $NP^2 = \dfrac{4y^2t}{y + t}$, $MQ^2 = \dfrac{4yt^2}{y + t}$.

Từ đó $MN^2 + PQ^2 = \dfrac{4x^2z}{x + z} + \dfrac{4xz^2}{x + z} = 4xz = 4r^2$.

Tương tự $NP^2 + MQ^2 = \dfrac{4y^2t}{y + t} + \dfrac{4yt^2}{y + t} = 4yt = 4r^2$ nên $MN^2 + PQ^2 = NP^2 + MQ^2$. Vậy $MP \perp NQ$.

*Cách 2* *(Dùng thuần túy hình học).* Ta thấy các tứ giác $AMIN, CPIQ$ nội tiếp nên

$$\widehat{MIN} + \widehat{PIQ} = (180^\circ - \widehat{BAD}) + (180^\circ - \widehat{BCD}) = 360^\circ - (\widehat{BAD} + \widehat{BCD}) = 360^\circ - 180^\circ = 180^\circ.$$

Gọi $H$ là giao điểm của $MP$ và $NQ$. Trong đường tròn $(I; r)$, có $\text{sđ }\widehat{MHN} = \dfrac{\text{sđ }\widehat{MN} + \text{sđ }\widehat{PQ}}{2} = \dfrac{\widehat{MIN} + \widehat{PIQ}}{2} = 90^\circ$ nên $MP \perp NQ$.

**2.** Nói vậy không phải hạ thấp giá trị "Định lý bốn điểm". Thực tế, có nhiều bài toán giải được nhờ sử dụng "Định lý bốn điểm", nhưng một lời giải "thuần túy hình học" chúng tôi chưa tìm được (xem thêm phần bài tập). Nhưng điều thứ hai chúng tôi muốn lưu ý: chính nhờ vào "các phép biến đổi đại số" mà việc sử dụng "Định lý bốn điểm" giúp chúng ta dễ mở rộng bài toán đã cho hơn, đặc biệt khi phải có sự hỗ trợ của "công cụ lượng giác".

Bài toán sau đây rất quen thuộc với các học sinh yêu toán.

### Bài toán 3
Dựng về phía ngoài tứ giác $ABCD$ các hình vuông $ABMN, BCPQ, CDRS, DATV$ và gọi $O_1, O_2, O_3, O_4$ tương ứng là tâm các hình vuông đó. Chứng minh rằng $O_1O_3 \perp O_2O_4$.

Cách giải thường gặp là sử dụng "thuần túy hình học": Gọi $M$ là trung điểm của $AC$, chứng minh hai tam giác $O_1MO_4, O_2MO_3$ vuông cân tại $M$. Sau đó chứng minh hai tam giác $O_1MO_3, O_2MO_4$ bằng nhau để suy ra $O_1O_3 \perp O_2O_4$. Bạn đã thử dùng "Định lý bốn điểm" để giải bài toán này chưa? Riêng chúng tôi khi dùng "Định lý bốn điểm" để giải bài toán này đã thu được nhiều kết quả thú vị và tổng quát hơn. Sau đây là một trong chúng.

### Bài toán 4
Dựng về phía ngoài tứ giác $ABCD$ các tam giác cân tại $O_1, O_2, O_3, O_4$ tương ứng: $AO_1B, BO_2C, CO_3D, DO_4A$ sao cho $\widehat{O_1AB} = \widehat{O_1BA} = \alpha$, $\widehat{O_2BC} = \widehat{O_2CB} = \beta$, $\widehat{O_3CD} = \widehat{O_3DC} = \alpha$, $\widehat{O_4DA} = \widehat{O_4AD} = \beta$ với $\alpha + \beta = 90^\circ$. Chứng minh rằng $O_1O_3 \perp O_2O_4$.

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-13-3-bai4.svg' | relative_url }}" alt="Hình 3 — Tứ giác ABCD dựng các tam giác cân ra ngoài">
  <figcaption>Hình 3</figcaption>
</figure>

Đặt $AB = a, BC = b, CD = c, DA = d$. Từ giả thiết suy ra $O_1B = \dfrac{a}{2\cos\alpha}$, $O_2B = \dfrac{b}{2\cos\beta}$.

Áp dụng định lí côsin cho tam giác $O_1BO_2$ có

$$O_1O_2^2 = O_1B^2 + O_2B^2 - 2O_1B \cdot O_2B \cdot \cos(90^\circ + \widehat{ABC})$$

$$= \frac{a^2}{4\cos^2\alpha} + \frac{b^2}{4\cos^2\beta} + 2 \cdot \frac{ab}{2\cos\alpha \cdot 2\cos\beta}\sin\widehat{ABC} = \frac{a^2}{4\cos^2\alpha} + \frac{b^2}{4\cos^2\beta} + \frac{1}{\cos\alpha\cos\beta}S_{ABC}.$$

Tương tự $O_3O_4^2 = \dfrac{c^2}{4\cos^2\alpha} + \dfrac{d^2}{4\cos^2\beta} + \dfrac{1}{\cos\alpha\cos\beta}S_{ACD}$.

Do đó

$$O_1O_2^2 + O_3O_4^2 = \frac{a^2}{4\cos^2\alpha} + \frac{b^2}{4\cos^2\beta} + \frac{c^2}{4\cos^2\alpha} + \frac{d^2}{4\cos^2\beta} + \frac{1}{\cos\alpha\cos\beta}S_{ABCD}.$$

Tương tự

$$O_2O_3^2 + O_1O_4^2 = \frac{a^2}{4\cos^2\alpha} + \frac{b^2}{4\cos^2\beta} + \frac{c^2}{4\cos^2\alpha} + \frac{d^2}{4\cos^2\beta} + \frac{1}{\cos\alpha\cos\beta}S_{ABCD}$$

nên $O_1O_2^2 + O_3O_4^2 = O_2O_3^2 + O_1O_4^2$. Từ đó $O_1O_3 \perp O_2O_4$.

Bài toán 3 là trường hợp đặc biệt của bài toán 4 khi $\alpha = \beta = 45^\circ$. Với $\alpha = 30^\circ, \beta = 60^\circ$ nhận được:

### Bài toán 5
Dựng về phía ngoài tứ giác $ABCD$ các tam giác đều $ABM, BCE, CDN, DAF$ và gọi $O_1, O_2, O_3, O_4$ tương ứng là tâm các tam giác đều đó. Chứng minh $O_1O_3 \perp EF$; $O_2O_4 \perp MN$.

**3.** Để chứng minh $AC \perp BD$ trong nhiều trường hợp nên dùng kết quả sau tương đương với "Định lý bốn điểm".

**Mệnh đề 2.** *Với bốn điểm $A, B, C, D$ thì $AD \perp BC \Leftrightarrow AB^2 - AD^2 = CB^2 - CD^2$.*

### Bài toán 6
Cho $\triangle ABC$ nội tiếp đường tròn tâm $O$ với $B$ cố định và $A, C$ di động trên $(O)$. Các đường tròn bàng tiếp góc $A$ và góc $C$ tiếp xúc với $AB$ và $CB$ kéo dài tương ứng tại $M$ và $N$. Chứng minh rằng đường thẳng đi qua tâm đường tròn nội tiếp tam giác $ABC$ và vuông góc với $MN$ luôn đi qua một điểm cố định.

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-13-4-bai6.svg' | relative_url }}" alt="Hình 4 — Bài toán 6 với điểm cố định K đối xứng B qua O">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $K$ là điểm đối xứng của $B$ qua $O$ và $I$ là tâm đường tròn nội tiếp $\triangle ABC$ thì $K$ cố định. Ta sẽ chứng minh $KI \perp MN$.

Đặt $BC = a, CA = b, AB = c$ và $2p = a + b + c$. Khi đó $AM = CN = p$. Gọi $P, Q$ thứ tự là các tiếp điểm của đường tròn nội tiếp $\triangle ABC$ trên các cạnh $AB, BC$ thế thì $AP = p - a, CQ = p - c, BP = BQ = p - b$.

Ta có

$$KM^2 - KN^2 = (KA^2 + AM^2) - (KC^2 + CN^2) = KA^2 - KC^2 \quad (\text{vì } AM = CN) = BC^2 - BA^2. \qquad (1)$$

Mặt khác

$$IM^2 - IN^2 = (IP^2 + PM^2) - (IQ^2 + QN^2) = PM^2 - QN^2 \quad (\text{vì } IP = IQ)$$

$$= (AM - AP)^2 - (CN - CQ)^2 = \left[p - (p - BC)\right]^2 - \left[p - (p - AB)\right]^2 = BC^2 - BA^2. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $KM^2 - KN^2 = IM^2 - IN^2$ nên $KI \perp MN$ (đpcm).

**Lời kết.** Sau khi viết bài này, chúng tôi càng thấm thía bài học: Có không ít bài báo đã đăng trên Tạp chí *Toán học & Tuổi trẻ* đang ở dạng mở, còn bao điều bí mật giấu sau chúng chờ bạn đọc khai thác, phát hiện.

## Bài tập

Giải các bài toán sau đây bằng hai phương pháp: sử dụng "Định lý bốn điểm" hoặc dùng kiến thức "hình học thuần túy" (nếu được).

1. Dựng về phía ngoài $\triangle ABC$ các hình vuông $ABDE, ACFG$ và hình bình hành $EAGH$. Chứng minh rằng:
   a) $AH \perp BC$;
   b) Các đường thẳng $AH, BF, CD$ đồng quy.
2. Cho $\triangle ABC$ cân tại $A$. Từ trung điểm $M$ của cạnh $BC$ kẻ $MH$ vuông góc với $AC$. Gọi $N$ là trung điểm của $MH$. Chứng minh rằng $AN \perp BH$ *(Olympic Toán Bắc Kinh, 1968)*.
3. Dựng ngoài hình chữ nhật $ABCD$ các hình vuông $CDFE$ và $BCHK$. Chứng minh rằng $AE \perp FH$.
4. a) Trên cạnh $BC$ của hình vuông $ABCD$ ta lấy đoạn $BE = \dfrac{BC}{3}$, trên cạnh $DC$ kéo dài ta lấy đoạn $CF = \dfrac{BC}{2}$. Chứng minh rằng giao điểm của $AE$ và $BF$ nằm trên đường tròn ngoại tiếp hình vuông $ABCD$ *(Olympic Toán Hungari, 1951)*.
   b) Phát biểu bài toán tổng quát.
5. Cho $\triangle ABC$ cân tại $A$ nội tiếp đường tròn tâm $O$. Gọi $D$ là trung điểm của $AB$ và $E$ là trọng tâm $\triangle ACD$. Chứng minh rằng $OE \perp CE$ *(Olympic Toán Anh, 1983)*.
6. Cho ngũ giác $ABCDE$ với $\widehat{EAB} = \widehat{ABC} = 90^\circ$, $AE = BC$. Chứng minh ba đường thẳng đi qua ba đỉnh $A, B, D$ tương ứng vuông góc với các cạnh $CD, DE, AB$ đồng quy.
7. Giả sử $H$ là trực tâm và $P$ là một điểm nằm trong $\triangle ABC$. Gọi $L, M, N$ lần lượt là hình chiếu vuông góc của $H$ trên $PA, PB, PC$. Giả sử $D, E, F$ theo thứ tự là giao điểm của các đường thẳng $HL, HM, HN$ với $BC, CA, AB$. Chứng minh rằng $D, E, F$ thẳng hàng.

*Ghi chú.* Ba bài toán cuối cùng chúng tôi chưa tìm được cách giải "thuần túy hình học".
