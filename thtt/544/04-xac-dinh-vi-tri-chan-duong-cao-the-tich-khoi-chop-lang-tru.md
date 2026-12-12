---
layout: thtt_article
title: "Xác định vị trí chân đường cao trong bài toán tính thể tích khối chóp, khối lăng trụ"
slug: "04-xac-dinh-vi-tri-chan-duong-cao-the-tich-khoi-chop-lang-tru"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Nguyễn Tấn Hưng (GV THPT Ba Gia, Quảng Ngãi)"
issue: 544
month: 10
year: 2022
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/544/04-xac-dinh-vi-tri-chan-duong-cao-the-tich-khoi-chop-lang-tru/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Trước hết, xin nhắc lại một số kết quả sau thường được dùng để xác định vị trí chân đường cao trong bài toán tính thể tích khối chóp, khối lăng trụ.

- **Kết quả 1.** *Nếu hình chóp có các cạnh bên bằng nhau thì chân đường cao hạ từ đỉnh hình chóp là tâm đường tròn ngoại tiếp của đa giác đáy.*
- **Kết quả 2.** *Nếu hình chóp có các mặt bên tạo với mặt phẳng đáy các góc bằng nhau thì chân đường cao hạ từ đỉnh hình chóp là tâm đường tròn nội tiếp của đa giác đáy.*
- **Kết quả 3.** *Nếu hai mặt phẳng $(P)$ và $(Q)$ vuông góc với nhau, cắt nhau theo giao tuyến $a$ thì bất kỳ đường thẳng $b$ thuộc $(P)$ và vuông góc với $a$ thì $b$ vuông góc với $(Q)$.*
  - Từ kết quả 3 suy ra: *Nếu có mặt phẳng qua đỉnh hình chóp vuông góc mặt phẳng đáy thì đường cao hình chóp kẻ từ đỉnh thuộc mặt phẳng đó.*

Việc chứng minh các kết quả trên xin dành cho bạn đọc. Sau đây là một số thí dụ áp dụng:

**Thí dụ 1.** *Cho hình chóp $S.ABC$ có $AB = 4,\ BC = 5,\ CA = 7$ và các mặt bên đều tạo với đáy một góc $60^\circ$. Tính thể tích khối chóp đã cho.*
- **A.** $12\sqrt{3}$
- **B.** $6\sqrt{3}$
- **C.** $4\sqrt{3}$ *(Đáp án đúng)*
- **D.** $4\sqrt{6}$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 1: Hình chóp S.ABC">
</figure>

Các mặt bên đều tạo với đáy một góc như nhau nên theo kết quả 2, chân đường cao $I$ kẻ từ $S$ là tâm đường tròn nội tiếp tam giác $ABC$.

Áp dụng công thức Héron, tính diện tích đáy:
$$p = \frac{AB + BC + CA}{2} = \frac{4 + 5 + 7}{2} = 8;\qquad S_{ABC} = \sqrt{8(8 - 4)(8 - 5)(8 - 7)} = 4\sqrt{6}.$$

Kẻ $IH \perp AB$. Ta có $AB \perp (SIH) \Rightarrow AB \perp SH$ nên góc giữa mặt phẳng $(SAB)$ và $(ABC)$ là $\widehat{SHI} = 60^\circ$. Bán kính đường tròn nội tiếp $\triangle ABC$:
$$IH = r = \frac{S}{p} = \frac{4\sqrt{6} }{8} = \frac{\sqrt{6} }{2};\qquad SI = IH \cdot \tan 60^\circ = \frac{\sqrt{6} }{2}\cdot\sqrt{3} = \frac{3\sqrt{2} }{2}.$$

Thể tích hình chóp: $V = \dfrac{1}{3}\cdot 4\sqrt{6}\cdot\dfrac{3\sqrt{2} }{2} = 4\sqrt{3}$. Chọn **C**.

**Thí dụ 2.** *Cho hình lăng trụ $ABC.A'B'C'$ có đáy là tam giác vuông cân tại $A$ và $BC = 2a$. Biết $A'A = A'B = A'C = a\sqrt{5}$. Tính thể tích khối lăng trụ đã cho.*
- **A.** $2a^3$ *(Đáp án đúng)*
- **B.** $\dfrac{2}{3}a^3$
- **C.** $\sqrt{3}a^3$
- **D.** $\sqrt{5}a^3$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 2: Lăng trụ ABC.A'B'C'">
</figure>

