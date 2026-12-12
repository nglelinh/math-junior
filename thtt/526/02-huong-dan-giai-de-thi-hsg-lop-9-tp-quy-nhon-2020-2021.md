---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi lớp 9 TP. Quy Nhơn năm học 2020–2021"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-tp-quy-nhon-2020-2021"
section: "Hướng dẫn giải đề thi"
author: "Bùi Văn Chi (21/2 đường Lê Hồng Phong, TP. Quy Nhơn, Bình Định) giới thiệu"
issue: 526
month: 4
year: 2021
magazine_pages: "10–11, 13"
pages: "10–11, 13"
lang: vi
permalink: /thtt/526/02-huong-dan-giai-de-thi-hsg-lop-9-tp-quy-nhon-2020-2021/
---

**Bài 1.**

a) Ta có:
$$a^3 = \left(\sqrt[3]{26 - 15\sqrt{3}} + \sqrt[3]{26 + 15\sqrt{3}}\right)^3 = 52 + 3\sqrt[3]{(26 - 15\sqrt{3})(26 + 15\sqrt{3})} \cdot a = 52 + 3a$$
$$\Leftrightarrow a^3 - 3a - 52 = 0 \Leftrightarrow (a - 4)(a^2 + 4a + 13) = 0 \Leftrightarrow a = 4.$$
Thay $a = 4$ vào $B$ ta có $B = 4^3 + 12 \cdot 4 + 1 = 113$.

b) Từ $\left(x + \sqrt{1 + x^2}\right)\left(y + \sqrt{1 + y^2}\right) = 1$ suy ra $\sqrt{1 + x^2} + x = \sqrt{1 + y^2} - y\ (1)$.
Đặt $a = \sqrt{1 + x^2},\ b = \sqrt{1 + y^2}\ (a, b \ge 1)$ thì $x^2 - y^2 = a^2 - b^2\ (2)$ và $x + y = b - a$. Thay vào $(2)$:
$$(x - y)(b - a) = (a - b)(a + b) \quad (3).$$
- Nếu $a = b$: $x + y = 0$ (đpcm).
- Nếu $a \ne b$: $(3) \Leftrightarrow x - y = -(a + b)$, kết hợp $x + y = b - a$ suy ra $x = -a$ và $y = b$, vô lí vì $\sqrt{1 + y^2} = y \Rightarrow 1 = 0$.

Vậy $x + y = 0$.

**Bài 2.**

a) Đặt $a = x - y,\ b = y - z,\ c = z - x$ thì $a + b + c = 0 \Leftrightarrow a + b = -c$ và $a, b, c \ne 0$. Khi đó:
$$A = a^5 + b^5 + c^5 = (a + b)\left[(a^2 + b^2)^2 - ab(a^2 + b^2) - a^2b^2\right] + c^5 = (-c)(c^4 + 5a^2b^2 - 5abc^2) + c^5 = 5abc(c^2 - ab).$$
Do đó $A \mathrel{\vdots} 5abc = 5(x - y)(y - z)(z - x)$.

b) Viết phương trình thành $x^2 + x(3y + 2) + (2y^2 + 3y + 4) = 0\ (1)$.
Xem là PT bậc hai theo $x$, có $\Delta = (3y + 2)^2 - 4(2y^2 + 3y + 4) = y^2 - 12$.
Để $(1)$ có nghiệm nguyên thì $\Delta = k^2 \Leftrightarrow (y - k)(y + k) = 12\ (k \in \mathbb{Z})$.
Vì $y - k$ và $y + k$ cùng tính chẵn lẻ nên đều là ước chẵn của $12$, suy ra $y = 4$ hoặc $y = -4$.
- Với $y = 4$: $x_1 = -6,\ x_2 = -8$.
- Với $y = -4$: $x_3 = 6,\ x_4 = 4$.

Vậy PT có $4$ nghiệm nguyên $(x; y)$ là $(-6; 4), (-8; 4), (6; -4), (4; -4)$.

**Bài 3.**

a) Biến đổi $5x^2 - x + 5 = 5(x^2 - x + 1) + 4x$ và $x^4 + x^2 + 1 = (x^2 - x + 1)(x^2 + x + 1)$.
Đặt $a = x^2 - x + 1 > 0$, PT thành $(5a + 4x)^2 = a(a + 2x) \Leftrightarrow 12a^2 + 19ax + 8x^2 = 0 \Leftrightarrow \left(a + \dfrac{19}{24}x\right)^2 + \dfrac{23}{576}x^2 = 0$.
Đẳng thức xảy ra khi $a = x = 0$, vô lí vì $a > 0$. Vậy PT vô nghiệm.

