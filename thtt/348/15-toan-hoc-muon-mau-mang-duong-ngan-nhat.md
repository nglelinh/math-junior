---
layout: thtt_article
title: "Mạng đường ngắn nhất & Giải đáp bài «Hình hoa năm cánh»"
slug: "15-toan-hoc-muon-mau-mang-duong-ngan-nhat"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 348
month: "06"
year: 2006
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/348/15-toan-hoc-muon-mau-mang-duong-ngan-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Mạng đường ngắn nhất

Với ba điểm $A, B, C$ không thẳng hàng, bài toán tìm điểm $M$ sao cho tổng độ dài $MA + MB + MC$ ngắn nhất đã được nhà toán học Ý Torricelli giải vào khoảng năm 1640: nếu $\triangle ABC$ có một góc $\ge 120^\circ$ thì $M$ trùng với đỉnh góc tù đó; nếu cả ba góc đều $< 120^\circ$ thì $M$ là **điểm Torricelli** thỏa mãn $\widehat{AMB} = \widehat{BMC} = \widehat{CMA} = 120^\circ$.

**Dành cho bạn đọc (mở rộng cho tứ giác):**  
1. Cho tứ giác lồi $ABCD$. Xác định vị trí điểm $M$ sao cho $MA + MB + MC + MD$ nhỏ nhất.  
2. Cho hình chữ nhật $ABCD$ ($AB \le AD$). Xác định vị trí hai điểm $M, N$ sao cho tổng độ dài mạng đường $MA + MB + MN + NC + ND$ nhỏ nhất.

---

## Giải đáp bài: Hình hoa năm cánh

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/hoa-nam-canh-h1.svg' | relative_url }}" alt="Hình 1 — Tính diện tích lớn nhất của hình tròn tâm O">
  <figcaption>Hình 1</figcaption>
</figure>

1) Hình tròn lớn tâm $O$ (hình 1) có bán kính $R = OA_1 = \dfrac{A_1H}{\sin 36^\circ} \le \dfrac{r}{\sin 36^\circ}$, nên diện tích là:

$$S = \pi R^2 = \frac{\pi A_1 H^2}{\sin^2 36^\circ} \le \frac{\pi r^2}{\sin^2 36^\circ}.$$

Đẳng thức xảy ra khi và chỉ khi $A_1H = r \iff A_1A_2 = 2r$, tức các dây $A_iA_{i+1}$ đều là đường kính của các đường tròn tâm $O_i$. Khi đó:

$$S_{\max} = \frac{\pi r^2}{\sin^2 36^\circ} \approx 9{,}093\,r^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/hoa-nam-canh-h2.svg' | relative_url }}" alt="Hình 2 — Tính tỉ số diện tích phần cánh hoa và hình tròn lớn">
  <figcaption>Hình 2</figcaption>
</figure>

2) Kí hiệu $S_\Delta$ là diện tích tam giác, $S_q$ là diện tích hình quạt. Từ hình 2 ta tính được:

$$S_{\Delta(OA_1O_2)} = \frac{A_1O_2}{2}\cdot OK = \frac{r^2\tan 72^\circ}{4}, \qquad S_{q(OA_1O_2)} = \frac{\pi\cdot OA_1^2}{10} = \frac{\pi r^2}{40\cos^2 72^\circ}, \qquad S_{q(O_2A_1C)} = \frac{108^\circ\cdot\pi r^2}{360^\circ} = \frac{3\pi r^2}{10}.$$

Do đó tỉ số cần tìm là:

$$\frac{S_c}{S} = \frac{10\bigl(S_{\Delta(OA_1O_2)} + S_{q(O_2A_1C)} - S_{q(OA_1O_2)}\bigr)}{10 S_{q(OA_1O_2)}} = 12\cos^2 72^\circ + \frac{10\cos 72^\circ\sin 72^\circ}{\pi} - 1 \approx 1{,}081.$$

Bạn *Trịnh Văn Nam* (11A1, THPT chuyên Phan Bội Châu, Vinh, Nghệ An) có lời giải tốt, được nhận tặng phẩm.
