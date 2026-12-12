---
layout: thtt_article
title: "Vẽ tia phân giác của một góc để giải toán"
slug: "02-ve-tia-phan-giac-cua-mot-goc-de-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 354
month: "12"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/354/02-ve-tia-phan-giac-cua-mot-goc-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

> *Trong một số bài toán hình học có liên quan đến góc, nhiều khi vẽ tia phân giác của một góc nhằm tạo thêm mối quan hệ về góc, cạnh sẽ giúp giải bài toán dễ dàng hơn. Ta thường vẽ tia phân giác của một góc trong các trường hợp dưới đây.*

## 1. Trong bài toán có đề cập tới mối quan hệ góc này với nửa góc kia, ta thường vẽ tia phân giác của góc lớn

### Bài toán 1

*Cho tam giác $ABC$ cân tại $A$. Trên cạnh $BC$ lấy điểm $D$ sao cho $CD = 2 \cdot BD$. So sánh $\widehat{BAD}$ và $\dfrac{1}{2}\widehat{DAC}$.*

**Nhận xét.** Để so sánh $\widehat{BAD}$ và $\dfrac{1}{2}\widehat{DAC}$, ta vẽ tia phân giác $AE$ của $\widehat{DAC}$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác cân ABC với phân giác AE và trung tuyến AM">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Do $\widehat{ADC} > \widehat{B} = \widehat{C}$ nên $AC > AD$. Vẽ tia phân giác $AE$ và trung tuyến $AM$ của tam giác $DAC$. Ta có:
- $\dfrac{ED}{EC} = \dfrac{AD}{AC} < 1$, suy ra $ED < EC$ nên $CE > \dfrac{CD}{2} = CM$. Từ đó $\widehat{CAE} > \widehat{CAM}$ (1).
- $\triangle BAD = \triangle CAM$ (c.g.c) $\implies \widehat{BAD} = \widehat{CAM}$ (2).

Từ (1) và (2) suy ra $\widehat{BAD} < \dfrac{1}{2}\widehat{DAC}$. $\blacksquare$

### Bài toán 2

*Chứng minh rằng $\sin 2x = 2\sin x \cos x$ ($0^\circ < x < 45^\circ$).*

**Nhận xét.** Bài toán đề cập tới góc $2x$ và góc $x$. Ta vẽ tia phân giác của góc $2x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác vuông ABC với phân giác BD của góc B = 2x">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Vẽ tam giác $ABC$ vuông tại $A$ có $\widehat{B} = 2x$ và tia phân giác $BD$. Gọi độ dài các cạnh $BC, CA, AB$ thứ tự là $a, b, c$. Ta có:

$$\frac{DA}{c} = \frac{DC}{a} = \frac{b}{c + a} \implies DA = \frac{bc}{c + a}; \quad DC = \frac{ab}{c + a}.$$

Ta có công thức về đường phân giác (xem THTT số 340, tháng 10.2005):

$$BD^2 = BA \cdot BC - DA \cdot DC = ca - \frac{ab^2 c}{(c + a)^2} = \frac{ca(c^2 + 2ca + a^2 - b^2)}{(c + a)^2} = \frac{ca(c^2 + 2ca + c^2)}{(c + a)^2} = \frac{2c^2 a}{c + a}.$$

Từ đó:

$$2\sin x \cos x = \frac{2AD}{BD} \cdot \frac{AB}{BD} = \frac{2bc^2}{c + a} : \frac{2c^2 a}{c + a} = \frac{b}{a} = \sin 2x. \quad \blacksquare$$

## 2. Vẽ tia phân giác của một góc để tạo ra được các quan hệ về góc và về cạnh mới

### Bài toán 3

*Cho tam giác $ABC$ cân tại $A$ có $\widehat{A} = 36^\circ$. Tính $\dfrac{AB}{BC}$.*

**Nhận xét.** Vẽ tia phân giác $BD$ thì tạo ra được quan hệ về góc $\widehat{B_1} = \widehat{A},\; \widehat{D_1} = \widehat{C}$ và quan hệ về cạnh $AD = BD = BC$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tam giác cân ABC có góc A = 36 độ">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Vẽ tia phân giác $BD$. Ta có $\widehat{B_1} = 72^\circ : 2 = 36^\circ = \widehat{A}$; $\widehat{D_1} = \widehat{A} + \widehat{B_1} = 72^\circ = \widehat{C}$ nên $AD = BD = BC$. Theo tính chất đường phân giác thì:

