---
layout: thtt_article
title: "Cho điểm lời giải bài toán tìm giới hạn & Giải đáp bài: Đã đúng chưa?"
slug: "13-sai-lam-o-dau-cho-diem-loi-giai-tim-gioi-han"
section: "Sai lầm ở đâu?"
author: "Thân Văn Dự (GV THPT Sơn Động số 3, Bắc Giang), Ngọc Hiển"
issue: 405
month: "03"
year: 2011
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/405/13-sai-lam-o-dau-cho-diem-loi-giai-tim-gioi-han/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/photos/header-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Cho điểm lời giải bài toán tìm giới hạn

*Thân Văn Dự (GV THPT Sơn Động số 3, Bắc Giang)*

Trong giờ bài tập toán, thầy giáo gọi bạn Khanh lên bảng giải một bài tập về tìm giới hạn:

$$\text{Tìm } \lim \frac{1 + 2 + 3 + \dots + n}{n^2 + 1}.$$

Bạn Khanh đã trình bày lời giải đó như sau:

$$\text{Ta có } \lim \frac{1 + 2 + 3 + \dots + n}{n^2 + 1} = \lim \frac{\dfrac{1}{n^2} + \dfrac{2}{n^2} + \dfrac{3}{n^2} + \dots + \dfrac{n}{n^2}}{1 + \dfrac{1}{n^2}} = \frac{\lim \dfrac{1}{n^2} + \lim \dfrac{2}{n^2} + \lim \dfrac{3}{n^2} + \dots + \lim \dfrac{n}{n^2}}{\lim \left(1 + \dfrac{1}{n^2}\right)} = 0.$$

Theo em, thầy giáo sẽ cho bạn Khanh mấy điểm? Lời giải của bạn như thế nào?

---

### Giải đáp bài: Đã đúng chưa?

*(Đề đăng trên THTT số 398, tháng 8 năm 2010 — Ngọc Hiển)*

- Lời giải của bạn học sinh đó phạm sai lầm ở bước biến đổi sau:

$$\big(\overrightarrow{AD} - \overrightarrow{BC}\big)\big(\overrightarrow{AB} - \overrightarrow{DC}\big) = 0 \Leftrightarrow \left[\begin{aligned} &\overrightarrow{AD} - \overrightarrow{BC} = 0 && (1) \\ &\overrightarrow{AB} - \overrightarrow{DC} = 0 && (2) \end{aligned}\right.$$

Lưu ý rằng vế trái của $(1)$ và $(2)$ là hiệu hai vectơ nên vế phải của chúng cũng phải là một vectơ. Tuy nhiên, nếu sửa $\overrightarrow{AD} - \overrightarrow{BC} = \vec{0}$ hoặc $\overrightarrow{AB} - \overrightarrow{DC} = \vec{0}$ thì điều này cũng không thể suy ra từ $\big(\overrightarrow{AD} - \overrightarrow{BC}\big)\big(\overrightarrow{AB} - \overrightarrow{DC}\big) = 0$ được. Vì theo định nghĩa thì $\overrightarrow{MN} \cdot \overrightarrow{PQ} = 0 \Leftrightarrow \overrightarrow{MN}$ và $\overrightarrow{PQ}$ có phương vuông góc với nhau.

- **Bài giải được điều chỉnh lại như sau:**

Ta có

$$\big(\overrightarrow{AD} - \overrightarrow{BC}\big)\big(\overrightarrow{AB} - \overrightarrow{DC}\big) = 0 \Leftrightarrow \Big(\big(\overrightarrow{AB} + \overrightarrow{BD}\big) - \big(\overrightarrow{BD} + \overrightarrow{DC}\big)\Big)\big(\overrightarrow{AB} - \overrightarrow{DC}\big) = 0$$

$$\Leftrightarrow \big(\overrightarrow{AB} - \overrightarrow{DC}\big)^2 = 0 \Leftrightarrow \overrightarrow{AB} = \overrightarrow{DC},$$

hay tứ giác $ABCD$ là hình bình hành.

*Các bạn có đáp án tốt hơn cả:* Nguyễn Đức Nam (Hà Nam), Đinh Thị Nho (Thái Bình), Nguyễn Hồng Sơn (Quảng Nam), Trần Hoàng Nhật Linh (Đồng Nai), Khổng Hữu Hiệp (Bến Tre).