b) Thay $1 = (xyz)^2$, ta có:
$$\frac{\sqrt{1 + x^3 + y^3}}{xy} = \sqrt{z^2 + \frac{x}{y^2} + \frac{y}{x^2}} \ge \sqrt{3\sqrt[3]{z^2 \cdot \frac{x}{y^2} \cdot \frac{y}{x^2}}} = \sqrt{3\sqrt[3]{\frac{z^3}{xyz}}} = \sqrt{3z}.$$
Tương tự cho hai phân thức còn lại rồi cộng vế theo vế và dùng BĐT Cauchy:
$$\frac{\sqrt{1 + x^3 + y^3}}{xy} + \frac{\sqrt{1 + y^3 + z^3}}{yz} + \frac{\sqrt{1 + z^3 + x^3}}{zx} \ge \sqrt{3z} + \sqrt{3x} + \sqrt{3y} \ge 3\sqrt[3]{\sqrt{27xyz}} = 3\sqrt{3}.$$
Dấu "$=$" xảy ra khi $x = y = z = 1$.

**Bài 4.**

a) Xét $\triangle ABD$ và $\triangle AEB$ có $\widehat{ABD} = \widehat{AEB}$ và $\widehat{BAD}$ chung $\Rightarrow \triangle ABD \sim \triangle AEB \Rightarrow AB^2 = AD \cdot AE\ (1)$.
Trong $\triangle OAB$ vuông tại $B$ có đường cao $BH$: $AB^2 = AH \cdot AO\ (2)$.
Từ $(1), (2)$ suy ra $AD \cdot AE = AH \cdot AO \Rightarrow \triangle ADH \sim \triangle AOE\ (\text{c.g.c}) \Rightarrow \widehat{AHD} = \widehat{AEO}$.
Mà $\widehat{AHD} + \widehat{DHO} = 180^\circ$ nên $\widehat{AEO} + \widehat{DHO} = 180^\circ$, tức tứ giác $OEDH$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Bài 4: Đường tròn (O) với tiếp tuyến AB, AC, cát tuyến ADE và ba điểm thẳng hàng A, P, K">
</figure>

b) Ta có $\widehat{AHD} = \widehat{DEO} = \widehat{ODE} = \widehat{OHE}$. Do $HB \perp HA$ nên $HI$ là phân giác trong và $HA$ là phân giác ngoài của $\widehat{DHE}$ trong $\triangle DHE$, suy ra $\dfrac{AD}{AE} = \dfrac{ID}{IE}\ (4)$.
Vì $DQ \parallel BE$ và $DP \parallel BE$, theo định lý Thales: $\dfrac{DQ}{BE} = \dfrac{AD}{AE}$ và $\dfrac{DP}{BE} = \dfrac{ID}{IE}$. Kết hợp $(4)$ suy ra $DQ = DP$, đồng thời vì $BE = EK$ nên $\dfrac{AD}{AE} = \dfrac{DP}{EK}$.
Xét $\triangle ADP$ và $\triangle AEK$ có $\dfrac{AD}{AE} = \dfrac{DP}{EK}$ và $\widehat{ADP} = \widehat{AEK}$ (đồng vị) $\Rightarrow \triangle ADP \sim \triangle AEK\ (\text{c.g.c}) \Rightarrow \widehat{DAP} = \widehat{EAK}$. Vậy $A, P, K$ thẳng hàng.

**Bài 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Bài 5: Đường tròn nội tiếp (O) của tam giác ABC và trung điểm M của EF">
</figure>

Trong $\triangle OCE$ vuông tại $E$ có đường cao $EM$: $CE^2 = CO \cdot CM\ (3)$.
Mặt khác $\triangle CEP \sim \triangle CDE\ (\text{g.g}) \Rightarrow CD \cdot CP = CE^2\ (2)$.
Từ $(2), (3)$ suy ra $CD \cdot CP = CO \cdot CM \Rightarrow \triangle CDM \sim \triangle COP\ (\text{c.g.c}) \Rightarrow$ tứ giác $OMPD$ nội tiếp $\Rightarrow \widehat{CMP} = \widehat{ODC} = \widehat{OMD}$ (do $\triangle OMD$ và $\triangle ODC$ liên hệ qua nội tiếp).
Mà $OM \perp ME$ nên $\widehat{DME} = \widehat{EMP}\ (5) \Rightarrow ME$ là phân giác $\widehat{DMP}$, đồng thời $\widehat{DMF} = \widehat{PMF}$.
Vì $OMPD$ nội tiếp nên $\widehat{DOP} = \widehat{DMP}$. Kết hợp $\widehat{DOP} = 2\widehat{DFP}$ và $\widehat{DMP} = 2\widehat{DME}$ suy ra $\widehat{DFP} = \widehat{DME}$.
Lại có $\widehat{DPF} = \widehat{DEM}$ nên $\triangle PFD \sim \triangle EMD\ (\text{g.g}) \Rightarrow \widehat{FDP} = \widehat{MDE} \Rightarrow \widehat{MDF} = \widehat{EDP}$.
Kết hợp $\widehat{DFM} = \widehat{DPE}$ suy ra $\triangle DFM \sim \triangle DPE\ (\text{g.g}) \Rightarrow \dfrac{PE}{FM} = \dfrac{PD}{FD} \Leftrightarrow \dfrac{PE}{PD} = \dfrac{FM}{FD}$.
