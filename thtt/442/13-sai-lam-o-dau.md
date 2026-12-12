---
layout: thtt_article
title: "Giải đáp «Nghiệm ngoại lai xuất hiện do đâu?» & «Lời giải đã hoàn chỉnh chưa?»"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiên, Trần Minh Hiền"
issue: 442
month: "04"
year: 2014
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/442/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## 1. Giải đáp bài «Nghiệm ngoại lai xuất hiện do đâu?» (đề đăng số 438)

**Nhắc lại bài toán.** Giải phương trình
$$\sqrt{4x^2 + 5x + 1} - 2\sqrt{x^2 - x + 1} = 9x - 3.$$

Trong lời giải đặt ẩn phụ $a = \sqrt{4x^2 + 5x + 1} \ge 0$ và $b = 2\sqrt{x^2 - x + 1} > 0$, ta có:
$$a^2 - b^2 = (4x^2 + 5x + 1) - 4(x^2 - x + 1) = 9x - 3.$$
Khi đó phương trình trở thành:
$$a - b = a^2 - b^2 \iff (a - b)(a + b - 1) = 0.$$
Từ đây phát sinh hai trường hợp:
- **Trường hợp 1:** $a - b = 0 \iff 9x - 3 = 0 \iff x = \frac{1}{3}$ (thử lại thỏa mãn phương trình ban đầu).
- **Trường hợp 2:** $a + b - 1 = 0 \iff a + b = 1$. Nếu tiếp tục giải mà bỏ qua đánh giá điều kiện của $b$ sẽ dẫn đến giá trị ngoại lai $x = \frac{56}{65}$.

**Phân tích sai lầm.** Sai lầm nằm ở chỗ không kiểm tra miền giá trị của $b$. Với mọi $x \in \mathbb{R}$, ta có:
$$b = 2\sqrt{x^2 - x + 1} = 2\sqrt{\left(x - \frac{1}{2}\right)^2 + \frac{3}{4}} \ge 2\sqrt{\frac{3}{4}} = \sqrt{3}.$$
Vì $a \ge 0$ nên $a + b \ge \sqrt{3} > 1$, suy ra $a + b - 1 > 0$ với mọi $x$ thuộc tập xác định. Do đó phương trình $a + b - 1 = 0$ **vô nghiệm**, không thể xuất hiện nghiệm $x = \frac{56}{65}$.

Vậy phương trình đã cho có nghiệm duy nhất là $x = \frac{1}{3}$. *(Ngọc Hiên)*

---

## 2. Lời giải đã hoàn chỉnh chưa?

**Bài toán.** Cho hình bình hành $ABCD$ có giao điểm hai đường chéo là $O$. Trên đường chéo $BD$ lấy hai điểm $E, F$ khác $O$ sao cho $BE = DF$. Chứng minh rằng $AF \parallel CE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-13-hinh-binh-hanh.svg' | relative_url }}" alt="Hình bình hành ABCD với E, F trên đường chéo BD">
  <figcaption>Hình minh họa bài «Lời giải đã hoàn chỉnh chưa?»</figcaption>
</figure>

**Lời giải của một học sinh.** Vì $ABCD$ là hình bình hành có $O$ là giao điểm hai đường chéo nên $OA = OC$ và $OB = OD$. Ta có:
$$OF = OD - DF, \qquad OE = OB - BE.$$
Do $OB = OD$ và $BE = DF$ nên $OE = OF$. Tứ giác $AECF$ có hai đường chéo $AC$ và $EF$ cắt nhau tại trung điểm $O$ của mỗi đường nên $AECF$ là hình bình hành. Suy ra $AF \parallel CE$.

**Câu hỏi dành cho bạn đọc:** Lời giải trên đã đầy đủ và chặt chẽ hay chưa? Nếu chưa, hãy chỉ rõ điểm thiếu sót (lưu ý vị trí tương đối có thể xảy ra của hai điểm $E, F$ trên đoạn thẳng $BD$ đối với tâm $O$) và hoàn thiện lời giải. *(Trần Minh Hiền — GV THPT chuyên Quang Trung, Bình Phước)*
