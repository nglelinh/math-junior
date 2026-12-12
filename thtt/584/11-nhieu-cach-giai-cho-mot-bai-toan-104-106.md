---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 104 – Bài toán 106)"
issue: 584
order: 11
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đôn – Như Hoàng – Phù Du"
pages: "44–45"
permalink: /thtt/584/nhieu-cach-giai-cho-mot-bai-toan-104-106/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 104

**Đề bài.** Trong lễ kỷ niệm 60 năm thành lập trường THPT Đô Lương 2, nhà trường tổ chức cho các khối lớp cắm trại. Các trại có dạng hình chóp $$S.ABCD$$ trong đó đáy $$ABCD$$ là hình thang cân, đường chéo $$BD = 8\text{ m}$$, $$BC = 2AD$$, $$\triangle SBC$$ cân tại $$S$$ và nằm trong mặt phẳng vuông góc với đáy, cạnh $$SB$$ tạo với mặt đáy góc $$45^\circ$$. Tính độ dài cạnh đáy $$AD$$ để phần không gian bên trong trại lớn nhất, lúc đó tính thể tích phần không gian trong trại.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art11-fig01.svg' | relative_url }}" alt="Hình chóp S.ABCD và các đường cao">
  <figcaption>Hình chóp S.ABCD với đường cao SM ⊥ BC và DH ⊥ BC</figcaption>
</figure>

**Lời giải.** Kẻ $$SM \perp BC$$, $$DH \perp BC$$ ($$M, H \in BC$$). Do $$\triangle SBC$$ cân tại $$S$$ và $$(SBC) \perp (ABCD)$$ nên $$MB = MC$$ và $$SM \perp (ABCD)$$, suy ra $$SM$$ là đường cao của hình chóp $$S.ABCD$$.

Đặt $$AD = x > 0 \implies BC = 2x$$, $$HC = \dfrac{x}{2}$$, $$BH = \dfrac{3x}{2}$$. Khi đó:

$$DH = \sqrt{BD^2 - BH^2} = \sqrt{64 - \dfrac{9x^2}{4}} = \dfrac{\sqrt{256 - 9x^2}}{2},$$

$$S_{ABCD} = \dfrac{BC + AD}{2} \cdot DH = \dfrac{3x}{2} \cdot \dfrac{\sqrt{256 - 9x^2}}{2} = \dfrac{3x}{4}\sqrt{256 - 9x^2}.$$

Ta có $$SM = BM \cdot \tan 45^\circ = x$$, suy ra thể tích hình chóp là:

$$V_{S.ABCD} = \dfrac{1}{3} \cdot x \cdot \dfrac{3x}{4}\sqrt{256 - 9x^2} = \dfrac{1}{4}x^2\sqrt{256 - 9x^2}.$$

### Cách 1: Sử dụng bất đẳng thức

*Bổ đề.* Với ba số dương $$a, b, c$$, ta có $$abc \le \sqrt{\left(\dfrac{a^2 + b^2 + c^2}{3}\right)^3}$$ (vì $$a^2 + b^2 + c^2 \ge 3\sqrt[3]{(abc)^2}$$). Đẳng thức xảy ra khi $$a = b = c$$.

Áp dụng bổ đề:

$$V_{S.ABCD} = \dfrac{1}{4} \cdot \dfrac{2}{9} \cdot \dfrac{3x}{\sqrt{2}} \cdot \dfrac{3x}{\sqrt{2}} \cdot \sqrt{256 - 9x^2} \le \dfrac{1}{18}\sqrt{\dfrac{\left(\dfrac{9x^2}{2} + \dfrac{9x^2}{2} + 256 - 9x^2\right)^3}{27}} = \dfrac{1}{18}\sqrt{\dfrac{256^3}{27}} = \dfrac{2048\sqrt{3}}{81}\text{ m}^3.$$

Dấu "=" xảy ra khi $$\dfrac{3x}{\sqrt{2}} = \sqrt{256 - 9x^2} \implies x = \dfrac{16\sqrt{6}}{9} \approx 4{,}35\text{ m}$$.

### Cách 2: Sử dụng phương pháp hàm số

Xét hàm số $$f(x) = \dfrac{1}{4}x^2\sqrt{256 - 9x^2}$$ trên $$\left(0;\; \dfrac{16}{3}\right]$$. Ta có:

$$f'(x) = \dfrac{x\sqrt{256 - 9x^2}}{2} - \dfrac{9x^3}{4\sqrt{256 - 9x^2}} = \dfrac{-27x^3 + 512x}{4\sqrt{256 - 9x^2}}.$$

Giải $$f'(x) = 0$$ trên $$\left(0;\; \dfrac{16}{3}\right)$$ thu được duy nhất $$x = \dfrac{16\sqrt{6}}{9}$$. Lập bảng biến thiên: $$f'(x) > 0$$ trên $$\left(0;\; \dfrac{16\sqrt{6}}{9}\right)$$ và $$f'(x) < 0$$ trên $$\left(\dfrac{16\sqrt{6}}{9};\; \dfrac{16}{3}\right)$$.

Do đó $$\max V_{S.ABCD} = f\!\left(\dfrac{16\sqrt{6}}{9}\right) = \dfrac{2048\sqrt{3}}{81}\text{ m}^3$$ khi $$AD = x = \dfrac{16\sqrt{6}}{9} \approx 4{,}35\text{ m}$$.

*Nguyễn Đôn (GV THPT Đô Lương 2, Nghệ An)*

*Nhận xét.* Hoan nghênh các bạn Trần Nguyễn Anh Huy và Vũ Đức Duy (TP. Hồ Chí Minh) đã đóng góp lời giải tương tự hai cách trên. — *Như Hoàng (Hà Nội)*

## Bài toán 106 (Đề ra)

Mời các bạn gửi lời giải Bài toán 106 về Tòa soạn trước ngày 31/3/2026.

**Bài toán 106.** Chứng minh rằng trong tam giác $$ABC$$ ta luôn có:

$$\sin\dfrac{A}{2}\cdot\sin\dfrac{B}{2}\cdot\sin\dfrac{C}{2} \le \dfrac{1}{8}.$$

*Phù Du (Ninh Bình)*
