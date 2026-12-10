---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải Bài toán 65 & Đề Bài toán 67"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-65"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh, Lê Mai & Lê Quốc Hán"
issue: 545
month: 11
year: 2022
magazine_pages: "43–45"
lang: vi
permalink: /thtt/545/11-nhieu-cach-giai-cho-mot-bai-toan-65/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-nhieu-cach.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 65

**BÀI TOÁN 65 *(Học sinh giỏi Hà Tĩnh 2021)*.** *Cho hình chóp $S.ABC$, có đáy $ABC$ là tam giác đều cạnh $a$, $SA$ vuông góc với đáy $(ABC)$, $M$ là trung điểm của cạnh $SB$, $N$ là điểm thỏa mãn $\overrightarrow{NS} + 2\overrightarrow{NC} = \vec{0}$. Tính độ dài cạnh $SA$ biết $AN$ vuông góc với $CM$.*

**Lời giải.**

### Cách 1 *(Phương pháp vectơ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-11-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 — Bài toán 65">
</figure>

Chọn cơ sở $\left\{\overrightarrow{AS}, \overrightarrow{AB}, \overrightarrow{AC}\right\}$.

Từ $\overrightarrow{NS} + 2\overrightarrow{NC} = \vec{0} \Rightarrow \overrightarrow{AS} - \overrightarrow{AN} + 2\left(\overrightarrow{AC} - \overrightarrow{AN}\right) = \vec{0} \Rightarrow \overrightarrow{AN} = \dfrac{1}{3}\overrightarrow{AS} + \dfrac{2}{3}\overrightarrow{AC}$.

$$\overrightarrow{CM} = \overrightarrow{AM} - \overrightarrow{AC} = \frac{1}{2}\left(\overrightarrow{AS} + \overrightarrow{AB}\right) - \overrightarrow{AC} = \frac{1}{2}\overrightarrow{AS} + \frac{1}{2}\overrightarrow{AB} - \overrightarrow{AC}.$$

Ta có: $AN \perp CM \Leftrightarrow \overrightarrow{AN} \cdot \overrightarrow{CM} = 0$
$$\begin{aligned}
&\Leftrightarrow \left(\frac{1}{3}\overrightarrow{AS} + \frac{2}{3}\overrightarrow{AC}\right) \cdot \left(\frac{1}{2}\overrightarrow{AS} + \frac{1}{2}\overrightarrow{AB} - \overrightarrow{AC}\right) = 0 \\
&\Leftrightarrow \frac{1}{6}\overrightarrow{AS}^2 + \frac{1}{3}\overrightarrow{AC} \cdot \overrightarrow{AB} - \frac{2}{3}\overrightarrow{AC}^2 = 0 \\
&\Leftrightarrow \frac{1}{6}AS^2 + \frac{1}{3}AB \cdot AC \cos 60^\circ - \frac{2}{3}AC^2 = 0 \\
&\Leftrightarrow \frac{1}{6}AS^2 + \frac{1}{3}AB \cdot AC \cdot \frac{1}{2} - \frac{2}{3}AC^2 = 0 \\
&\Leftrightarrow \frac{1}{6}AS^2 + \frac{1}{6}a^2 - \frac{2}{3}a^2 = 0 \\
&\Leftrightarrow AS^2 = 3a^2 \Leftrightarrow AS = a\sqrt{3}.
\end{aligned}$$

Vậy $SA = a\sqrt{3}$.

### Cách 2 *(Phương pháp vẽ đường phụ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-11-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 — Bài toán 65">
</figure>

Trong mp $(SBC)$ dựng $NE \parallel CM \Rightarrow AN \perp NE$.

Đặt $SA = x$, $b = SB = SC = \sqrt{a^2 + x^2}$.

Từ $\overrightarrow{NS} + 2\overrightarrow{NC} = \vec{0} \Rightarrow \overrightarrow{SN} = \dfrac{2}{3}\overrightarrow{SC} \Rightarrow SN = \dfrac{2}{3}b$;
$$\frac{EN}{CM} = \frac{SE}{SM} = \frac{SN}{SC} = \frac{2}{3} \Rightarrow EN = \frac{2}{3}CM$$
và $SE = \dfrac{2}{3}SM = \dfrac{2}{3} \cdot \dfrac{1}{2}SB \Rightarrow SE = \dfrac{1}{3}b$.

Theo định lý đường trung tuyến trong tam giác $SBC$, ta có:
$$CM^2 = \frac{CB^2 + CS^2}{2} - \frac{SB^2}{4} = \frac{a^2 + b^2}{2} - \frac{b^2}{4} = \frac{2a^2 + b^2}{4};$$
$$EN = \frac{2}{3}CM \Rightarrow EN^2 = \frac{4}{9}CM^2 = \frac{2a^2 + b^2}{9}.$$