$$\frac{DA}{AB} = \frac{DC}{BC} = \frac{AC}{AB + BC} \implies DC = \frac{AB \cdot BC}{AB + BC}.$$

Mặt khác $DC = AC - AD = AB - BC$ nên:

$$\frac{AB \cdot BC}{AB + BC} = AB - BC \implies AB \cdot BC = AB^2 - BC^2 \implies \left(\frac{AB}{BC}\right)^2 - \frac{AB}{BC} - 1 = 0.$$

Từ đó, tính được $\dfrac{AB}{BC} = \dfrac{1 + \sqrt{5}}{2}$. $\blacksquare$

## 3. Vẽ tia phân giác của một góc khi dự đoán được một đường đi qua một điểm cố định nằm trên tia phân giác của một góc cố định

### Bài toán 4

*Cho góc $\widehat{xOy}$ khác $180^\circ$ và một điểm $M$ trong góc đó sao cho $MH + MK = a$ ($a$ là độ dài cho trước) với $H$ và $K$ theo thứ tự là chân đường vuông góc kẻ từ $M$ xuống $Ox$ và $Oy$. Chứng minh rằng đường tròn ngoại tiếp tam giác $MHK$ đi qua hai điểm cố định khi $M$ di động trong góc $xOy$.*

**Nhận xét.** Vẽ hai vị trí của hình ta dự đoán được đường tròn $(MHK)$ đi qua $C$ thuộc tia phân giác của góc $xOy$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường tròn ngoại tiếp tam giác MHK đi qua O và C cố định">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Do $\widehat{OHM} = \widehat{OKM} = 90^\circ$ nên đường tròn ngoại tiếp tam giác $MHK$ đi qua điểm cố định $O$. Vẽ tia phân giác $Oz$ của góc $xOy$. Qua $M$ kẻ $AB \perp Oz$ tại $C$ với $A \in Ox,\; B \in Oy$. Kẻ $AI \perp Oy$ tại $I$ thì $OA = OB$. Nếu $C$ khác $M$ thì $C$ thuộc đường tròn $(MHK)$ do $\widehat{MCO} = 90^\circ$. Ta có:

$$S_{AOB} = S_{AOM} + S_{MOB} \iff \frac{1}{2} OB \cdot AI = \frac{1}{2} OA \cdot MH + \frac{1}{2} OB \cdot MK \implies AI = MH + MK = a$$

$\implies A$ cố định $\implies B$ và $C$ cố định. Vậy đường tròn $(MHK)$ đi qua hai điểm cố định $O$ và $C$. $\blacksquare$

---

### Bài tập đề nghị

Mời các bạn tham gia giải một số bài toán sau đây:

- **Bài 1.** Cho góc $x$ với $0^\circ < x < 45^\circ$. Chứng minh rằng:
  a) $\cos 2x = \cos^2 x - \sin^2 x$; b) $\tan 2x = \dfrac{2\tan x}{1 - \tan^2 x}$; c) $\sin 2x = \dfrac{2\tan x}{1 + \tan^2 x}$.
- **Bài 2.** Giả sử $M$ là một điểm ở trong tam giác $ABC$ sao cho $CM = CB$. Chứng minh rằng $AB > AM$.
- **Bài 3.** Cho tam giác $ABC$ ($AC > AB$). Trên cạnh $AC$ lấy điểm $D$ sao cho $CD = AB$. Gọi $E$ và $F$ theo thứ tự là trung điểm của $AD$ và $BC$. Chứng minh rằng $\widehat{CEF} = \dfrac{\widehat{A}}{2}$.
- **Bài 4.** Cho tam giác $ABC$ có $\widehat{A} = 2(\widehat{B} - \widehat{C})$, $BC = a,\; CA = b,\; AB = c$. Chứng minh rằng $a^2 b = (b - c)(b + c)^2$.
- **Bài 5.** Cho tứ giác $ABCD$ có $\widehat{DAC} = 130^\circ$, $\widehat{DBC} = 110^\circ$, $\widehat{ABD} = \widehat{BAC} = 30^\circ$. Tính $\widehat{ADC}$ và $\widehat{BCD}$.
