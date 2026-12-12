---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Bài toán cực trị!» & Thêm dấu hiệu nhận biết hình bình hành!"
slug: 16-sai-lam-o-dau-them-dau-hieu-nhan-biet-hinh-binh-hanh
section: "Sai lầm ở đâu?"
author: "Kihivi; Nguyễn Thanh Hồng (GV THPT chuyên ĐHSP Hà Nội)"
issue: 483
month: "09"
year: 2017
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/483/16-sai-lam-o-dau-them-dau-hieu-nhan-biet-hinh-binh-hanh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Bài toán cực trị! *(Đề đăng THTT số 479, tháng 5/2017)*

### 1. Phân tích sai lầm
- Với $A(1; 1; 0), B(1; 1; 2)$ thì $HA + HB = 1 + 3 \ge 2 = AB$, nên đẳng thức $HA + HB = AB$ không xảy ra. Đẳng thức chỉ xảy ra khi $H$ thuộc đoạn $AB$ (tức $\overrightarrow{HA}, \overrightarrow{HB}$ ngược hướng), trong khi ở bài toán này nếu cùng phương thì $\overrightarrow{HB} = 3\overrightarrow{HA}$ (cùng hướng).
- Hơn nữa, $A \in \Delta_1, B \in \Delta_2$ đều thay đổi nên độ dài $AB$ không phải hằng số; do đó ngay cả khi đẳng thức xảy ra cũng chưa thể kết luận $HA + HB$ đạt GTNN.

### 2. Lời giải đúng
- **Cách 1.** Tham số hóa $A(1+a; 1+2a; 0) \in \Delta_1$ và $B(-3-2b; -1-b; 2) \in \Delta_2$. Khi đó:
  $$HA + HB = \sqrt{5a^2 + 1} + \sqrt{5(b+2)^2 + 9} \ge 1 + 3 = 4.$$
  Đẳng thức xảy ra khi $a = 0, b = -2$, tức $A(1; 1; 0)$ và $B(1; 1; 2)$. Vậy $\min(HA + HB) = 4$.
- **Cách 2.** Tìm hình chiếu vuông góc $H_1, H_2$ của $H$ trên $\Delta_1, \Delta_2$ với $\vec{u}_1 = (1; 2; 0), \vec{u}_2 = (-2; -1; 0)$: giải $\overrightarrow{HH_1}\cdot\vec{u}_1 = 0$ và $\overrightarrow{HH_2}\cdot\vec{u}_2 = 0$ cho $a = 0, b = -2$, suy ra $H_1(1; 1; 0), H_2(1; 1; 2)$ và $HA + HB \ge HH_1 + HH_2 = 4$.

*(Kihivi — Chỉ có bạn Nguyễn Trung Kiên, 11 Toán 1, THPT chuyên Quốc học Huế phát hiện đúng sai lầm và giải đúng.)*

## Thêm dấu hiệu nhận biết hình bình hành!

**Bài toán.** Cho tứ giác $ABCD$ có $AB = CD$ và $\widehat{BAD} = \widehat{BCD}$. Chứng minh rằng $ABCD$ là hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-39-hinh-binh-hanh.svg' | relative_url }}" alt="Hình vẽ tứ giác ABCD với BH vuông góc AD và DK vuông góc BC">
  <figcaption>Hình vẽ minh họa bài toán "Thêm dấu hiệu nhận biết hình bình hành"</figcaption>
</figure>

**Lời giải đề xuất.** Hạ $BH \perp AD$ tại $H$, $DK \perp BC$ tại $K$. Vì $\widehat{BAD} = \widehat{BCD}$ nên $H, K$ cùng thuộc các đoạn $AD, BC$ hoặc cùng thuộc các tia đối của $AD, CB$. Ta có $\triangle ABH = \triangle CDK$ (cạnh huyền – góc nhọn) $\Rightarrow DK = BH$ và $CK = AH$. Suy ra $\triangle BHD = \triangle DKB$ (cạnh huyền – cạnh góc vuông) $\Rightarrow BK = DH \Rightarrow BC = AD$. Vậy $ABCD$ có hai cặp cạnh đối bằng nhau nên là hình bình hành.

**Theo các bạn, lời giải trên đúng hay sai? Tại sao?**
*(Nguyễn Thanh Hồng, GV THPT chuyên ĐHSP Hà Nội)*
