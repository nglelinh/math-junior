---
layout: thtt_article
title: "Về một bài toán hình học phẳng"
slug: "09-ve-mot-bai-toan-hinh-hoc-phang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Thanh Thiên"
issue: 200
month: "2"
year: 1994
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/200/09-ve-mot-bai-toan-hinh-hoc-phang/
---

Dưới đây là một bài toán thi vô địch Liên Xô (cũ), cách đây khoảng hơn 10 năm:

> *"Cho tam giác $ABC$. Trên ba cạnh của tam giác $ABC$, về phía ngoài tam giác ta dựng ba hình vuông. Xác định hình dạng của tam giác $ABC$ nếu 6 đỉnh của ba hình vuông (không phải là đỉnh của tam giác) nằm trên một đường tròn."*

Xin giới thiệu với bạn đọc một số lời giải.

### Lời giải thứ nhất (Hình 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-21-hinh-hoc-phang-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với hai hình vuông ABKI, ACGH và các trung tuyến AM, AN">
  <figcaption>Hình 1</figcaption>
</figure>

Trước hết, bạn đọc có thể chứng minh được kết quả quen thuộc sau: Với hai hình vuông $ABKI$ và $ACGH$ nói trong đầu bài thì trung tuyến $AM$ của tam giác $AIH$ vuông góc với $BC$ và trung tuyến $AN$ của tam giác $ABC$ vuông góc với $IH$. Đồng thời, ta cũng chứng minh được:

$$AM = \frac{BC}{2}, \qquad AN = \frac{IH}{2}.$$

Trở lại bài toán: Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Giả sử 6 đỉnh của ba hình vuông thuộc đường tròn. Dễ dàng thấy rằng tâm đường tròn ấy chính là $O$. Vậy $ON$ vuông góc với $BC$, $OM$ vuông góc với $IH$. Từ đó suy ra $ON \parallel AM$, $AN \parallel OM$, nên tứ giác $ANOM$ là hình bình hành.

Vậy $ON = AM = \dfrac{BC}{2}$, suy ra góc $\widehat{BOC}$ bằng $1$ vuông.

Tương tự, góc $\widehat{AOC}$ và góc $\widehat{AOB}$ cùng bằng $1$ vuông. Điều này vô lý.

*Kết luận:* Không có tam giác nào thỏa mãn yêu cầu bài toán.

### Lời giải thứ hai (Hình 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-22-hinh-hoc-phang-h2.svg' | relative_url }}" alt="Hình 2 — Ba hình vuông ABKI, ACGH, BCFE dựng ngoài tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Chúng ta giả sử hình vuông thứ ba là $BCFE$. Dễ thấy $\triangle AFC = \triangle GBC$ (c.g.c), suy ra $AF = GB$.

Mặt khác $OA = OB$, $OF = OG$, suy ra $\triangle AOF = \triangle BOG$. Vậy $\widehat{AOF} = \widehat{BOG}$. Từ đó $\widehat{AOG} = \widehat{BOF}$, nên $\triangle AOG = \triangle BOF$ (c.g.c). Do đó $AG = BF$, suy ra:

$$AC = BC.$$

Hoàn toàn tương tự, $AC = AB$.

Vậy tam giác $ABC$ đều. Thử lại, nếu tam giác $ABC$ đều thì 6 đỉnh của ba hình vuông nằm trên một đường tròn.

### Lời giải thứ ba (Hình 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-23-hinh-hoc-phang-h3.svg' | relative_url }}" alt="Hình 3 — Trung điểm P của AC và Q của HG thẳng hàng với tâm O">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $P, Q$ là các trung điểm của $AC$ và $HG$. Hiển nhiên $O, P, Q$ thẳng hàng và $OP \perp AC$, $OQ \perp HG$. Ta chọn chiều dương của trục $OP$ theo hướng của vectơ $\overrightarrow{PQ}$.

Khi đó $\overline{OP} = R\cos B$ ($R$ là bán kính đường tròn $(ABC)$), $\overline{PQ} = AC = 2R\sin B$.

Vậy:

$$OQ^2 = (OP + PQ)^2 = R^2(\cos B + 2\sin B)^2 = R^2(\cos^2 B + 4\cos B \sin B + 4\sin^2 B).$$

Ta lại có $HQ^2 = (R\sin B)^2 = R^2 \sin^2 B$. Vậy:

$$OH^2 = R^2(\cos^2 B + 4\cos B \sin B + 5\sin^2 B) = R^2(2\sin 2B - 2\cos 2B + 3).$$

Tương tự:

$$OG^2 = R^2(2\sin 2A - 2\cos 2A + 3), \qquad OK^2 = R^2(2\sin 2C - 2\cos 2C + 3).$$

Do $OH = OG = OK$ nên:

$$\begin{cases} \sin 2A - \cos 2A = \sin 2B - \cos 2B \quad (1) \\ \sin 2B - \cos 2B = \sin 2C - \cos 2C \quad (2) \end{cases}$$

Phương trình $(1)$ tương đương với:

$$2\cos(A+B)\sin(A-B) + 2\sin(A+B)\sin(A-B) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \sin(A - B) = 0 \\ \cos(A + B) = -\sin(A + B) \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sin(A - B) = 0 \\ \cot(A + B) = -1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} A = B \\ C = \dfrac{\pi}{4} \end{array}\right.$$

(vì $A, B, C$ là các góc của tam giác). Tương tự, $(2) \Leftrightarrow B = C$ hoặc $A = \dfrac{\pi}{4}$.

Vậy tam giác $ABC$ chỉ có thể là tam giác đều hoặc là tam giác vuông cân.

Dĩ nhiên, trong ba lời giải ít nhất hai lời giải sai. Các bạn học sinh thử xét lời giải nào sai. Chúng tôi thiết nghĩ việc làm đó có thể giúp ích phần nào cho các bạn tránh các sai lầm trong việc giải các bài toán nói chung và các bài toán hình học phẳng nói riêng.