Đặt $\alpha = \widehat{ASB}$, $\beta = \widehat{ASC}$. Ta có $\cos \alpha = \dfrac{SA}{SB} = \dfrac{x}{b} = \cos \beta$.

Áp dụng định lý côsin trong tam giác $SAE$ và $SAN$ ta được:
$$AE^2 = SA^2 + SE^2 - 2SA \cdot SE \cos \alpha = x^2 + \frac{b^2}{9} - 2x \cdot \frac{b}{3} \cdot \frac{x}{b} = \frac{x^2}{3} + \frac{b^2}{9};$$
$$AN^2 = SA^2 + SN^2 - 2SA \cdot SN \cos \beta = x^2 + \frac{4b^2}{9} - 2x \cdot \frac{2b}{3} \cdot \frac{x}{b} = \frac{4b^2}{9} - \frac{x^2}{3}.$$

Do tam giác $AEN$ vuông tại $N$ nên $AE^2 = EN^2 + AN^2$:
$$\Leftrightarrow \frac{x^2}{3} + \frac{b^2}{9} = \frac{2a^2 + b^2}{9} + \frac{4b^2}{9} - \frac{x^2}{3} \Leftrightarrow x^2 = 3a^2 \Rightarrow x = \sqrt{3}a.$$

Vậy $SA = a\sqrt{3}$.

### Cách 3 *(Phương pháp dùng công thức hình chiếu)*

Trong mp $(SBC)$ dựng $NE \parallel CM \Rightarrow AN \perp NE$. Đặt $SA = x$, $b = SB = SC = \sqrt{a^2 + x^2}$.

Từ $\overrightarrow{NS} + 2\overrightarrow{NC} = \vec{0} \Rightarrow \overrightarrow{SN} = \dfrac{2}{3}\overrightarrow{SC} \Rightarrow SN = \dfrac{2}{3}b$;
$$\frac{SE}{SM} = \frac{SN}{SC} = \frac{2}{3} \Rightarrow SE = \frac{2}{3}SM = \frac{2}{3}\cdot\frac{1}{2}SB \Rightarrow SE = \frac{1}{3}b;$$
$$\frac{EN}{CM} = \frac{SN}{SC} = \frac{2}{3} \Rightarrow EN = \frac{2}{3}CM.$$

Theo định lý đường trung tuyến trong $\triangle SBC$ ta có:
$$CM^2 = \frac{CB^2 + CS^2}{2} - \frac{SB^2}{4} = \frac{a^2 + b^2}{2} - \frac{b^2}{4} = \frac{2a^2 + b^2}{4};$$
$$EN = \frac{2}{3}CM \Rightarrow EN^2 = \frac{4}{9}CM^2 = \frac{2a^2 + b^2}{9} = \frac{3a^2 + x^2}{9}.$$

Áp dụng định lý côsin trong tam giác $SAN$ ta có:
$$AN^2 = SA^2 + SN^2 - 2SA \cdot SN \cos \beta = x^2 + \frac{4b^2}{9} - 2x \cdot \frac{2b}{3} \cdot \frac{x}{b} = \frac{4b^2}{9} - \frac{x^2}{3} = \frac{4a^2 + x^2}{9}.$$

Gọi $F, I$ lần lượt là hình chiếu của $E, N$ trên $(ABC)$ suy ra tam giác $AFI$ là hình chiếu của tam giác $AEN$ trên $(ABC)$.

Do $EF \parallel SA$ nên $AF = \dfrac{1}{3}AB = \dfrac{a}{3}$, $EF = \dfrac{2}{3}SA = \dfrac{2x}{3}$ và $IN \parallel SA$ nên $AI = \dfrac{2}{3}AC = \dfrac{2a}{3}$.

Ta có:
$$S_{AFI} = \frac{1}{2} AF \cdot AI \cdot \sin 60^\circ = \frac{1}{2} \cdot \frac{a}{3} \cdot \frac{2a}{3} \cdot \frac{\sqrt{3}}{2} = \frac{\sqrt{3}a^2}{18}.$$

Gọi $\varphi$ là góc giữa $2$ mặt phẳng $(ABC)$ và $(AEN)$. Theo công thức hình chiếu $S_{AFI} = S_{AEN} \cdot \cos\varphi$.

Kéo dài $EN$ cắt $BC$ tại $K$, khi đó giao tuyến của $(ABC)$ và $(AEN)$ là $AK$. Dựng $EH \perp AK \Rightarrow AK \perp (EFH) \Rightarrow \widehat{EHF} = \varphi$ là góc giữa $2$ mặt phẳng $(ABC)$ và $(AEN)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-11-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 — Bài toán 65">
</figure>

Áp dụng định lí Menelaus trong tam giác $SBC$: $E, N, K$ thẳng hàng
$$\Leftrightarrow \frac{SE}{EB} \cdot \frac{BK}{KC} \cdot \frac{CN}{NS} = 1 \Rightarrow \frac{BK}{KC} = 4 \Rightarrow BK = \frac{4}{3}BC = \frac{4a}{3}.$$

