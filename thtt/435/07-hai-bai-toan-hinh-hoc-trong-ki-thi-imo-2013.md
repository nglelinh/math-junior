---
layout: thtt_article
title: "Hai bài toán hình học trong kì thi IMO 2013"
slug: "07-hai-bai-toan-hinh-hoc-trong-ki-thi-imo-2013"
section: "Bạn đọc tìm tòi"
author: "Hoàng Minh Quân (GV THPT Ngọc Tảo, Hà Nội)"
issue: 435
month: "09"
year: 2013
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/435/07-hai-bai-toan-hinh-hoc-trong-ki-thi-imo-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/photos/header-bandoc.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kì thi Olympic Toán học Quốc tế IMO 2013 có hai bài toán hình học. Sau đây chúng tôi sẽ giải hai bài toán này theo nhiều hướng tiếp cận với các ý tưởng khác nhau. Trong bài viết chúng ta kí hiệu $(ABC)$ để chỉ đường tròn đi qua ba điểm $A, B, C$.

**Bài toán 3 (Ngày thi thứ nhất).** *Cho tam giác $ABC$ và $A_1, B_1, C_1$ lần lượt là các tiếp điểm của các đường tròn bàng tiếp trong các góc $A, B, C$ với các cạnh $BC, CA, AB$. Chứng minh rằng nếu tâm đường tròn ngoại tiếp của tam giác $A_1 B_1 C_1$ nằm trên đường tròn ngoại tiếp của tam giác $ABC$ thì tam giác $ABC$ vuông.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 3 (IMO 2013)">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $S$ là tâm đường tròn ngoại tiếp tam giác $A_1 B_1 C_1$. Theo giả thiết $S$ nằm trên $(ABC)$, không mất tính tổng quát, giả sử $S$ nằm trên cung $BC$ chứa đỉnh $A$.

Ta có $SB_1 = SC_1$, ngoài ra theo tính chất tiếp điểm của đường tròn bàng tiếp thì $CB_1 = BC_1 = p - a$ (trong đó $a = BC, b = AC, c = AB$ và $p = \dfrac{a + b + c}{2}$).

Vì $\widehat{ABS} = \widehat{ACS}$ (góc nội tiếp cùng chắn $\widehat{SA}$) nên $\triangle SB_1 C = \triangle SC_1 B$ (c.g.c), suy ra $SB = SC$, hay $S$ là điểm chính giữa của cung $\widehat{BC}$ chứa $A$ của đường tròn $(ABC)$.

Áp dụng định lí Stewart cho tam giác $SBC$ với đoạn thẳng $SA_1$, ta có

$$SC^2 \cdot BA_1 + SB^2 \cdot CA_1 = BC(SA_1^2 + BA_1 \cdot CA_1)$$

hay $(BA_1 + CA_1)SB^2 = BC(SA_1^2 + BA_1 \cdot CA_1)$ (vì $SB = SC$).

Từ đó chú ý rằng $BA_1 + CA_1 = BC$ ta có

$$SB^2 - SA_1^2 = BA_1 \cdot CA_1 \Leftrightarrow SB^2 - SA_1^2 = (p - b)(p - c) = \frac{a^2 - (b - c)^2}{4}. \tag{1}$$

Gọi $E, F$ lần lượt là hình chiếu vuông góc của $S$ lên $AC, AB$.

Ta có $\triangle SBF = \triangle SCE$ nên $AE = AF$, từ đó $BF = CE = \dfrac{b + c}{2}$.

Mặt khác

$$SB^2 - SC_1^2 = FB^2 - FC_1^2 = \left(\frac{b + c}{2}\right)^2 - \left(\frac{b + c}{2} - \frac{b + c - a}{2}\right)^2. \tag{2}$$

Do $SA_1 = SC_1$ nên từ $(1)$ và $(2)$ ta có

$$\frac{a^2 - (b - c)^2}{4} = \left(\frac{b + c}{2}\right)^2 - \left(\frac{b + c}{2} - \frac{b + c - a}{2}\right)^2 \Leftrightarrow a^2 = b^2 + c^2.$$

Vậy tam giác $ABC$ vuông ở $A$. Từ đó ta có điều cần chứng minh. $\blacksquare$

**Nhận xét.** Bài toán đảo của bài toán này cũng đúng (bạn đọc tự chứng minh), tức là bài toán này có thể mở rộng như sau:

*Cho tam giác $ABC$ và $A_1, B_1, C_1$ lần lượt là các tiếp điểm của các đường tròn bàng tiếp trong các góc $A, B, C$ với các cạnh $BC, CA, AB$. Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ vuông là tâm đường tròn ngoại tiếp của tam giác $A_1 B_1 C_1$ nằm trên đường tròn ngoại tiếp của tam giác $ABC$.*

