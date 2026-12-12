---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 99 – Đề bài toán 101)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-99-101"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Hữu Văn – Hoàng Thành Đạt – Như Hoàng – Nguyễn Tri Phương"
issue: 579
month: 9
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/579/nhieu-cach-giai-cho-mot-bai-toan-99-101/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 99

**Đề bài.** *Cho hình chóp $$S.ABCD$$ có đáy $$ABCD$$ là hình thang cân, $$AD \parallel BC$$, $$AD = 2a$$, $$AB = BC = CD = a$$, $$SA \perp (ABCD)$$. Biết $$d(A, (SBD)) = \frac{a\sqrt{2}}{2}$$. Tính côsin góc giữa hai mặt phẳng $$(SAB)$$ và $$(SCD)$$.*

### Cách 1 (Công thức thể tích)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art11-fig01.svg' | relative_url }}" alt="Hình vẽ Cách 1 — Bài toán 99">
</figure>

Kéo dài $$AB$$ và $$CD$$ cắt nhau tại $$E \Rightarrow (SAB) \cap (SCD) = SE$$. Gọi $$\varphi = \widehat{((SAB), (SCD))}$$, ta có $$\sin\varphi = \frac{3V_{SADE} \cdot SE}{2S_{\triangle SAE} \cdot S_{\triangle SDE}}$$.

Do $$BC = \frac{1}{2}AD$$ nên $$B, C$$ là trung điểm $$AE, DE$$, suy ra $$\triangle ADE$$ đều cạnh $$2a$$ và $$BD \perp AE \Rightarrow BD \perp (SAB)$$. Kẻ $$AH \perp SB$$ tại $$H \Rightarrow AH \perp (SBD) \Rightarrow AH = \frac{a}{\sqrt{2}}$$. Từ $$\triangle SAB$$ vuông tại $$A$$ với $$AB = a$$, tính được $$SA = a$$.

Từ đó: $$S_{\triangle ADE} = a^2\sqrt{3}$$, $$V_{SAED} = \frac{a^3\sqrt{3}}{3}$$, $$SE = a\sqrt{5}$$, $$S_{\triangle SAE} = a^2$$. Vì $$\triangle SDE$$ cân tại $$S$$ nên $$SC = \sqrt{SE^2 - EC^2} = 2a$$ và $$S_{\triangle SDE} = 2a^2$$. Vậy:

$$\sin\varphi = \frac{3 \cdot \frac{a^3\sqrt{3}}{3} \cdot a\sqrt{5}}{2 \cdot a^2 \cdot 2a^2} = \frac{\sqrt{15}}{4} \Rightarrow \cos\varphi = \sqrt{1 - \sin^2\varphi} = \frac{1}{4}.$$

### Cách 2 (Tỉ số khoảng cách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art11-fig02.svg' | relative_url }}" alt="Hình vẽ Cách 2 và Cách 3 — Bài toán 99">
</figure>

Ta dùng $$\sin\varphi = \frac{d(D, (SAE))}{d(D, SE)}$$. Do $$DB \perp (SAB)$$ nên $$d(D, (SAB)) = DB = a\sqrt{3}$$. Kẻ $$DH \perp SE$$ thì $$DH = \frac{SC \cdot ED}{SE} = \frac{4a}{\sqrt{5}}$$. Suy ra $$\sin\varphi = \frac{\sqrt{15}}{4} \Rightarrow \cos\varphi = \frac{1}{4}$$.

### Cách 3 (Xác định góc trực tiếp)

Kẻ $$DH \perp SE$$ (1). Vì $$BD \perp (SAB)$$ nên $$BD \perp SE \Rightarrow SE \perp (BDH) \Rightarrow SE \perp BH$$ (2). Suy ra $$\varphi = \widehat{DHB}$$. Từ $$\triangle EHB \backsim \triangle EAS$$ có $$HB = \frac{EB \cdot SA}{SE} = \frac{a}{\sqrt{5}}$$ và $$HD = \sqrt{BH^2 + BD^2} = \frac{4a}{\sqrt{5}}$$. Do đó $$\cos\varphi = \frac{BH}{DH} = \frac{1}{4}$$.

