---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 10 & Bài toán 12)"
slug: 14-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Thái Nhật Phượng, Lê Mai, Đậu Công Nho"
issue: 489
month: "03"
year: 2018
magazine_pages: "43–44"
pages: [45, 46]
lang: vi
permalink: /thtt/489/14-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 10
Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các tia phân giác của các góc $\widehat{A}, \widehat{B}, \widehat{C}$ cắt $(O)$ lần lượt tại $D, E, F$ ($D \neq A; E \neq B; F \neq C$). Chứng minh rằng:

$$AD + BE + CF > AB + BC + CA.$$

### Cách giải 1 *(Dùng tâm đường tròn nội tiếp $I$)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-14-01.svg' | relative_url }}" alt="Hình minh họa Cách giải 1, 5, 6 Bài toán 10">
</figure>

Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Ta có kết quả quen thuộc $DI = DB = DC \Rightarrow 2DI = DB + DC > BC$. Tương tự $2EI > CA$, $2FI > AB$. Mặt khác $IA + IB > AB, IB + IC > BC, IC + IA > CA$. Cộng theo vế các bất đẳng thức trên ta được:
$$2(DI + IA + EI + IB + FI + IC) > 2(AB + BC + CA) \Rightarrow AD + BE + CF > AB + BC + CA. \quad \square$$

### Cách giải 2 *(Tạo hai tam giác bằng nhau)*
Trên tia đối của tia $CA$ lấy điểm $G$ sao cho $CG = AB$. Lại có $BD = CD$, $\widehat{ABD} = \widehat{GCD}$ (tứ giác $ABDC$ nội tiếp) nên $\triangle ABD = \triangle GCD$ (c.g.c) $\Rightarrow AD = GD$. Suy ra $2AD = AD + GD > AG = AC + AB$. Tương tự $2BE > BC + BA$, $2CF > CA + CB$. Cộng lại ta được $AD + BE + CF > AB + BC + CA$. $\square$

### Cách giải 3 *(So sánh $AD$ với đoạn trung gian $AM$)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-14-02.svg' | relative_url }}" alt="Hình minh họa Cách giải 3 Bài toán 10">
</figure>

- Nếu $AB = AC$ thì $AD$ là đường kính nên $AD > AB, AD > AC \Rightarrow AD > \dfrac{AB + AC}{2}$.
- Nếu $AB < AC$, lấy $B' \in AC$ sao cho $AB' = AB \Rightarrow \triangle AB'D = \triangle ABD$ (c.g.c) $\Rightarrow DB' = DB = DC$. Lấy $M$ là trung điểm $CB'$ thì $DM \perp B'C$, suy ra $AD > AM = \dfrac{AB' + AC}{2} = \dfrac{AB + AC}{2}$.

Tương tự $BE > \dfrac{BC + BA}{2}$ và $CF > \dfrac{CA + CB}{2}$, cộng lại suy ra điều phải chứng minh. $\square$

### Cách giải 4 *(Kẻ đường vuông góc $DH \perp AB, DK \perp AC$)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-14-03.svg' | relative_url }}" alt="Hình minh họa Cách giải 4 Bài toán 10">
</figure>

- Nếu $AB = AC$: theo Cách 3 có $2AD > AB + AC$.
- Nếu $AB < AC$: kẻ $DH \perp AB, DK \perp AC$. Vì $DB = DC, \widehat{DBH} = \widehat{DCK}$ nên $\triangle DBH = \triangle DCK \Rightarrow BH = CK$. Ta có $AD > AH$ và $AD > AK$ nên $2AD > AH + AK = AB + BH + AC - CK = AB + AC$. Tương tự cho $BE, CF$ rồi cộng lại. $\square$

### Cách giải 5 *(Dùng định lý Ptolemy)*
Với $I$ là tâm nội tiếp $\triangle ABC$, có $DI = DB = DC$. Theo định lý Ptolemy: $AD \cdot BC = DB \cdot AC + DC \cdot AB \Rightarrow AD = \dfrac{DI}{BC}(AB + AC)$. Vì $2DI = DB + DC > BC \Rightarrow \dfrac{DI}{BC} > \dfrac{1}{2} \Rightarrow AD > \dfrac{AB + AC}{2}$. Tương tự cho $BE, CF$. $\square$

### Cách giải 6 *(Tính trực tiếp độ dài $AD$ theo ba cạnh $a, b, c$)*
Đặt $BC = a, CA = b, AB = c$, gọi $P = AD \cap BC$. Ta có $PB = \dfrac{ca}{b + c}, PC = \dfrac{ab}{b + c}$, $AP = \dfrac{\sqrt{bc(a + b + c)(b + c - a)}}{b + c}$. Do $PA \cdot PD = PB \cdot PC$ nên:
$$PD = \frac{a^2\sqrt{bc}}{(b + c)\sqrt{(a + b + c)(b + c - a)}} \Rightarrow AD = AP + PD = \frac{\sqrt{bc}(b + c)}{\sqrt{(a + b + c)(b + c - a)}}.$$
Ta có $\dfrac{\sqrt{bc}(b + c)}{\sqrt{(a + b + c)(b + c - a)}} > \dfrac{b + c}{2} \Leftrightarrow 4bc > (b + c)^2 - a^2 \Leftrightarrow a^2 - (b - c)^2 > 0$ (đúng). Vậy $AD > \dfrac{b + c}{2}$. Tương tự $BE > \dfrac{c + a}{2}, CF > \dfrac{a + b}{2}$, suy ra đpcm. $\square$

*Tác giả lời giải: Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa). Biên tập: Lê Mai (Hà Nội).*

---

## Bài toán 12 *(Đề ra kỳ này, gửi lời giải trước 30/4/2018)*
Cho tam giác $ABC$ có $BC < BA$, đường phân giác trong $BE$ và đường trung tuyến $BD$ ($E, D \in AC$). Qua $C$ kẻ đường vuông góc với $BE$ tại $F$, cắt $BD$ tại $G$. Chứng minh rằng $GE \parallel BC$.

*Đậu Công Nho (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*