**Bài toán 4 (Ngày thi thứ hai).** *Cho tam giác nhọn $ABC$ với trực tâm $H$, $W$ là một điểm tùy ý nằm trên cạnh $BC$ và $W$ nằm giữa $B$ và $C$; các điểm $M, N$ lần lượt là chân đường cao hạ từ các đỉnh $B, C$. Kí hiệu $\omega_1$ là đường tròn ngoại tiếp tam giác $BWN$ và gọi $X$ là điểm trên $\omega_1$ sao cho $WX$ là đường kính của $\omega_1$. Tương tự kí hiệu $\omega_2$ là đường tròn ngoại tiếp tam giác $CWM$ và gọi $Y$ là điểm trên $\omega_2$ sao cho $WY$ là đường kính của $\omega_2$. Chứng minh rằng ba điểm $X, Y, H$ thẳng hàng.*

**Lời giải.**

**Cách 1.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/figures/fig-07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 4 (IMO 2013)">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $R$ là giao điểm thứ hai của $(BWN)$ và $(CWM)$, ta có tứ giác $BCMN$ nội tiếp đường tròn đường kính $BC$ (vì $\widehat{BMC} = \widehat{BNC} = 90^\circ$).

Khi đó $AM \cdot AC = AN \cdot AB$. Do đó ta thấy $A$ nằm trên trục đẳng phương của hai đường tròn $\omega_1$ và $\omega_2$, hay ba điểm $A, R, W$ thẳng hàng.

Gọi $E$ là chân đường vuông góc hạ từ đỉnh $A$ xuống cạnh $BC$ thì tứ giác $BNHE$ nội tiếp đường tròn đường kính $BH$ và tứ giác $CMHE$ nội tiếp đường tròn đường kính $CH$. Từ đó ta có $AN \cdot AB = AH \cdot AE = AM \cdot AC = AR \cdot AW$, suy ra tứ giác $HEWR$ cũng nội tiếp.

Do đó ta có $\widehat{HRW} = 180^\circ - \widehat{HEW} = 90^\circ$.

Mặt khác $WX, WY$ lần lượt là đường kính của các đường tròn $\omega_1$ và $\omega_2$ nên $\widehat{YRW} = \widehat{XRW} = 90^\circ$.

Từ đó $X, Y, H, R$ thẳng hàng, suy ra ba điểm $X, Y, H$ thẳng hàng (đpcm).

**Cách 2.** Gọi $O_1, O_2$ lần lượt là tâm của các đường tròn $(BWN)$ và $(CWM)$, $R$ là giao điểm thứ hai của $(BWN)$ và $(CWM)$. Khi đó tương tự phần đầu *Cách 1* ta thấy ba điểm $A, R, W$ thẳng hàng nên $AW \perp O_1 O_2$. Mặt khác lại có $WX, WY$ lần lượt là các đường kính của $\omega_1$ và $\omega_2$ suy ra $O_1, O_2$ lần lượt là trung điểm của $WX, WY$ và $O_1 O_2 \parallel XY$, dẫn đến

$$RW \perp XY. \tag{1}$$

Gọi $E$ là chân đường vuông góc hạ từ đỉnh $A$ xuống cạnh $BC$ thì tứ giác $BNHE$ nội tiếp đường tròn đường kính $BH$, nên $AH \cdot AE = AN \cdot AB = AR \cdot AW$. Điều đó chứng tỏ tứ giác $HLWR$ nội tiếp, suy ra $\widehat{WRH} = 180^\circ - \widehat{HEW} = 90^\circ$ hay

$$RW \perp RH. \tag{2}$$

Từ $(1)$ và $(2)$, ta có ba điểm $X, Y, H$ thẳng hàng (đpcm).

**Cách 3. (Sử dụng định lí Miquel)** Ta có $HM \perp AC, HN \perp AB$, nên tứ giác $ANHM$ nội tiếp đường tròn đường kính $AH$. Gọi $R$ là giao điểm thứ hai của $(BWN)$ và $(CWM)$. Theo định lí Miquel ta có $R$ thuộc đường tròn $(AMN)$. Từ đó $\widehat{BNC} = \widehat{BMC} = 90^\circ$ nên tứ giác $BNMC$ nội tiếp, suy ra $BN$ là trục đẳng phương của $(BNMC)$ và $(BWN)$ và $CM$ là trục đẳng phương của $(BNMC)$ và $(CWM)$. Do đó $A$ nằm trên trục đẳng phương $RW$ của $(BWN)$ và $(CWM)$, hay ba điểm $A, R, W$ thẳng hàng.

Dễ chứng minh $\widehat{ARH} = 90^\circ \Rightarrow \widehat{WRH} = 90^\circ = \widehat{WRX}$ hay $R, H, X$ thẳng hàng. Tương tự có $R, H, Y$ thẳng hàng nên $X, Y, H$ thẳng hàng (đpcm). $\blacksquare$
