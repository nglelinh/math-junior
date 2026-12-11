---
layout: thtt_article
title: "Giải đáp bài «Cho điểm lời giải bài toán tìm giới hạn» & «Chấm điểm một bài toán hình học»"
slug: "08-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Tiên Tiến (GV THPT Gia Viễn B, Ninh Bình)"
issue: 408
month: "06"
year: 2011
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/408/08-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/photos/header-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Cho điểm lời giải bài toán tìm giới hạn

*(Đề đăng trên THTT số 405, tháng 3 năm 2011 — Ngọc Hiển)*

Bạn Khanh bị cho điểm $0$ vì đã mắc sai lầm ở bước tách giới hạn của một tổng có số số hạng tăng theo $n$:

$$\lim\left(\frac{1}{n^2} + \frac{2}{n^2} + \dots + \frac{n}{n^2}\right) = \lim\frac{1}{n^2} + \lim\frac{2}{n^2} + \dots + \lim\frac{n}{n^2} \quad (!)$$

Định lí "giới hạn của tổng bằng tổng các giới hạn" chỉ áp dụng cho **tổng hữu hạn cố định** các dãy số.

**Lời giải đúng:**

$$\lim\frac{1 + 2 + \dots + n}{n^2 + 1} = \lim\frac{n(n + 1)}{2(n^2 + 1)} = \lim\frac{1 + \dfrac{1}{n}}{2 + \dfrac{2}{n^2}} = \frac{1}{2}. \quad \blacksquare$$

*Tuyên dương các bạn có lời giải tốt:* Vũ Huy Hoàng (Thái Bình), Nguyễn Văn Hoàng (Nghệ An), Dương Khánh Ly (Thanh Hóa), Võ Văn Tiên (Quảng Ngãi), Nguyễn Khánh Duy (Đồng Tháp), Đường Ngọc Lan (Hậu Giang).

## Chấm điểm một bài toán hình học

*(Nguyễn Tiên Tiến — GV THPT Gia Viễn B, Ninh Bình)*

Trong giờ luyện tập, thầy giáo gọi An lên bảng giải bài toán: *Trên mặt phẳng cho điểm $A(5; 1)$ và đường tròn $(C): x^2 + y^2 - 2x + 4y + 2 = 0$. Viết phương trình đường tròn $(C')$ tâm $A$ cắt $(C)$ tại $M, N$ sao cho $MN = \sqrt{3}$.*

Bạn An trình bày như sau:

Đường tròn $(C)$ có tâm $I(1; -2)$, bán kính $R = \sqrt{3}$. Gọi $H = MN \cap IA$ thì $IH \perp MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/08-hai-duong-tron.svg' | relative_url }}" alt="Hình vẽ hai đường tròn tâm I và A cắt nhau tại M, N">
</figure>

Tam giác $IMN$ đều nên $IH = \dfrac{\sqrt{3}}{2}\cdot\sqrt{3} = \dfrac{3}{2}$. Vì $IA = 5$ nên $HA = 5 - \dfrac{3}{2} = \dfrac{7}{2}$.

Tam giác $MHA$ vuông tại $H$ nên bán kính của $(C')$ là

$$R' = MA = \sqrt{MH^2 + HA^2} = \sqrt{\left(\frac{\sqrt{3}}{2}\right)^2 + \left(\frac{7}{2}\right)^2} = \sqrt{13}.$$

Vậy PT đường tròn $(C')$ là $(x - 5)^2 + (y - 1)^2 = 13$.

*Bạn thấy lời giải trên thế nào? Bạn cho bạn An bao nhiêu điểm?*
