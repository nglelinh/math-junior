---
layout: thtt_article
title: "Về một bài toán thi vô địch Tây Ban Nha"
slug: "01-ve-mot-bai-toan-thi-vo-dich-tay-ban-nha"
section: "Dành cho các bạn Trung học cơ sở"
author: "Tạ Toàn (TP Hồ Chí Minh)"
issue: 255
month: "09"
year: 1998
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/255/01-ve-mot-bai-toan-thi-vo-dich-tay-ban-nha/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong kì thi vô địch toán Tây Ban Nha năm 1990 có bài toán sau:

> Cho tam giác $ABC$. Gọi $AM$ và $AD$ lần lượt là các đường trung tuyến và phân giác trong của góc $A$. Đường thẳng đối xứng với $AM$ qua phân giác $AD$ cắt $BC$ tại $N$. Chứng minh rằng:
> $$\frac{BN}{CN} = \frac{AB^2}{AC^2}.$$

Bài viết *"Định lí hàm số sin, định lí hàm số cos và ứng dụng"* (Trần Nam Dũng, THTT số 5 (251)/1998) đã cho lời giải bằng cách áp dụng định lí hàm số sin, một kiến thức ở PTTH. Có thể giải cách khác cho học sinh lớp 8 như sau:

Từ giả thiết, suy ra $\angle BAM = \angle CAN$, $\angle BAN = \angle CAM$. Vẽ $NK \perp AC$, $MH \perp AB$ ($K \in AC, H \in AB$). $\triangle HAM \sim \triangle KAN \Rightarrow \dfrac{AM}{AN} = \dfrac{MH}{NK}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Tam giác ABC với đường trung tuyến AM, phân giác AD, tia đối xứng AN và các đường vuông góc MH, NK">
  <figcaption>Hình 1: Chứng minh đẳng thức $\dfrac{BN}{CN} = \dfrac{AB^2}{AC^2}$ bằng tỉ số diện tích</figcaption>
</figure>

Do đó:
$$\frac{S(ABM)}{S(ACN)} = \frac{BM}{CN} = \frac{MH \cdot AB}{NK \cdot AC} = \frac{AM \cdot AB}{AN \cdot AC}.$$

Vậy:
$$\frac{BM}{CN} = \frac{AM \cdot AB}{AN \cdot AC} \quad (1)$$

Tương tự:
$$\frac{BN}{CM} = \frac{AN \cdot AB}{AM \cdot AC} \quad (2)$$

Từ (1) và (2), ta có:
$$\frac{BM}{CM} \cdot \frac{BN}{CN} = \frac{AB^2}{AC^2}$$
mà $BM = CM$ nên $\dfrac{BN}{CN} = \dfrac{AB^2}{AC^2}$.

Lời giải này giúp ta giải được bài toán tổng quát hơn sau:

> Cho tam giác $ABC$ có đường phân giác trong $AD$. Ở miền trong góc $BAD$ và góc $CAD$ dựng lần lượt hai tia $AM, AN$ sao cho $\angle MAD = \angle NAD$ ($M$ thuộc đoạn $BD$, $N$ thuộc đoạn $CD$). Chứng minh rằng:
> $$\frac{BM}{CM} \cdot \frac{BN}{CN} = \frac{AB^2}{AC^2}.$$
> *(Đề thi chọn học sinh giỏi toán 9, TP Hồ Chí Minh năm 1997).*

Rõ ràng là không có gì thay đổi khi $M, N$ thuộc đường thẳng $BC$, và đây chính là **định lí Steiner** (xem *Hình học của tam giác* của Nguyễn Văn Ban và Hoàng Chúng, NXB Giáo dục 1996).

Một câu hỏi được đặt ra là: liệu có *"bài toán đảo"* chăng? Ta tìm câu trả lời.

Gọi $M'$ là điểm trên đường thẳng $BC$ sao cho $\angle M'AD = \angle NAD$, $M' \ne N$. Từ bài toán trên, ta có:
$$\frac{BM'}{CM'} \cdot \frac{BN}{CN} = \frac{AB^2}{AC^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Tam giác ABC với các điểm M, M', D, N trên cạnh BC để chứng minh bài toán đảo">
  <figcaption>Hình 2: Chứng minh bài toán đảo của định lí Steiner</figcaption>
</figure>

Mà $\dfrac{BM}{CM} \cdot \dfrac{BN}{CN} = \dfrac{AB^2}{AC^2}$.

Suy ra:
$$\frac{BM'}{CM'} = \frac{BM}{CM} \Rightarrow \frac{BM'}{BM' + CM'} = \frac{BM}{BM + CM}$$
hay $\dfrac{BM'}{BC} = \dfrac{BM}{BC} \Rightarrow BM' = BM \Rightarrow M' \equiv M \Rightarrow \angle MAD = \angle NAD$.

Như vậy ta đã giải được bài toán:

> Cho tam giác $ABC$; $AD$ là phân giác trong của góc $A$; $M$ và $N$ thuộc đường thẳng $BC$. Chứng minh rằng:
> $$\angle MAD = \angle NAD \Leftrightarrow \frac{BM}{CM} \cdot \frac{BN}{CN} = \frac{AB^2}{AC^2}.$$

### Đặc biệt

1. $\angle MAD = \angle NAD = 0^\circ \Leftrightarrow M \equiv N \equiv D \Leftrightarrow \dfrac{BD^2}{CD^2} = \dfrac{AB^2}{AC^2} \Leftrightarrow \dfrac{BD}{CD} = \dfrac{AB}{AC}$ *(tính chất đường phân giác trong của tam giác)*.
2. $AD'$ là phân giác ngoài của tam giác $ABC$: $\angle MAD = \angle NAD = 90^\circ \Leftrightarrow M \equiv N \equiv D' \Leftrightarrow \dfrac{BD'^2}{CD'^2} = \dfrac{AB^2}{AC^2} \Leftrightarrow \dfrac{BD'}{CD'} = \dfrac{AB}{AC}$ *(tính chất đường phân giác ngoài của tam giác)*.