Tam giác $ABC$ vuông cân tại $A$ nên $AB = AC = \dfrac{BC}{\sqrt{2} } = a\sqrt{2}$. Diện tích đáy $S = \dfrac{1}{2}AB \cdot AC = a^2$.

Ta có $A'A = A'B = A'C$ nên theo kết quả 1, chân đường cao $H$ kẻ từ $A'$ đến $(ABC)$ là tâm đường tròn ngoại tiếp $\triangle ABC$, tức là trung điểm cạnh $BC$. Ta có:
$$AH = \frac{BC}{2} = a;\qquad A'H = \sqrt{A'A^2 - AH^2} = \sqrt{5a^2 - a^2} = 2a.$$

Thể tích lăng trụ $V = a^2 \cdot 2a = 2a^3$. Chọn **A**.

**Thí dụ 3.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, tam giác $SBC$ đều và tam giác $SAD$ vuông tại $S$. Tính thể tích khối chóp đã cho.*
- **A.** $\dfrac{1}{2}a^3$
- **B.** $\dfrac{\sqrt{3} }{2}a^3$
- **C.** $\dfrac{\sqrt{3} }{12}a^3$ *(Đáp án đúng)*
- **D.** $\dfrac{\sqrt{3} }{4}a^3$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 3: Hình chóp S.ABCD">
</figure>

Diện tích đáy bằng $a^2$. Gọi $K, M$ lần lượt là trung điểm các cạnh $AD, BC$. Kẻ $SH \perp MK$. Ta có $BC \perp MK,\ BC \perp SM \Rightarrow BC \perp (SMK) \Rightarrow (SMK) \perp (ABCD)$.

Theo kết quả 3, $SH$ là đường cao của hình chóp $S.ABCD$. Ta có $\triangle SBC$ đều nên $SM = \dfrac{a\sqrt{3} }{2}$, tam giác $SAD$ vuông tại $S$ nên $SK = \dfrac{AD}{2} = \dfrac{a}{2}$, $MK = AB = a$.

Suy ra $SK^2 + SM^2 = MK^2 \Rightarrow \triangle SMK$ vuông tại $S$. Do đó:
$$SH = \frac{SM \cdot SK}{MK} = \frac{\dfrac{a\sqrt{3} }{2}\cdot\dfrac{a}{2} }{a} = \frac{\sqrt{3} }{4}a.$$

Thể tích hình chóp: $V = \dfrac{1}{3}a^2\cdot\dfrac{\sqrt{3} }{4}a = \dfrac{\sqrt{3} }{12}a^3$. Chọn **C**.

**Thí dụ 4.** *Cho tứ diện $ABCD$, tam giác $BCD$ vuông tại $B$, $AB = a,\ BC = a\sqrt{2},\ \widehat{ABC} = 135^\circ,\ \widehat{BAD} = 90^\circ$. Biết góc giữa hai mặt phẳng $(ABD)$ và $(BCD)$ bằng $30^\circ$, tính thể tích khối tứ diện $ABCD$.*
- **A.** $\dfrac{1}{2}a^3$ *(Đáp án đúng)*
- **B.** $a^3$
- **C.** $\dfrac{\sqrt{3} }{2}a^3$
- **D.** $\dfrac{\sqrt{6}a^3}{2}$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 4: Tứ diện ABCD">
</figure>

Gọi $K$ là hình chiếu vuông góc của $A$ trên $BD$. Kẻ đường thẳng qua $K$ song song với $BC$ và gọi $H$ là hình chiếu của $A$ lên đường thẳng đó. Vì $BD \perp BC \Rightarrow BD \perp KH$; mà $BD \perp KA \Rightarrow BD \perp (AHK) \Rightarrow (AHK) \perp (BCD)$.