Áp dụng định lý côsin trong tam giác $ABK$ ta có:
$$AK^2 = BA^2 + BK^2 - 2BA \cdot BK \cdot \cos B = a^2 + \frac{16a^2}{9} - 2a \cdot \frac{4a}{3} \cdot \frac{1}{2} = \frac{13a^2}{9}.$$

Đặt $\delta = \widehat{BAK}$, ta có:
$$BK^2 = AB^2 + AK^2 - 2AB \cdot AK \cdot \cos\delta \Leftrightarrow \frac{16a^2}{9} = a^2 + \frac{13a^2}{9} - 2a \cdot \frac{\sqrt{13}a}{3} \cdot \cos\delta \Leftrightarrow \cos\delta = \frac{1}{\sqrt{13}} \Rightarrow \sin\delta = \frac{2\sqrt{3}}{\sqrt{13}}.$$

Trong tam giác vuông $AFH$ có: $\sin\delta = \dfrac{FH}{AF} \Rightarrow FH = \dfrac{2\sqrt{3}a}{3\sqrt{13}}$.

Trong tam giác vuông $EFH$ có: $\tan\varphi = \dfrac{EF}{FH} = \dfrac{\sqrt{13}x}{a\sqrt{3}}$ và $1 + \tan^2\varphi = \dfrac{1}{\cos^2\varphi} \Rightarrow \cos\varphi = \dfrac{\sqrt{3}a}{\sqrt{3a^2 + 13x^2}}$.

Do đó:
$$S_{AEN} = \frac{S_{AFI}}{\cos\varphi} = \frac{a\sqrt{3a^2 + 13x^2}}{18} \Leftrightarrow \frac{1}{2}NA \cdot NE = \frac{a\sqrt{3a^2 + 13x^2}}{18}$$
$$\Leftrightarrow (3a^2 + x^2)(4a^2 + x^2) = a^2(3a^2 + 13x^2) \Leftrightarrow x^4 - 6x^2 a^2 + 9a^4 = 0 \Leftrightarrow x^2 = 3a^2 \Rightarrow x = \sqrt{3}a.$$

Vậy $SA = a\sqrt{3}$.

### Cách 4 *(Phương pháp dùng tọa độ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-11-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 — Bài toán 65">
</figure>

Chọn hệ tọa độ $Oxyz$ sao cho $O \equiv A$, $Ox$ chứa $AC$, $Oz$ chứa $SA$ và $Oy$ hợp với $AB$ một góc $30^\circ$. Đặt $SA = x > 0$. Ta có:
$$A(0; 0; 0), \quad C(a; 0; 0), \quad S(0; 0; x), \quad B\left(\frac{a}{2}; \frac{a\sqrt{3}}{2}; 0\right), \quad M\left(\frac{a}{4}; \frac{a\sqrt{3}}{4}; \frac{x}{2}\right).$$

Từ $\overrightarrow{NS} + 2\overrightarrow{NC} = \vec{0}$ suy ra $N\left(\dfrac{2a}{3}; 0; \dfrac{x}{3}\right)$.

Tính được $\overrightarrow{AN} = \left(\dfrac{2a}{3}; 0; \dfrac{x}{3}\right)$ và $\overrightarrow{CM} = \left(-\dfrac{3a}{4}; \dfrac{a\sqrt{3}}{4}; \dfrac{x}{2}\right)$.

$$AN \perp CM \Leftrightarrow \overrightarrow{AN} \cdot \overrightarrow{CM} = 0 \Leftrightarrow -\frac{a^2}{2} + \frac{x^2}{6} = 0 \Leftrightarrow x^2 = 3a^2 \Rightarrow x = \sqrt{3}a.$$

Vậy $SA = a\sqrt{3}$.

*— Trần Văn Hạnh (GV Trường Đại học Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét.* Bạn *Nguyễn Hùng Cường*, xã Nhơn Mỹ, TX. An Nhơn, **Bình Định** đã đưa ra $2$ cách giải tương tự như cách 1 và cách 4 của bạn *Trần Văn Hạnh* trong bài trên. Xin hoan nghênh bạn.

*— Lê Mai (Hà Nội)*

---

## Đề Bài toán 67

*Mời các bạn gửi lời giải BÀI TOÁN 67 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.12.2022.*

**BÀI TOÁN 67.** *Cho góc vuông $xOy$. Trên $Ox$ lấy một điểm $A$ và trên $Oy$ lấy $3$ điểm $B, C, D$ sao cho $OB = BC = CD = OA$. Chứng minh:*
$$\widehat{ABO} = \widehat{ACO} + \widehat{ADO}.$$

*— Lê Quốc Hán (GV Khoa Toán, Đại học Vinh, Nghệ An)*
