---
layout: thtt_article
title: "Sai lầm ở đâu?: Kết quả «Bao nhiêu cách chọn» — Cách giải hay?"
slug: "16-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Thế Sơn"
issue: 322
month: "04"
year: 2004
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/322/16-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Kết quả: BAO NHIÊU CÁCH CHỌN *(THTT số 319, tháng 1 năm 2004)*

Rõ ràng số cách chọn của thí sinh đó không đúng, bởi vì trong số 6930 cách chọn 5 học sinh (HS) (có cả nam và nữ) có những cách chọn trùng nhau. Gọi 7 HS nam là $N_1, N_2, \dots, N_7$ còn 6 HS nữ là $n_1, n_2, \dots, n_6$. Chẳng hạn, giữa hai lần chọn của thí sinh ấy ta nối bằng nét gạch ngang thì những cách chọn sau được xem là trùng nhau:

1. $(N_2, n_1 - N_1, N_3, n_2)$; $(N_3, n_1 - N_1, N_2, n_2)$;
2. $(N_2, n_2 - N_1, N_3, n_1)$; $(N_3, n_2 - N_1, N_2, n_1)$.

Tương tự cho các trường hợp khác (lưu ý rằng số cách chọn trùng nhau như thế cũng không bằng nhau). Có thể giải lại bài toán đã cho theo một trong hai cách sau:

- **Cách 1.** Xét 4 trường hợp nhóm 5 HS có số nam, nữ lần lượt là $(4, 1)$, $(1, 4)$, $(3, 2)$, $(2, 3)$. Số cách chọn là:
  $$C_7^4 \cdot C_6^1 + C_7^1 \cdot C_6^4 + C_7^3 \cdot C_6^2 + C_7^2 \cdot C_6^3 = 1260\text{ (cách)}.$$
- **Cách 2.** Số cách chọn 5 HS bất kì từ nhóm 13 HS là $C_{13}^5$. Số cách chọn 5 HS toàn nam là $C_7^5$, số cách chọn 5 HS toàn nữ là $C_6^5$. Vậy số cách chọn 5 HS theo yêu cầu đề bài là:
  $$C_{13}^5 - (C_7^5 + C_6^5) = 1260\text{ (cách)}.$$

*Các bạn có lời phân tích sai lầm tốt, giải lại đúng bài toán, gửi bài sớm về TS là:* Nguyễn Trọng Đại (Lạng Sơn), Vũ Thành Long (Hòa Bình), Đinh Thị Minh Nguyệt và Nguyễn Quyết (Nghệ An). — *NGỌC HIỂN*

### CÁCH GIẢI HAY?

**Bài toán:** *Tìm giá trị nhỏ nhất của hàm số*
$$f(x) = \sqrt{x^2 - x + 1} + \sqrt{x^2 - \sqrt{3}\,x + 1},\qquad x \in \mathbb{R}$$
với một lời giải được đề xuất như sau:

Đưa hàm số trên về dạng:
$$f(x) = \sqrt{\left(x - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x - \frac{\sqrt{3}}{2}\right)^2 + \left(\frac{1}{2}\right)^2}.$$

Trong hệ trục tọa độ $Oxy$, xét các điểm $A\left(\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right)$, $B\left(\dfrac{\sqrt{3}}{2}, \dfrac{1}{2}\right)$ và $C(x, 0)$. Khi đó $f(x) = CA + CB$. Vì $CA + CB \ge AB$, trong đó
$$AB = \sqrt{\left(\frac{\sqrt{3}}{2} - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2} - \frac{1}{2}\right)^2} = \frac{\sqrt{2}(\sqrt{3} - 1)}{2}.$$
Suy ra $\min f(x) = \dfrac{\sqrt{2}(\sqrt{3} - 1)}{2}$.

Bài toán này giải bằng đại số rất khó khăn, nhưng giải bằng phương pháp hình học rất hay, có phải không các bạn?

*NGUYỄN THẾ SƠN (GV THPT Hàn Thuyên, Bắc Ninh)*