Theo kết quả 3, $AH$ là đường cao của tứ diện $ABCD$ kẻ từ $A$. Kẻ $HI \perp BC$, ta có $BKHI$ là hình chữ nhật, $BI \perp (AIH) \Rightarrow BI \perp IA$. Góc $\widehat{ABI} = 45^\circ$ nên tam giác $AIB$ vuông cân tại $I$, suy ra:
$$BI = \frac{AB}{\sqrt{2} } = \frac{a}{\sqrt{2} } \Rightarrow KH = \frac{a}{\sqrt{2} }.$$

Góc giữa $(ABD)$ và $(BCD)$ là $\widehat{AKH} = 30^\circ$, suy ra:
$$AH = KH\tan 30^\circ = \frac{a}{\sqrt{6} } \quad \text{(hoặc } \widehat{AKH} = 60^\circ \Rightarrow AH = \frac{a\sqrt{6} }{2}\text{)};\qquad AK = \frac{HK}{\cos 30^\circ} = \frac{a\sqrt{6} }{3}.$$
$$\frac{1}{AD^2} = \frac{1}{AK^2} - \frac{1}{AB^2} = \frac{9}{6a^2} - \frac{1}{a^2} = \frac{1}{2a^2} \Rightarrow AD = a\sqrt{2} \Rightarrow BD = \sqrt{AB^2 + AD^2} = a\sqrt{3}.$$

Diện tích tam giác $BCD$ bằng $\dfrac{1}{2}BC \cdot BD = \dfrac{1}{2}a^2\sqrt{6}$. Thể tích hình chóp:
$$V = \frac{1}{3}\cdot\frac{1}{2}a^2\sqrt{6}\cdot\frac{a\sqrt{6} }{2} = \frac{a^3}{2}.$$
Chọn **A**.

**Thí dụ 5.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, $AD = a,\ AC = a\sqrt{3},\ CD = 2a$. Tam giác $SCD$ cân tại $S$, tam giác $SCB$ vuông tại $C$. Khoảng cách từ $B$ đến mặt phẳng $(SCD)$ bằng $\dfrac{a\sqrt{3} }{3}$. Tính thể tích của khối chóp đã cho.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-04-5.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 5: Hình chóp S.ABCD đáy hình bình hành">
</figure>

Ta có $AD^2 + AC^2 = CD^2$ nên tam giác $CAD$ vuông tại $A$. Vì $BC \parallel AD$ nên $BC \perp CA$. Mặt khác $BC \perp SC$ nên $BC \perp (SAC)$. Do đó $(SAC) \perp (ABCD)$ nên theo kết quả 3, đường cao của hình chóp $S.ABCD$ thuộc mặt phẳng $(SAC)$.

Kẻ $SH \perp AC$ ta có $SH \perp (ABCD)$. Gọi $K$ là trung điểm cạnh $CD$. Tam giác $SCD$ cân tại $S$ nên $CD \perp HK$, suy ra $CD \perp (SHK)$. Kẻ $HI \perp SK$ ta dễ dàng chứng minh được $HI = d(H; (SCD))$.

Từ $\cos\widehat{ACD} = \dfrac{AC}{CD} = \dfrac{\sqrt{3} }{2} \Rightarrow \widehat{ACD} = 30^\circ;\ CK = \dfrac{1}{2}CD = a$. Tính được:
$$HK = CK\tan 30^\circ = \frac{a\sqrt{3} }{3};\qquad HC = \frac{CK}{\cos 30^\circ} = \frac{2}{3}a\sqrt{3} \Rightarrow HC = \frac{2}{3}AC.$$

Suy ra $d(B, (SCD)) = d(A, (SCD)) = \dfrac{3}{2}d(H, (SCD)) = \dfrac{3}{2}HI \Rightarrow HI = \dfrac{2a\sqrt{3} }{9}$.

Từ $\dfrac{1}{SH^2} = \dfrac{1}{HI^2} - \dfrac{1}{HK^2} = \dfrac{27}{4a^2} - \dfrac{3}{a^2} = \dfrac{15}{4a^2} \Rightarrow SH = \dfrac{2a}{\sqrt{15} }$.

Do đó thể tích khối chóp đã cho là:
$$V = \frac{1}{3}(2S_{\triangle ACD})\cdot SH = \frac{2}{3}\cdot\frac{a^2\sqrt{3} }{2}\cdot\frac{2a}{\sqrt{15} } = \frac{2a^3\sqrt{5} }{15}.$$
