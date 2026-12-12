---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 77 & Bài toán 79)"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-77"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 548
month: 2
year: 2023
magazine_pages: "45"
pages: "45"
lang: vi
permalink: /thtt/548/11-du-lich-the-gioi-qua-cac-bai-toan-hay-77/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 77 (IMO 1975)

*Trong mặt phẳng của tam giác bất kỳ $ABC$ và về phía ngoài tam giác ấy người ta dựng các tam giác $BCP, CAQ, ABR$ sao cho $\widehat{PBC} = \widehat{CAQ} = 45^\circ$, $\widehat{BCP} = \widehat{QCA} = 30^\circ$, $\widehat{ABR} = \widehat{BAR} = 15^\circ$. Chứng minh rằng $\widehat{QRP} = 90^\circ$ và $QR = RP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 77 (IMO 1975)">
  <figcaption>Các tam giác dựng ngoài $BCP, CAQ, ABR$ tạo thành tam giác vuông cân $PQR$ tại $R$.</figcaption>
</figure>

**Lời giải.** Ký hiệu $AB = c, BC = a, CA = b$ và $S$ là diện tích tam giác $ABC$. Áp dụng định lý hàm số sin cho các tam giác $ACQ, ABR, BCP$ ta có:

$$QA = \frac{b\sin 30^\circ}{\sin 105^\circ} = \frac{b}{2\cos 15^\circ};\qquad QC = \frac{b}{\sqrt{2}\cos 15^\circ};$$

$$AR = BR = \frac{c\sin 15^\circ}{\sin 150^\circ} = \frac{c}{2\cos 15^\circ};\qquad BP = \frac{a}{2\cos 15^\circ};\qquad CP = \frac{a}{\sqrt{2}\cos 15^\circ}.$$

Đặt $k = \dfrac{1}{\cos 15^\circ}$, ta có $QA = \dfrac{kb}{2}, QC = \dfrac{kb}{\sqrt{2} }, AR = BR = \dfrac{kc}{2}, BP = \dfrac{ka}{2}, CP = \dfrac{ka}{\sqrt{2} }$. Áp dụng định lý côsin ta có:

$$QR^2 = AR^2 + QA^2 - 2AR \cdot QA \cos(\widehat{A} + 60^\circ) = \frac{k^2}{4}\left(c^2 + b^2 - 2bc\cos(\widehat{A} + 60^\circ)\right);$$

$$PR^2 = BR^2 + PB^2 - 2BR \cdot PB \cos(\widehat{B} + 60^\circ) = \frac{k^2}{4}\left(c^2 + a^2 - 2ac\cos(\widehat{B} + 60^\circ)\right);$$

$$PQ^2 = CP^2 + CQ^2 - 2CP \cdot CQ \cos(\widehat{C} + 60^\circ) = \frac{k^2}{2}\left(a^2 + b^2 - 2ab\cos(\widehat{C} + 60^\circ)\right).$$

*(Lưu ý: trên bản in góc ở $PR^2$ bị in nhầm thành $\widehat{C} + 60^\circ$, đúng theo hình là $\widehat{B} + 60^\circ$, cách biến đổi tương tự hoàn toàn).* Ta chứng minh $QR^2 = PR^2$:

$$\Leftrightarrow b^2 - 2bc\left(\frac{1}{2}\cos A - \frac{\sqrt{3} }{2}\sin A\right) = a^2 - 2ac\left(\frac{1}{2}\cos B - \frac{\sqrt{3} }{2}\sin B\right)$$

$$\Leftrightarrow b^2 - bc\cos A + \sqrt{3}bc\sin A = a^2 - ac\cos B + \sqrt{3}ac\sin B$$

$$\Leftrightarrow b^2 - \frac{b^2 + c^2 - a^2}{2} + 2\sqrt{3}S = a^2 - \frac{a^2 + c^2 - b^2}{2} + 2\sqrt{3}S,$$

đẳng thức này luôn đúng nên $QR = PR$. Tương tự ta chứng minh được:

$$c^2 + b^2 - 2bc\cos(\widehat{A} + 60^\circ) = a^2 + b^2 - 2ab\cos(\widehat{C} + 60^\circ),$$

suy ra $QR^2 + PR^2 = 2QR^2 = PQ^2$, hay tam giác $PQR$ vuông cân tại $R$ (đpcm).

*Nhận xét.* Bạn đọc có thể dùng phép quay để giải bài toán này. Hoan nghênh các bạn Hà Phương Anh (9A, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ) và Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã có lời giải đúng. *— Như Hoàng*

## Bài tập đề nghị (Bài toán 79)

*Mời bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 31/3/2023.*

**Bài toán 79.** Chứng minh rằng với mọi số thực $w, x, y, z$ ta có:

$$\sqrt[3]{w^3 + x^3 + y^3 + z^3} \le \sqrt{w^2 + x^2 + y^2 + z^2}.$$

*— Khánh Hữu (Hà Nội)*
