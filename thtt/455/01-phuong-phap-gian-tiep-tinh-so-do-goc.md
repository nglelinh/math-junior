---
layout: thtt_article
title: "Phương pháp gián tiếp tính số đo góc"
slug: "01-phuong-phap-gian-tiep-tinh-so-do-goc"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 455
month: "05"
year: 2015
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/455/01-phuong-phap-gian-tiep-tinh-so-do-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong các bài toán về tính số đo góc cũng như trong các bài toán chứng minh hình học, có những trường hợp ta gặp khó khăn khi chứng minh trực tiếp bài toán, khi đó có thể dùng phương pháp chứng minh gián tiếp.

## 1. Phương pháp chứng minh hai điểm trùng nhau

**Thí dụ 1.** *Cho tam giác $ABC$, $\widehat{BAC} = 60^\circ$, đường phân giác $CE$. Trên cạnh $AC$ lấy điểm $D$ sao cho $\widehat{CED} = 30^\circ$. Tính số đo góc $BDE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/thcs-h1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

*Tìm hướng giải (h.1).* Bằng cách đo trực tiếp, ta thấy $\widehat{BDE} = 30^\circ$, tức là $\triangle IDE$ cân ($I$ là giao điểm của $BD$ và $CE$), khi đó $\widehat{DIC} = 60^\circ$ nên $\widehat{B}_1 + \widehat{C}_1 = 60^\circ$. Ta lại có $\widehat{ABC} + \widehat{ACB} = 120^\circ$, nên $\widehat{B}_2 + \widehat{C}_2 = 60^\circ$.

Do $\widehat{C}_1 = \widehat{C}_2$ nên $\widehat{B}_1 = \widehat{B}_2$. Do đó ta vẽ $BD'$ là đường phân giác của góc $ABC$ rồi đi chứng minh điểm $D'$ trùng với điểm $D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/thcs-h2.svg' | relative_url }}" alt="Hình 2 — Lời giải Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải (h.2).** Kẻ đường phân giác $BD'$ của góc $ABC$, cắt $CE$ tại $I$. Ta có

$$\widehat{ABC} + \widehat{ACB} = 180^\circ - \widehat{BAC} = 180^\circ - 60^\circ = 120^\circ$$

nên $\widehat{B}_1 + \widehat{C}_1 = \dfrac{\widehat{ABC} + \widehat{ACB}}{2} = 60^\circ$, suy ra $\widehat{BIC} = 120^\circ$ và $\widehat{I}_1 = \widehat{I}_2 = 60^\circ$.

Gọi $IK$ là đường phân giác của $\triangle BIC$ thì $\widehat{I}_3 = \widehat{I}_4 = 60^\circ$, $\triangle BIE = \triangle BIK$ (g.c.g) $\Rightarrow IE = IK$, $\triangle CID' = \triangle CIK$ (g.c.g) $\Rightarrow ID' = IK$, suy ra $IE = ID'$. Tam giác $IED'$ cân tại $I$ có $\widehat{EID'} = 120^\circ$ nên $\widehat{IED'} = \widehat{ID'E} = 30^\circ$. Do $D' \in AC$ và $\widehat{CED} = 30^\circ$ nên $D'$ trùng $D$. Vậy $\widehat{BDE} = \widehat{BD'E} = 30^\circ$. $\blacksquare$

**Thí dụ 2.** *Cho tam giác $ABC$, $\widehat{BAC} = 115^\circ$, $\widehat{ABC} = 40^\circ$. Trên nửa mặt phẳng bờ $AB$ không chứa $C$, kẻ tia $Ax$ vuông góc với $AB$. Lấy điểm $E$ trên tia $Ax$ sao cho $AE = BC$. Tính số đo góc $AEB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/thcs-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

*Tìm hướng giải (h.3).* Bằng cách đo trực tiếp, ta thấy $\widehat{AEB} = 25^\circ$, tức là $\widehat{ABE} = 65^\circ$. Do đó ta lấy điểm $E'$ trên tia $Ax$ sao cho $\widehat{ABE'} = 65^\circ$ rồi chứng minh điểm $E'$ trùng với điểm $E$.

**Lời giải.** Trên tia $Ax$ lấy điểm $E'$ sao cho $\widehat{ABE'} = 65^\circ$. Lấy điểm $I$ trên đoạn $BE'$ sao cho $\widehat{E'AI} = 40^\circ$ thì $\widehat{BA'I}$ (tức $\widehat{BAI}$) $= 90^\circ - 40^\circ = 50^\circ$. Suy ra $\widehat{AIB} = 180^\circ - (65^\circ + 50^\circ) = 65^\circ$, do đó $\triangle AIB$ cân, $AI = AB$, và $\widehat{AIE'} = 180^\circ - 65^\circ = 115^\circ = \widehat{BAC}$.

Ta có $\triangle AIE' = \triangle BAC$ (g.c.g) nên $AE' = BC$. Ta lại có $BC = AE$ nên $AE = AE'$, suy ra $E'$ trùng $E$. Do đó $\widehat{ABE} = 65^\circ$, $\widehat{AEB} = 90^\circ - 65^\circ = 25^\circ$. $\blacksquare$

