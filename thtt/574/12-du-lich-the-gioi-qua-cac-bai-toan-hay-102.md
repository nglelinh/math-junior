---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 102 & Đề bài toán 104"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-102"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 574
month: 4
year: 2025
magazine_pages: "46"
lang: vi
permalink: /thtt/574/12-du-lich-the-gioi-qua-cac-bai-toan-hay-102/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### BÀI TOÁN 102 (IMO short-list 2002)
*Cho tam giác $ABC$ và điểm $F$ nằm trong tam giác thỏa mãn $\widehat{AFB} = \widehat{BFC} = \widehat{CFA}$. Gọi $D$ và $E$ lần lượt là giao điểm của $BF$ với $AC$ và $CF$ với $AB$. Chứng minh $AB + AC \ge 4DE$ (1).*

**Lời giải.**

**Cách 1.** Chúng ta cần nhận xét sau: *Cho tam giác $DEF$. $P$ và $Q$ lần lượt nằm trên các cạnh $FD, FE$ (kéo dài) sao cho $PF \ge \lambda DF, QF \ge \lambda EF$ với $\lambda > 0$. Nếu $\widehat{PFQ} \ge 90^\circ$ thì $PQ \ge \lambda DE$.*

Thật vậy, đặt $\widehat{PFQ} = \alpha$ thì do $\alpha \ge 90^\circ$ nên $-\cos\alpha \ge 0$. Theo định lý cô sin ta có:
$$PQ^2 = PF^2 + QF^2 - 2\cos\alpha \cdot PF \cdot QF \ge (\lambda DF)^2 + (\lambda EF)^2 - 2\cos\alpha(\lambda DF)(\lambda EF) = (\lambda DE)^2.$$
Vậy $PQ \ge \lambda DE$. Quay trở lại bài toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art12-fig01.svg' | relative_url }}" alt="Hình vẽ lời giải Bài toán 102">
</figure>

Dựng ra phía ngoài tam giác $ABC$ các tam giác đều $AQB$ và $APC$. Dễ thấy các tứ giác $AQBF$ và $APCF$ nội tiếp và các điểm $Q, E, F, C$ và $P, D, F, B$ thẳng hàng. Gọi $M$ là trung điểm của $AC$ và $P_2 = PM \cap (APC)$. Kẻ $FP_1 \perp AC$ ($P_1 \in AC$). Suy ra $PM \perp AC$. Ta có:
$$\frac{PD}{DF} = \frac{PM}{FP_1} \ge \frac{PM}{MP_2} = 3 \Rightarrow PF \ge 4DF.$$
Tương tự: $QF \ge 4EF$.

Do $\widehat{DFE} = 120^\circ$ nên theo nhận xét trên ta có: $PQ \ge 4DE$. Theo BĐT tam giác ta có:
$$AB + AC = AQ + AP \ge PQ \ge 4DE \quad (\text{đpcm}).$$

*Chú ý.* Có thể chứng minh $PF \ge 4DF$ như sau:
$$S_{AFC} = S_{AFD} + S_{CFD} \Leftrightarrow AF \cdot CF = AF \cdot DF + CF \cdot DF \Rightarrow DF = \frac{AF \cdot CF}{AF + CF} \quad (*).$$
Theo định lý Ptolemy ta có:
$$PF = AF + CF \Rightarrow \frac{PF}{DF} = \frac{(AF + CF)^2}{AF \cdot CF} \ge 4.$$

**Cách 2.** Đặt $AF = x, BF = y, CF = z$. Theo $(*)$ ta có: $EF = \dfrac{xy}{x + y}$ và tương tự: $DF = \dfrac{xz}{x + z}$. Áp dụng định lý cô sin cho các tam giác $ABF, ACF, DEF$, BĐT (1) trở thành:
$$\sqrt{x^2 + xy + y^2} + \sqrt{x^2 + xz + z^2} \ge 4\sqrt{\left(\frac{xy}{x + y}\right)^2 + \left(\frac{xz}{x + z}\right)^2 + \frac{xy}{x + y} \cdot \frac{xz}{x + z}} \quad (2).$$
Vì $\dfrac{x + y}{4} \ge \dfrac{xy}{x + y}$ và $\dfrac{x + z}{4} \ge \dfrac{xz}{x + z}$ nên BĐT (2) được chứng minh nếu ta chứng minh được:
$$\sqrt{x^2 + xy + y^2} + \sqrt{x^2 + xz + z^2} \ge \sqrt{(x + y)^2 + (x + z)^2 + (x + y)(x + z)} \quad (3).$$
Ta có:
$$\begin{aligned}
(3) &\Leftrightarrow x^2 + xy + y^2 + x^2 + xz + z^2 + 2\sqrt{(x^2 + xy + y^2)(x^2 + xz + z^2)} \ge (x + y)^2 + (x + z)^2 + (x + y)(x + z) \\
&\Leftrightarrow 2\sqrt{(x^2 + xy + y^2)(x^2 + xz + z^2)} \ge x^2 + 2(y + z)x + yz \\
&\Leftrightarrow 4(x^2 + xy + y^2)(x^2 + xz + z^2) \ge \left[x^2 + 2(y + z)x + yz\right]^2 \\
&\Leftrightarrow 3(x - yz)^2 \ge 0 \quad (\text{chính xác là } 3x^2(y - z)^2 \ge 0).
\end{aligned}$$
BĐT cuối đúng suy ra đpcm.

*Nhận xét.* Rất tiếc là Tòa soạn không nhận được bài giải nào của các bạn cho bài này. *(Như Hoàng)*

---

### BÀI TẬP ĐỀ NGHỊ
*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/5/2025.*

**BÀI TOÁN 104.** *Cho các số thực $a, b, c, d, e$ thỏa mãn các điều kiện: $a + b + c + d + e = 8$ và $a^2 + b^2 + c^2 + d^2 + e^2 = 16$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $a$.*

*Khánh Hữu (Hà Nội)*
