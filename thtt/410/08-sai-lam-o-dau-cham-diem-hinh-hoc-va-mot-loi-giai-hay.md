---
layout: thtt_article
title: "Giải đáp bài «Chấm điểm một bài toán hình học» & «Một lời giải hay?»"
slug: "08-sai-lam-o-dau-cham-diem-hinh-hoc-va-mot-loi-giai-hay"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiền, Lê Văn Quý"
issue: 410
month: "08"
year: 2011
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/410/08-sai-lam-o-dau-cham-diem-hinh-hoc-va-mot-loi-giai-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Giải đáp bài: Chấm điểm một bài toán hình học
*(Đề đăng trên THTT số 408, tháng 6 năm 2011)*

Lời giải của bạn An trên THTT số 408 xét còn thiếu trường hợp: chỉ xét trường hợp hai tâm của hai đường tròn *nằm khác phía nhau* so với đường thẳng $MN$, chưa xét trường hợp hai tâm *nằm về cùng một phía* so với đường thẳng $MN$.

Để lời giải hoàn chỉnh, tương tự phần đầu ta tìm được $IH = \dfrac{3}{2}$; $IA = 5$. Xảy ra hai khả năng:
1. $A$ và $I$ nằm khác phía nhau đối với đường thẳng $MN$. Lúc này PT đường tròn $(C')$ cần tìm là $(x - 5)^2 + (y - 1)^2 = 13$.
2. $A$ và $I$ nằm về cùng một phía đối với đường thẳng $MN$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/08-cham-diem-hinh-hoc.svg' | relative_url }}" alt="Hình vẽ trường hợp A và I nằm cùng phía đối với MN">
  <figcaption>Trường hợp $A$ và $I$ nằm cùng phía so với $MN$</figcaption>
</figure>

Lúc đó $AH = AI + IH = \dfrac{13}{2}$. Suy ra bán kính đường tròn $(C')$ là

$$R' = \sqrt{AH^2 + HM^2} = \sqrt{\left(\frac{13}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2} = \sqrt{43}.$$

Trong khả năng này, PT đường tròn $(C')$ là $(x - 5)^2 + (y - 1)^2 = 43$.

Kết hợp hai khả năng, có hai đường tròn thỏa mãn đề bài: $(x - 5)^2 + (y - 1)^2 = 13$ và $(x - 5)^2 + (y - 1)^2 = 43$.

**Nhận xét.** Các bạn gửi lời bình đều chỉ đúng thiếu sót của bạn An và đa số chấm $5/10$ điểm. Tuyên dương các bạn có đáp án tốt: Nguyễn Đức Nam (Hà Nam), Nguyễn Văn Linh (Ninh Bình), Nguyễn Mậu Thành, Trần Võ Hoàng (Hà Tĩnh), Đỗ Thế Dương (Nam Định), Trần Chí Thiên (Đồng Tháp), Phó Nghĩa Văn (Trà Vinh).

*— Ngọc Hiền*

---

### Một lời giải hay?

Có một bài toán: *Giải phương trình $\sqrt{2x - 1} + x^2 - 3x + 1 = 0$ $(1)$.*

Một cuốn sách đã trình bày lời giải như sau:
- ĐK $x \ge \dfrac{1}{2}$. Phương trình $(1)$ tương đương với $2x - 1 - \sqrt{2x - 1} = x^2 - x$.
- Phương trình có dạng $f(\sqrt{2x - 1}) = f(x)$, trong đó $f(t) = t^2 - t$ với $t \ge \dfrac{1}{2}$ (do $x \ge \dfrac{1}{2}$).
- Ta có $f'(t) = 2t - 1 \ge 0, \; \forall t \in \left[\dfrac{1}{2}; +\infty\right)$. Suy ra $f(t)$ đồng biến trên $\left[\dfrac{1}{2}; +\infty\right)$.
- Do đó $f(\sqrt{2x - 1}) = f(x) \Leftrightarrow \sqrt{2x - 1} = x \Leftrightarrow x = 1$ (thỏa mãn ĐK). Vậy phương trình có nghiệm duy nhất $x = 1$.

Theo bạn thì lời giải trên có thực sự hay không? Lời giải của bạn như thế nào?

*— Lê Văn Quý (GV THPT Bình Sơn, Quảng Ngãi)*