**Thí dụ 3.** *Cho tam giác $ABC$ có $\widehat{ABC} = 70^\circ$, $\widehat{ACB} = 50^\circ$, điểm $I$ nằm trong tam giác đó sao cho $\widehat{IBC} = \widehat{ICB} = 30^\circ$. Tính số đo các góc $IAB$ và góc $IAC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/thcs-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

*Tìm hướng giải (h.4).* Bằng cách đo trực tiếp, ta thấy $\widehat{IAB} = 40^\circ$ tức là $IA = IB = IC$, do đó ta vẽ $I'$ là tâm đường tròn ngoại tiếp tam giác $ABC$ rồi chứng minh điểm $I$ trùng với điểm $I'$.

**Lời giải.** Gọi $I'$ là tâm của đường tròn ngoại tiếp $\triangle ABC$. Ta có $\widehat{BAC} = 180^\circ - (70^\circ + 50^\circ) = 60^\circ$. Theo mối liên hệ giữa góc nội tiếp và góc ở tâm, ta có $\widehat{BI'C} = 2\widehat{BAC} = 120^\circ$ nên $\widehat{I'BC} = \widehat{I'CB} = 30^\circ$. Vậy $I'$ trùng $I$. Tam giác $IAB$ cân có $\widehat{IBA} = 70^\circ - 30^\circ = 40^\circ$ nên $\widehat{IAB} = 40^\circ$. Suy ra $\widehat{IAC} = 60^\circ - 40^\circ = 20^\circ$. $\blacksquare$

## 2. Phương pháp phản chứng

Trở lại thí dụ 3 nói trên. Ngoài cách giải bằng cách vẽ tâm $I'$ của đường tròn ngoại tiếp tam giác $ABC$ rồi chứng minh $I'$ trùng $I$ như trên, còn có thể chứng minh bằng phương pháp phản chứng (h.5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/thcs-h5.svg' | relative_url }}" alt="Hình 5 — Phương pháp phản chứng">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Ta có $\triangle IBC$ cân tại $I$ nên $IB = IC$ (1); $\widehat{BAC} = 180^\circ - (70^\circ + 50^\circ) = 60^\circ$, $\widehat{B}_2 = \widehat{ABC} - \widehat{B}_1 = 70^\circ - 30^\circ = 40^\circ$, $\widehat{C}_2 = \widehat{ACB} - \widehat{C}_1 = 50^\circ - 30^\circ = 20^\circ$.

Có thể chứng minh bằng phản chứng theo hai cách:

- **Cách 1.** Giả sử $\widehat{A}_1 > 40^\circ$ thì $\widehat{A}_2 < 20^\circ$. Xét $\triangle IAB$, do $\widehat{A}_1 > 40^\circ = \widehat{B}_2$ nên $IB > IA$. Xét $\triangle IAC$, do $\widehat{A}_2 < 20^\circ = \widehat{C}_2$ nên $IC < IA$. Suy ra $IB > IA > IC$, trái với (1).
  Giả sử $\widehat{A}_1 < 40^\circ$ thì $\widehat{A}_2 > 20^\circ$. Chứng minh tương tự ta được $IB < IC$, trái với (1).
  Vậy $\widehat{A}_1 = 40^\circ$, suy ra $\widehat{A}_2 = 20^\circ$.

- **Cách 2.** Giả sử $IB = IC < IA$. Xét $\triangle IAB$, do $IB < IA$ nên $\widehat{A}_1 < \widehat{B}_2 = 40^\circ$. Xét $\triangle IAC$, do $IC < IA$ nên $\widehat{A}_2 < \widehat{C}_2 = 20^\circ$. Suy ra $\widehat{A}_1 + \widehat{A}_2 < 60^\circ$, trái với $\widehat{BAC} = 60^\circ$. Giả sử $IB = IC > IA$. Chứng minh tương tự ta được $\widehat{A}_1 + \widehat{A}_2 > 60^\circ$, trái với $\widehat{BAC} = 60^\circ$. Vậy $IB = IC = IA$, suy ra $\widehat{A}_1 = \widehat{B}_2 = 40^\circ$, $\widehat{A}_2 = 20^\circ$. $\blacksquare$

## Bài tập tự luyện

*Các bạn thử dùng phương pháp chứng minh gián tiếp để giải các bài tập sau:*

**Bài 1.** Cho tam giác $ABC$, $\widehat{ABC} = 75^\circ$, $\widehat{ACB} = 60^\circ$, điểm $I$ nằm trong tam giác đó sao cho $\widehat{IBC} = \widehat{ICB} = 45^\circ$. Tính số đo các góc $IAB$ và góc $IAC$.

**Bài 2.** Cho tứ giác $ABCD$ có $\widehat{ABD} = 35^\circ$, $\widehat{ADB} = 30^\circ$, $\widehat{ACB} = 60^\circ$, $\widehat{ACD} = 70^\circ$. Gọi $O$ là giao điểm của $AC$ và $BD$. Tính số đo góc $AOB$.
