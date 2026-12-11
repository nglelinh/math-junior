---
layout: thtt_article
title: "Chứng minh tiên đề Ơclit của Legendre"
slug: "08-chung-minh-tien-de-oclit-cua-legendre"
section: "Bạn có biết"
author: "Nguyễn Cảnh Toàn"
issue: 248
month: "02"
year: 1998
magazine_pages: "21, 2"
pages: "21, 2"
lang: vi
permalink: /thtt/248/08-chung-minh-tien-de-oclit-cua-legendre/
---

Trải qua trên 2000 năm, loài người đã không mệt mỏi tìm cách chứng minh tiên đề Ơclit, nhưng đều sa vào vòng luẩn quẩn. Một trong những nỗ lực nổi tiếng nhất là chứng minh của nhà toán học Pháp Legendre (1752–1833), dựa trên mệnh đề tương đương với tiên đề Ơclit: *"Tổng các góc của một tam giác bằng $180^\circ$"*.

## 1. Tổng các góc của một tam giác không thể lớn hơn $180^\circ$

**Chứng minh.** Cho tam giác $ABC$ (Hình 1) và giả sử $\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ + p$ với $p > 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-08-hinh-1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC và điểm A' đối xứng với A qua trung điểm O của BC">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $O$ là trung điểm của $BC$ và kéo dài đoạn $AO$ một đoạn $OA' = OA$. Ta được hai tam giác bằng nhau $\triangle AA'B$ và $\triangle AA'C$ (cùng như $\triangle ABC = \triangle A'CB$), từ đó tam giác $AA'C$ có tổng các góc bằng $\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ + p$. Vì $\widehat{A}_1 + \widehat{A}_2 = \widehat{A}$ nên trong hai góc $\widehat{A}_1$ và $\widehat{A}_2$, ắt phải có một góc nhỏ hơn hoặc bằng $\dfrac{\widehat{A}}{2}$, ví dụ $\widehat{A}_2 \le \dfrac{\widehat{A}}{2}$ trên Hình 1.

Như vậy từ tam giác $ABC$, ta đã dựng nên được một tam giác cũng có tổng số góc bằng $180^\circ + p$ nhưng có một góc $\le \dfrac{\widehat{A}}{2}$. Lặp lại cách dựng đó $n$ lần, ta thu được một tam giác có tổng các góc bằng $180^\circ + p$ và có một góc $\le \dfrac{\widehat{A}}{2^n}$.

Chọn $n$ đủ lớn để $\dfrac{\widehat{A}}{2^n} < p$. Khi đó ở tam giác cuối cùng này, có một góc nhỏ hơn $p$ nên hai góc còn lại có tổng lớn hơn $180^\circ$, trái với định lí (không phụ thuộc tiên đề Ơclit) khẳng định tổng hai góc của một tam giác không thể vượt quá $180^\circ$ (có thể thấy ngay trên Hình 1: $\widehat{B} + \widehat{C} = \widehat{ACA'} < 180^\circ$ vì $A$ và $A'$ ở hai phía khác nhau của đường thẳng $BC$).

## 2. Tổng các góc của một tam giác không thể nhỏ hơn $180^\circ$

Bây giờ giả sử $\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ - p$ với $p > 0$. Ta lấy lại Hình 1 và qua $A'$ dựng một đường thẳng cắt hai cạnh của góc $\widehat{BAC}$ theo thứ tự ở $B'$ và $C'$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-08-hinh-2.svg' | relative_url }}" alt="Hình 2: Đường thẳng qua A' cắt hai cạnh góc BAC tại B' và C'">
  <figcaption>Hình 2</figcaption>
</figure>

Tam giác $BCA'$, vì bằng tam giác $ABC$, nên cũng có tổng các góc bằng $180^\circ - p$. Giả sử tổng các góc của tam giác $BB'A'$ bằng $180^\circ - q$ ($q > 0$) và của tam giác $CC'A'$ bằng $180^\circ - r$ ($r > 0$). Cộng tổng các góc của bốn tam giác $ABC, BCA', BB'A', CC'A'$ rồi trừ đi chín góc ở $B, C, A'$ (mỗi nơi gồm ba góc có tổng là một góc bẹt), ta được tổng các góc của tam giác $AB'C'$ là:
$$(180^\circ - p) + (180^\circ - p) + (180^\circ - q) + (180^\circ - r) - 3 \times 180^\circ = 180^\circ - 2p - q - r < 180^\circ - 2p.$$

Như vậy từ tam giác $ABC$ có tổng các góc bằng $180^\circ - p$, ta đã dựng được tam giác $AB'C'$ có tổng các góc $< 180^\circ - 2p$. Tiếp tục tương tự $n$ lần sẽ thu được tam giác có tổng các góc nhỏ hơn $180^\circ - 2^n p$. Với $n$ đủ lớn, tổng các góc sẽ âm — điều vô lí!

## Chỗ ẩn giấu trong chứng minh của Legendre

Cái sai của Legendre nằm ở đâu? Tất cả lập luận đều chặt chẽ, trừ chỗ ông nghiễm nhiên công nhận rằng: *qua một điểm nằm trong một góc nhọn, bao giờ cũng dựng được một đường thẳng không qua đỉnh góc mà cắt cả hai cạnh của góc.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-08-hinh-3.svg' | relative_url }}" alt="Hình 3: Đường thẳng D song song với Ox và Oy trong mặt phẳng Lôbasepki">
  <figcaption>Hình 3</figcaption>
</figure>

Thực chất mệnh đề tưởng như hiển nhiên này lại tương đương với chính tiên đề Ơclit! Trong hình học Lôbasepki, với một góc nhọn $xOy$ dù nhỏ đến đâu, bao giờ cũng tồn tại một đường thẳng $D$ song song với $Ox$ về phía này và song song với $Oy$ về phía kia (Hình 3). Đường thẳng $D$ chia miền trong góc $xOy$ thành hai phần, mà phần không chứa đỉnh $O$ gồm toàn những điểm không có đường thẳng nào (không qua $O$) cắt cả hai tia $Ox$ và $Oy$.

Sự "không thành công" của Legendre lại có giá trị vô cùng to lớn, mở đường cho sự ra đời của hình học phi Ơclit (hình học Lôbasepki) — cánh én báo hiệu mùa xuân của toán học hiện đại.