### Cách 4 (Hình chiếu diện tích)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art11-fig03.svg' | relative_url }}" alt="Hình vẽ Cách 4 — Bài toán 99">
</figure>

Kẻ $$CH \parallel BD$$ ($$H \in AB$$) $$\Rightarrow CH \perp (SAB) \Rightarrow \triangle SBH$$ là hình chiếu vuông góc của $$\triangle SCD$$ lên $$(SAB)$$. Với $$M$$ là trung điểm $$AD$$, dễ thấy $$BH = \frac{a}{2}$$, nên $$S_{\triangle SBH} = \frac{1}{2}SA \cdot BH = \frac{a^2}{4}$$. Lại có $$CD \perp SC$$ nên $$S_{\triangle SCD} = \frac{1}{2}SC \cdot CD = a^2$$. Vậy $$\cos\varphi = \frac{S_{\triangle SBH}}{S_{\triangle SCD}} = \frac{1}{4}$$.

### Cách 5 (Góc giữa hai đường thẳng vuông góc với hai mặt phẳng)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art11-fig04.svg' | relative_url }}" alt="Hình vẽ Cách 5 — Bài toán 99">
</figure>

Có $$BD \perp (SAB)$$. Kẻ $$AH \perp SC \Rightarrow AH \perp (SCD)$$. Gọi $$F = AC \cap BD$$, kẻ $$FE \parallel AH$$ ($$E \in SC$$) $$\Rightarrow FE \perp (SCD)$$, suy ra $$\varphi = \widehat{(FB, FE)}$$. Tính được $$BF = \frac{a\sqrt{3}}{3}$$, $$FE = \frac{a\sqrt{3}}{6}$$, $$BE = \frac{a\sqrt{2}}{2}$$, nên:

$$\cos\varphi = \left\lvert \frac{BF^2 + FE^2 - BE^2}{2BF \cdot FE} \right\rvert = \frac{1}{4}.$$

### Cách 6 (Phương pháp tọa độ Oxyz)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art11-fig05.svg' | relative_url }}" alt="Hình vẽ Cách 6 — Hệ trục tọa độ Oxyz cho Bài toán 99">
</figure>

Chọn hệ trục tọa độ với $$A(0; 0; 0)$$, $$E\left(\frac{a\sqrt{3}}{2}; 0; 0\right)$$, $$D(0; 2a; 0)$$, $$S(0; 0; a)$$, $$B\left(\frac{a\sqrt{3}}{2}; \frac{a}{2}; 0\right)$$, $$C\left(\frac{a\sqrt{3}}{2}; \frac{3a}{2}; 0\right)$$. Hai vectơ pháp tuyến của $$(SAB)$$ và $$(SCD)$$ lần lượt là $$\vec{n}_1 = (-1; \sqrt{3}; 0)$$ và $$\vec{n}_2 = (1; \sqrt{3}; 2\sqrt{3})$$. Suy ra:

$$\cos\varphi = \frac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lvert \vec{n}_1 \rvert \cdot \lvert \vec{n}_2 \rvert} = \frac{1}{4}.$$

### Cách 7 (Mặt phẳng song song)

Dựng mặt phẳng $$(BMN) \parallel (SCD)$$, khi đó góc giữa $$(SAB)$$ và $$(SCD)$$ bằng góc giữa $$(SAB)$$ và $$(BMN)$$, rồi áp dụng một trong sáu cách trên.

*Tác giả lời giải:* Nguyễn Hữu Văn (GV THPT Quỳ Châu, Nghệ An) & Hoàng Thành Đạt (GV THPT Thanh Chương 3, Nghệ An). *Phụ trách chuyên mục:* Như Hoàng (Hà Nội).

## Đề bài toán 101

**Bài toán 101.** *Giải phương trình nghiệm nguyên: $$x^2 + xy - 2y + 1 = 0$$.*

*Tác giả:* Nguyễn Tri Phương (GV THCS Nhơn Mỹ, An Nhơn, Bình Định). *(Hạn gửi lời giải: trước ngày 30/10/2025.)*
