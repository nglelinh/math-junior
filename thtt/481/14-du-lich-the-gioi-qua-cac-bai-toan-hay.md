---
layout: thtt_article
title: "Du lịch Thế giới qua các Bài toán hay"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch Thế giới qua các Bài toán hay"
author: "Vũ Đình Hòa (GV Khoa CNTT, ĐHSP Hà Nội)"
issue: 481
month: "07"
year: 2017
magazine_pages: "45–46"
pages: [47, 48]
lang: vi
permalink: /thtt/481/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch Thế giới qua các Bài toán hay">
</figure>

*Bắt đầu từ số 481 (tháng 7/2017), Tạp chí TH&TT mở chuyên mục mới giới thiệu các bài toán hay từ kì thi HSG và Olympic các nước kèm bài tập đề nghị.*

## Bài 1 (CHLB Đức, 2005 — Vòng 1 HSG Quốc gia, bài 1)

Số nguyên $a$ có tính chất là $3a$ biểu diễn được dưới dạng $x^2 + 2y^2$ ($x, y \in \mathbb{Z}$). Chứng minh $a$ cũng biểu diễn được dưới dạng $m^2 + 2n^2$ ($m, n \in \mathbb{Z}$).

**Lời giải.** Vì $3 \mid (x^2 + 2y^2)$ nên $x^2 \equiv y^2 \pmod 3$, tức $x \equiv y \pmod 3$ hoặc $x + y \equiv 0 \pmod 3$.
- Nếu $x \equiv y \pmod 3$: đặt $m = \dfrac{x + 2y}{3} \in \mathbb{Z}$, $n = \dfrac{x - y}{3} \in \mathbb{Z}$. Khi đó
$$m^2 + 2n^2 = \frac{(x + 2y)^2 + 2(x - y)^2}{9} = \frac{3x^2 + 6y^2}{9} = a.$$
- Nếu $x + y \equiv 0 \pmod 3$: đặt $m = \dfrac{x - 2y}{3} \in \mathbb{Z}$, $n = \dfrac{x + y}{3} \in \mathbb{Z}$. Khi đó
$$m^2 + 2n^2 = \frac{(x - 2y)^2 + 2(x + y)^2}{9} = \frac{3x^2 + 6y^2}{9} = a.$$

## Bài 2 (CHLB Áo, 2012 — Vòng thi tỉnh, bài 4)

Trong tam giác $ABC$, $H_a, H_b, H_c$ là chân các đường cao từ $A, B, C$. Trong những tam giác $ABC$ nào thì hai trong ba đoạn thẳng $H_a H_b$, $H_b H_c$, $H_c H_a$ bằng nhau?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-19-du-lich-bai-2.svg' | relative_url }}" alt="Tam giác nhọn và tam giác tù với chân các đường cao Ha, Hb, Hc">
  <figcaption>Hai trường hợp tam giác nhọn và tam giác tù trong Bài 2 (Áo, 2012)</figcaption>
</figure>

**Lời giải.**
- Nếu $\triangle ABC$ vuông (chẳng hạn tại $A$) thì $H_b \equiv H_c \equiv A$, nên $H_a H_b = H_a H_c$: mọi tam giác vuông đều thỏa mãn.
- Nếu $\triangle ABC$ nhọn và $H_a H_b = H_a H_c$: gọi $M$ là trung điểm $BC$, ta có $MH_b = MH_c = \dfrac{1}{2}BC$, nên cả $M$ và $H_a$ đều thuộc trung trực $H_b H_c$, suy ra $H_a \equiv M$, tức $\triangle ABC$ cân tại $A$.
- Nếu $\triangle ABC$ tù tại $A$:
  + Nếu $H_a H_b = H_a H_c$, tương tự trên $\triangle ABC$ cân tại $A$.
  + Nếu $H_a H_b = H_b H_c$: cả $H_b$ và trung điểm $AC$ đều nằm trên trung trực $H_a H_c$, nên $AC$ là trung trực $H_a H_c$, suy ra $\widehat{ACB} = \widehat{ACH_c}$, hay $\widehat{CAB} = \widehat{ACB} + 90^\circ$. Đảo lại, nếu $\widehat{CAB} = \widehat{ACB} + 90^\circ$ thì $\triangle AH_a C = \triangle AH_c C \Rightarrow H_a H_b = H_b H_c$.

**Kết luận:** Tất cả các tam giác thỏa mãn là tam giác vuông, tam giác cân, hoặc tam giác có hai góc hơn kém nhau $90^\circ$.

## Bài tập đề nghị

- **Bài 3.** Giải hệ bất phương trình
$$\begin{cases} \sin x + \cos y \ge \sqrt{2} \\ \sin y + \cos z \ge \sqrt{2} \\ \sin z + \cos x \ge \sqrt{2}. \end{cases}$$
- **Bài 4.** Cho biết $\sqrt{x} - \dfrac{1}{y} = \sqrt{y} - \dfrac{1}{z} = \sqrt{z} - \dfrac{1}{x}$. Chứng minh rằng $x = y = z$.
