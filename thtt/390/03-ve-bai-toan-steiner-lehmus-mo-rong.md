---
layout: thtt_article
title: "Về bài toán Steiner–Lehmus mở rộng"
slug: "03-ve-bai-toan-steiner-lehmus-mo-rong"
section: "Ý kiến bạn đọc"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh), Nguyễn Sang (Hà Nội)"
issue: 390
month: "12"
year: 2009
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/390/03-ve-bai-toan-steiner-lehmus-mo-rong/
---

*LTS. Trên THTT số 388, tháng 10/2009, tác giả Nguyễn Minh Hà đã chứng minh Bài toán Steiner–Lehmus mở rộng bằng kiến thức lớp 7, trong đó sử dụng bài toán thú vị sau:*

**Bài toán 1.** *Cho tam giác $ABC$ có $AB < AC$ và $BE, CF$ thứ tự là các đường phân giác trong của tam giác. Chứng minh rằng $BF < CE$.*

*Bài viết được nhiều bạn đọc yêu thích. Trong số báo này xin giới thiệu cùng bạn đọc hai trong số rất nhiều bài viết gửi về Tòa soạn bàn thêm về cách chứng minh cho bài toán. Trước hết ta phát biểu lại Bài toán Steiner–Lehmus mở rộng.*

**Bài toán 2.** *Giả sử tam giác $ABC$ có $AB \le AC$ và $BE, CF$ là các đường phân giác trong của tam giác. Chứng minh rằng $BE \le CF$.*

### Cách chứng minh của tác giả Nguyễn Đức Tấn *(TP. Hồ Chí Minh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-03-steiner-h1.svg' | relative_url }}" alt="Hình 1 — Chứng minh của Nguyễn Đức Tấn">
  <figcaption>Hình 1 — Dựng điểm $M$ trên tia $Fx$ sao cho $FM = BE$.</figcaption>
</figure>

- Nếu $AB < AC$, trên nửa mặt phẳng bờ $EF$ không chứa $B$ vẽ tia $Fx$ sao cho $\widehat{EFx} = \widehat{BEF}$ (h. 1). Trên tia $Fx$ lấy điểm $M$ sao cho $FM = BE$.
  Từ $\triangle EFM = \triangle FEB$ (c.g.c) suy ra $BF = EM$ và $\widehat{EBF} = \widehat{EMF}$. Theo Bài toán 1 có $BF < CE \Rightarrow EM < CE$, suy ra
  $$\widehat{ECM} < \widehat{EMC}. \qquad (1)$$
  Từ $\widehat{ACB} < \widehat{ABC} \Rightarrow \widehat{ACF} < \widehat{EBF} = \widehat{EMF}. \qquad (2)$
  Từ $(1), (2)$ suy ra $\widehat{MCF} < \widehat{CMF} \Rightarrow BE = FM < CF$.
- Nếu $AB = AC$ thì dễ thấy $BE = CF$.

Vậy $BE \le CF$. Đẳng thức xảy ra $\Leftrightarrow AB = AC$. $\square$

### Chứng minh của Roger Cooke *(do tác giả Nguyễn Sang, Hà Nội sưu tầm)*

Chỉ sử dụng kiến thức lớp 7. Chỉ cần xét trường hợp $AB < AC \Leftrightarrow \widehat{ABC} > \widehat{ACB}$.

**Trường hợp 1:** Nếu $\widehat{CEB} < 90^\circ$ (h. 2) thì

$$\widehat{CEB} - \widehat{CFB} = \frac{1}{2}(\widehat{ABC} - \widehat{ACB}) \Rightarrow \widehat{CFB} < \widehat{CEB} < 90^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-03-steiner-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh của Roger Cooke khi góc CEB < 90 độ">
  <figcaption>Hình 2 — Trường hợp $\widehat{CEB} < 90^\circ$.</figcaption>
</figure>

Gọi $I = BE \cap CF$, kẻ $IH \perp AB$, $IK \perp AC$. Suy ra $IH = IK$ và $H$ thuộc đoạn $FB$. Thật vậy, nếu trái lại $F$ thuộc đoạn $BH$ hoặc $B$ thuộc đoạn $FH$ thì $\widehat{IFB} > \widehat{IHF} = 90^\circ$ hoặc $\widehat{IBF} > \widehat{IHB} = 90^\circ$, mâu thuẫn với các góc $\widehat{IBF}, \widehat{IFB}$ đều nhọn. Tương tự ta có $K$ thuộc đoạn $EC$. Vì $\triangle IHF$ và $\triangle IKE$ vuông có $\widehat{CFB} < \widehat{CEB}$ nên $\widehat{KIE} < \widehat{HIF}$.

Kẻ tia $Iz$ cắt $AB$ tại $G$ sao cho $\widehat{zIH} = \widehat{KIE}$, suy ra $G$ thuộc đoạn $FH$ hoặc đoạn $HB$. Do đó $\triangle IKE = \triangle IHG$ (g.c.g) $\Rightarrow IG = IE$ và $\widehat{IGH} = \widehat{IEK}$.

Nếu $G$ thuộc đoạn $FH$ thì $\widehat{IGF} > 90^\circ > \widehat{IFG} \Rightarrow IF > IG = IE$. Nếu $G$ thuộc đoạn $HB$ thì trong $\triangle IGF$ có $\widehat{IGF} > \widehat{IFG} \Rightarrow IF > IG = IE$ $(1)$.

Mặt khác từ $\widehat{ICB} < \widehat{IBC} \Rightarrow IB < IC$ $(2)$. Kết hợp $(1)$ và $(2)$ ta có $BE = BI + IE < CI + IF = CF$.

**Trường hợp 2:** Với $\widehat{CEB} \ge 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-03-steiner-h3.svg' | relative_url }}" alt="Hình 3 — Chứng minh của Roger Cooke khi góc CEB >= 90 độ">
  <figcaption>Hình 3 — Trường hợp $\widehat{CEB} \ge 90^\circ$.</figcaption>
</figure>

Trên nửa mặt phẳng bờ $BC$ chứa $A$, kẻ tia $Bx$ cắt $AC$ tại $M$ sao cho $\widehat{xBC} = \widehat{ACB}$ (h. 3). Suy ra $\widehat{CBx} < \widehat{CBA}$. Do đó $M$ thuộc đoạn $AC$.

Kẻ tia phân giác $BN$ của góc $\widehat{MBC}$ ($N \in AC$), ta có $\widehat{CBN} = \dfrac{1}{2}\widehat{CBM} < \dfrac{1}{2}\widehat{CBA} = \widehat{CBE}$, suy ra $N$ thuộc đoạn $EC \Rightarrow BN > BE \quad (3)$.

Gọi $P = BM \cap CF \Rightarrow BN = CP$ và $CP < CF \quad (4)$.

Từ $(3)$ và $(4)$ suy ra $BE < BN = CP < CF$. $\square$
