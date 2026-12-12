---
layout: thtt_article
title: "Mối liên hệ giữa các yếu tố của hai tam giác \"lồng nhau\""
slug: "01-moi-lien-he-giua-cac-yeu-to-cua-hai-tam-giac-long-nhau"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuyến (SV K56, Viện CNTT&TT ĐHBK Hà Nội)"
issue: 448
month: "10"
year: 2014
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/448/01-moi-lien-he-giua-cac-yeu-to-cua-hai-tam-giac-long-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Nếu lấy ba điểm bất kì trên ba cạnh của một tam giác và nối chúng với nhau, ta được tam giác mới có các đỉnh nằm trên các cạnh của tam giác ban đầu, tạm gọi hai tam giác trên là *lồng nhau*. Mối liên hệ giữa các yếu tố của hai tam giác này sẽ là vấn đề được đề cập tới trong bài viết này thông qua các bài toán.

**Bài toán 1.** *Giả sử các điểm $M, N, P$ theo thứ tự thuộc các cạnh $BC, CA, AB$ của tam giác $ABC$ sao cho $S_{MNP} = S_{BMP} = S_{CMN} = 1$. Chứng minh rằng $S_{ANP} \le 1$.*

**Lời giải** *(Hình 1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/tam-giac-long-nhau-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $x = \dfrac{MB}{BC}, y = \dfrac{NC}{CA}, z = \dfrac{PA}{AB}; S = S_{ABC}$. Ta có:

$$\begin{aligned} 1 = S_{MNP} &= S - S_{ANP} - S_{BPM} - S_{CMN} \\ &= S - Sz(1 - y) - Sx(1 - z) - Sy(1 - x) \\ &= S(1 - x - y - z + xy + yz + zx) \\ &= S\big((1 - x)(1 - y)(1 - z) + xyz\big) \\ &\ge 2S\sqrt{(1 - x)(1 - y)(1 - z)xyz} \quad (\text{sử dụng BĐT Cauchy cho hai số}) \\ &= 2\sqrt{\frac{Sz(1 - y) \cdot Sx(1 - z) \cdot Sy(1 - x)}{S}} = 2\sqrt{\frac{S_{ANP} \cdot S_{BPM} \cdot S_{CMN}}{S}} = 2\sqrt{\frac{S_{ANP}}{S}}. \end{aligned}$$

Suy ra $S \ge 4S_{ANP} \Leftrightarrow 3 + S_{ANP} \ge 4S_{ANP} \Rightarrow S_{ANP} \le 1$. Đẳng thức xảy ra khi và chỉ khi $M, N, P$ theo thứ tự là trung điểm của $BC, CA, AB$.

---

**Bài toán 2** *(IMO 1966).* *Gọi $K, L, M$ lần lượt là các điểm tùy ý trên các cạnh $BC, CA, AB$ của tam giác $ABC$. Chứng minh rằng trong các tam giác $AML, BKM, CLK$ tồn tại ít nhất một tam giác có diện tích không lớn hơn $\dfrac{1}{4}S_{ABC}$.*

**Lời giải.**

*Cách 1* *(Hình 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/tam-giac-long-nhau-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử diện tích các tam giác $AML, BKM, CLK$ đều lớn hơn $\dfrac{1}{4}S_{ABC}$. Khi đó xét $\triangle AML$, ta có:

$$4S_{AML} > S_{ABC} \Leftrightarrow 4AM \cdot AL \sin A > AB \cdot AC \sin A \Leftrightarrow 4AM \cdot AL > AB \cdot AC$$

$$\Leftrightarrow 4AM \cdot AL > (AM + MB)(AL + LC) \Leftrightarrow 3AM \cdot AL > AM \cdot LC + MB \cdot AL + MB \cdot LC.$$

Đặt $k = \dfrac{BK}{CK}, l = \dfrac{CL}{AL}, m = \dfrac{AM}{BM}$. BĐT trở thành $3 > l + \dfrac{1}{m} + \dfrac{l}{m}$.

Tương tự $3 > k + \dfrac{1}{l} + \dfrac{k}{l}$, $3 > m + \dfrac{1}{k} + \dfrac{m}{k}$. Suy ra

$$9 > m + k + l + \frac{1}{m} + \frac{1}{k} + \frac{1}{l} + \frac{l}{m} + \frac{m}{k} + \frac{k}{l}. \tag{*}$$

Mặt khác, theo BĐT Cauchy ta có:

$$m + k + l + \frac{1}{m} + \frac{1}{k} + \frac{1}{l} + \frac{l}{m} + \frac{m}{k} + \frac{k}{l} = \left(m + \frac{1}{m}\right) + \left(k + \frac{1}{k}\right) + \left(l + \frac{1}{l}\right) + \left(\frac{l}{m} + \frac{m}{k} + \frac{k}{l}\right) \ge 2 + 2 + 2 + 3 = 9,$$

mâu thuẫn với $(*)$ nên điều giả sử trên là sai. Suy ra đpcm.

*Cách 2.* Đặt $S_{AML} = S_1, S_{BKM} = S_2, S_{CLK} = S_3, S_{ABC} = S$. Giả sử diện tích các tam giác $AML, BKM, CLK$ đều lớn hơn $\dfrac{1}{4}S_{ABC}$ thì $\dfrac{S_1 S_2 S_3}{S^3} > \dfrac{1}{64}$. $(*)$

Theo công thức $S_{ABC} = \dfrac{1}{2}bc\sin A$, ta có (với $BK = x, CL = y, AM = z$):

$$\frac{S_1}{S} = \frac{z(b - y)}{bc}, \qquad \frac{S_2}{S} = \frac{x(c - z)}{ca}, \qquad \frac{S_3}{S} = \frac{y(a - x)}{ab}$$

$$\Rightarrow \frac{S_1 S_2 S_3}{S^3} = \frac{x(a - x)}{a^2} \cdot \frac{y(b - y)}{b^2} \cdot \frac{z(c - z)}{c^2}.$$

Ta có $(a - 2x)^2 \ge 0 \Leftrightarrow a^2 \ge 4x(a - x) \Leftrightarrow \dfrac{x(a - x)}{a^2} \le \dfrac{1}{4}$. Tương tự $\dfrac{y(b - y)}{b^2} \le \dfrac{1}{4}$, $\dfrac{z(c - z)}{c^2} \le \dfrac{1}{4}$. Suy ra $\dfrac{S_1 S_2 S_3}{S^3} \le \dfrac{1}{64}$, mâu thuẫn với $(*)$ nên điều giả sử trên là sai. Suy ra đpcm.

---

**Bài toán 3.** *Cho tam giác $ABC$. Các điểm $D, E, F$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho $AFDE$ là tứ giác nội tiếp. Chứng minh rằng:*

$$\frac{S_{DEF}}{S_{ABC}} \le \frac{EF^2}{4AD^2}.$$

**Lời giải.**

*Cách 1* *(Hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/tam-giac-long-nhau-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3 Cách 1">
  <figcaption>Hình 3</figcaption>
</figure>

Kéo dài $AD$, cắt đường tròn ngoại tiếp $\triangle ABC$ tại điểm thứ hai là $P$. Khi đó $AFDE$ và $ABPC$ đều là tứ giác nội tiếp nên $\widehat{DEF} = \widehat{DAF} = \widehat{PCB}$ và $\widehat{DFE} = \widehat{DAE} = \widehat{PBC}$.

Suy ra $\triangle DEF \sim \triangle PCB$ (g.g) $\Rightarrow \dfrac{S_{DEF}}{S_{PCB}} = \dfrac{EF^2}{BC^2}$.

Mặt khác $\dfrac{S_{PCB}}{S_{ABC}} = \dfrac{PD}{AD}$ nên $\dfrac{S_{DEF}}{S_{ABC}} = \dfrac{EF^2}{BC^2} \cdot \dfrac{PD}{AD}$.

Theo BĐT Cauchy ta có: $\dfrac{1}{BC^2} = \dfrac{1}{(BD + CD)^2} \le \dfrac{1}{4BD \cdot DC}$. Mà tứ giác $ABPC$ nội tiếp $\Rightarrow BD \cdot CD = AD \cdot PD$. Do đó $\dfrac{1}{BC^2} \le \dfrac{1}{4AD \cdot PD}$. Suy ra $\dfrac{S_{DEF}}{S_{ABC}} \le \dfrac{EF^2}{4AD^2}$. Đẳng thức xảy ra khi và chỉ khi $D$ là trung điểm của $BC$.

*Cách 2* *(Hình 4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/tam-giac-long-nhau-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 3 Cách 2">
  <figcaption>Hình 4</figcaption>
</figure>

Trên $AB, AC$ lấy các điểm $H, K$ sao cho $AHDK$ là hình bình hành. Vì $\triangle BHD \sim \triangle BAC$, $\triangle DKC \sim \triangle BAC$ nên $\dfrac{S_{BHD}}{S_{BAC}} = \dfrac{BD^2}{BC^2}$, $\dfrac{S_{DKC}}{S_{BAC}} = \dfrac{DC^2}{BC^2}$, do đó

$$\frac{S_{BHD} + S_{DKC}}{S_{BAC}} = \frac{BD^2 + DC^2}{BC^2} \ge \frac{(BD + DC)^2}{2BC^2} = \frac{1}{2} \Rightarrow \frac{S_{AHDK}}{S_{BAC}} \le \frac{1}{2} \Rightarrow \frac{S_{KDA}}{S_{BAC}} \le \frac{1}{4}. \tag{1}$$

Mặt khác $AFDE$ là tứ giác nội tiếp và $DK \parallel AB$ nên $\widehat{DEF} = \widehat{DAF} = \widehat{KDA}$ và $\widehat{DFE} = \widehat{KAD}$. Suy ra $\triangle DEF \sim \triangle KDA \Rightarrow \dfrac{S_{DEF}}{S_{KDA}} = \dfrac{EF^2}{AD^2}$. $(2)$

Từ $(1)$ và $(2)$ suy ra $\dfrac{S_{DEF}}{S_{ABC}} \le \dfrac{EF^2}{4AD^2}$. Đẳng thức xảy ra khi và chỉ khi $D$ là trung điểm $BC$.

---

**Bài toán 4.** *Cho tam giác đều $ABC$. Các điểm $M, N, P$ theo thứ tự thuộc các cạnh $BC, CA, AB$ thỏa mãn $S_{ANP} = S_{BMP} = S_{CMN}$. Chứng minh rằng: $\triangle ANP = \triangle BPM = \triangle CMN$.*

**Lời giải** *(Hình 5).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/tam-giac-long-nhau-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 4">
  <figcaption>Hình 5</figcaption>
</figure>

Đặt $BC = CA = AB = a$; $BM = x, CN = y, AP = z$. Không mất tính tổng quát, giả sử $x \ge y \ge z$. Suy ra $x - y \ge 0, y - z \ge 0$. $(1)$

Từ giả thiết $S_{BMP} = S_{CMN}$

$$\Leftrightarrow \frac{S_{BMP}}{S_{ABC}} = \frac{S_{CMN}}{S_{ABC}} \Leftrightarrow \frac{BP \cdot BM}{BA \cdot BC} = \frac{CM \cdot CN}{CB \cdot CA} \Leftrightarrow \frac{(a - z)x}{a^2} = \frac{(a - x)y}{a^2} \Leftrightarrow x(y - z) + a(x - y) = 0. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $x = y = z \Rightarrow BM = CN = AP$. Do đó $\triangle ANP = \triangle BMP = \triangle CMN$ (đpcm).

---

**Bài toán 5** *(Cuộc thi liên Quốc gia Kürschák năm 1952).* *Cho tam giác $ABC$. Lấy các điểm $A_1, B_1, C_1$ lần lượt trên $BC, CA, AB$ sao cho $\dfrac{BA_1}{BC} = \dfrac{CB_1}{CA} = \dfrac{AC_1}{AB} = k$ $\left(\dfrac{1}{2} < k < 1\right)$. Chứng minh chu vi $\triangle A_1B_1C_1$ bé hơn $k$ lần chu vi $\triangle ABC$.*

**Lời giải** *(Hình 6).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/tam-giac-long-nhau-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 5">
  <figcaption>Hình 6</figcaption>
</figure>

Đặt $\dfrac{CA_1}{BC} = \dfrac{AB_1}{CA} = \dfrac{BC_1}{AB} = k'$ với $k' = 1 - k$ và $0 < k' < \dfrac{1}{2}$.

Lấy các điểm $A_2, B_2, C_2$ lần lượt thuộc các cạnh $BC, CA, AB$ sao cho $A_1B_2 \parallel AB$, $B_1C_2 \parallel BC$, $C_1A_2 \parallel CA$. Ta có $A_1B_1 < A_1B_2 + B_1B_2$ và tương tự với các cạnh khác. Mà $\triangle A_1B_2C \sim \triangle BAC$ nên $A_1B_2 = k'AB$ và $CB_2 = k'CA$. Suy ra $B_1B_2 = (1 - 2k')CA$. Do đó $A_1B_1 < k'AB + (1 - 2k')CA$. Tương tự:

$$B_1C_1 < k'BC + (1 - 2k')AB; \qquad C_1A_1 < k'CA + (1 - 2k')BC.$$

Cộng theo từng vế ba BĐT trên ta có đpcm:

$$A_1B_1 + B_1C_1 + C_1A_1 < (1 - k')(AB + BC + CA) = k(AB + BC + CA).$$

---

**Bài toán 6** *(IMO 1983).* *Cho tam giác đều $ABC$. Gọi $S$ là tập hợp tất cả các điểm trên các cạnh $AB, BC, CA$ (gồm cả ba đỉnh $A, B, C$). Hãy xác định điều này có đúng không: "Với mọi phân hoạch $S$ thành hai tập con rời nhau thì ít nhất một trong hai tập hợp đó sẽ chứa ba đỉnh của một tam giác vuông".*

**Lời giải** *(Bạn đọc tự vẽ hình).* Giả sử ngược lại, tồn tại $S$ là một phân hoạch thành hai tập con mà không có tập nào chứa ba đỉnh của một tam giác vuông. Tô màu tất cả các phần tử của hai tập được phân ra với hai màu đỏ, xanh tương ứng. Giả sử mỗi tam giác vuông đều có hai màu.

Xét ba điểm $D, E, F$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho $\dfrac{BD}{BC} = \dfrac{CE}{CA} = \dfrac{AF}{AB} = \dfrac{2}{3}$.

Dễ thấy các tam giác $DEC, EAF, FBD$ tương ứng vuông tại $D, E, F$. Không mất tính tổng quát, giả sử $E$ và $F$ có màu đỏ. Khi đó toàn bộ cạnh $AC$, trừ điểm $E$ có màu xanh. Suy ra $D$ có màu đỏ. Lí luận tương tự ta cũng có cả ba điểm $D, E, F$ có màu xanh (mâu thuẫn). Từ đây ta có kết luận của bài toán *(điều khẳng định là đúng)*.

---

**Bài toán 7** *(Bài T9/364, TH&TT Số 364, tháng 10 năm 2007).* *Trên các cạnh $AB, BC, CA$ của tam giác $ABC$ lấy các điểm $M, N, P$ theo thứ tự sao cho $AM + BN + CP = MB + NC + PA$. Chứng minh rằng: $S_{MNP} \le \dfrac{1}{4}S_{ABC}$.*

**Bài toán 8** *(Bài T10/THCS, TH&TT Số 385, tháng 7 năm 2009).* *Các điểm $X, Y, Z$ theo thứ tự thuộc $BC, CA, AB$ của tam giác $ABC$ sao cho $BX = CY = AZ$. Chứng minh rằng tam giác $XYZ$ đều khi và chỉ khi tam giác $ABC$ đều.*

Mời bạn đọc tham khảo lời giải hai bài toán trên trong Tạp chí Toán học và Tuổi trẻ Số 368 (tháng 2 năm 2008) và Số 389 (tháng 11 năm 2009). Cuối bài viết xin dành cho bạn đọc một bài toán nhỏ:

**Bài toán 9.** *Cho tam giác $ABC$. Các điểm $A', B', C'$ theo thứ tự thuộc các cạnh $BC, CA, AB$. Tìm giá trị nhỏ nhất của tổng $a'b' + b'c' + c'a'$ trong đó $a', b', c'$ là độ dài các cạnh của tam giác $A'B'C'$.*
