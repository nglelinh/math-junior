---
layout: thtt_article
title: "Một số bài toán xác định các yếu tố trong tam giác"
slug: "04-mot-so-bai-toan-xac-dinh-cac-yeu-to-trong-tam-giac"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Đặng Thanh Hải – Trần Tuyết Thanh (GV Học viện Phòng không – Không quân)"
issue: 364
month: "10"
year: 2007
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/364/04-mot-so-bai-toan-xac-dinh-cac-yeu-to-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các đề thi tuyển sinh Đại học và Cao đẳng, bài toán xác định các yếu tố trong tam giác bằng phương pháp tọa độ trong mặt phẳng xuất hiện khá phổ biến. Dưới đây là hệ thống 3 dạng toán điển hình.

## LOẠI 1. Biết tọa độ một đỉnh và phương trình hai đường cùng tính chất đi qua hai đỉnh còn lại

### Bài toán 1

*Cho tam giác $ABC$ có đỉnh $A(2; 2)$ và hai đường cao lần lượt có phương trình $9x - 3y - 4 = 0$; $x + y - 2 = 0$. Lập phương trình các đường thẳng $AB, BC, CA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/tamgiac-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 xác định các cạnh tam giác từ hai đường cao">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Tọa độ $A(2; 2)$ không thỏa mãn hai đường cao nên chúng xuất phát từ $B$ và $C$ (h. 1). Giả sử đường cao $BI: 9x - 3y - 4 = 0$ và $CK: x + y - 2 = 0$.

- $AB$ qua $A(2; 2)$ và vuông góc $CK$ (nhận VTCP $\vec{u} = (-1; 1)$ của $CK$ làm VTPT) nên $AB: -(x - 2) + (y - 2) = 0 \Leftrightarrow x - y = 0$.
- $AC$ qua $A(2; 2)$ và vuông góc $BI$ (nhận VTCP $\vec{v} = (1; 3)$ làm VTPT) nên $AC: (x - 2) + 3(y - 2) = 0 \Leftrightarrow x + 3y - 8 = 0$.
- Giải giao điểm: $C = AC \cap CK \Rightarrow C(-1; 3)$; $B = AB \cap BI \Rightarrow B\left(\dfrac{2}{3}; \dfrac{2}{3}\right)$.
- Từ đó $BC: 7x + 5y - 8 = 0$. $\square$

### Bài toán 2

*Cho $\triangle ABC$ có $A(2; -1)$ và hai đường phân giác trong góc $B, C$ lần lượt là $x - 2y + 1 = 0$ và $x + y + 3 = 0$. Lập phương trình $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/tamgiac-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2 lấy đối xứng A qua hai đường phân giác">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $A', A''$ là điểm đối xứng của $A$ qua phân giác $BI, CJ$ (h. 2); khi đó $A', A'' \in BC$.
- Gọi $H = AA' \cap BI$, tham số hóa $H(2t - 1; t) \Rightarrow \overrightarrow{AH} = (2t - 3; t + 1) \perp \vec{u}_{BI} = (2; 1) \Rightarrow 2(2t - 3) + (t + 1) = 0 \Rightarrow t = 1 \Rightarrow H(1; 1) \Rightarrow A'(0; 3)$.
- Tương tự $K = AA'' \cap CJ \Rightarrow K(0; -3) \Rightarrow A''(-2; -5)$.
- Đường thẳng $BC$ qua $A', A''$ có phương trình $4x - y + 3 = 0$. $\square$

## LOẠI 2. Biết tọa độ một đỉnh và phương trình hai đường khác tính chất

### Bài toán 3

*Xác định tọa độ đỉnh $B$ của $\triangle ABC$, biết $C(4; 3)$ và phân giác trong, trung tuyến kẻ từ $A$ lần lượt có phương trình $x + 2y - 5 = 0$ và $4x + 13y - 10 = 0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/tamgiac-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3 biết phân giác và trung tuyến từ A">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $C'$ đối xứng $C$ qua phân giác $AD$ thì $C' \in AB$ (h. 3). Gọi $H = AD \cap CC'$, $H(5 - 2t; t) \Rightarrow \overrightarrow{CH} = (1 - 2t; t - 3) \perp (-2; 1) \Rightarrow t = 1 \Rightarrow H(3; 1) \Rightarrow C'(2; -1)$.

Giao $A = AD \cap AM \Rightarrow A(9; -2)$, suy ra $AB: x + 7y + 5 = 0$. Đặt $B(-7t - 5; t)$ và $M\left(\dfrac{-13s + 10}{4}; s\right) \in AM$. Vì $M$ là trung điểm $BC$:

$$\begin{cases} -13s + 10 = -14t - 2 \\ 2s = 3 + t \end{cases} \Rightarrow B(-12; 1). \quad \square$$

### Bài toán 4

*Xác định tọa độ đỉnh $A$ của $\triangle ABC$, biết $C(4; -1)$ và đường cao, trung tuyến kẻ từ $B$ lần lượt là $2x - 3y + 12 = 0$; $2x + 3y = 0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/tamgiac-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4 biết đường cao và trung tuyến từ B">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** $AC$ qua $C(4; -1)$ vuông góc $BH$ nên nhận $\vec{u} = (3; 2)$ làm VTPT: $AC: 3x + 2y - 10 = 0$ (h. 4). Đặt $A\left(\dfrac{-2t + 10}{3}; t\right) \in AC$ và $M(3s; -2s) \in BM$. Vì $M$ là trung điểm $AC$: $2x_M = x_A + x_C$ và $2y_M = y_A + y_C$, giải ra $A(8; -7)$. $\square$

### Bài toán 5

*Cho $\triangle ABC$ có $A(-1; 3)$, đường cao $BH: y = x$, phân giác trong góc $C$ là $x + 3y + 2 = 0$. Viết phương trình $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/tamgiac-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5 biết đường cao BH và phân giác CD">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** $AC$ qua $A(-1; 3)$ và vuông góc $BH$ nên $AC: x + y - 2 = 0$ (h. 5). Giao $C = AC \cap CD \Rightarrow C(4; -2)$. Tìm chân đường cao $H = AC \cap BH$? *(Lưu ý: $H(1; 1)$)*. Gọi $H'$ đối xứng $H$ qua $CD$ ($K = CD \cap HH'$), suy ra $H' \in BC$. Tham số hóa $K(-3t - 2; t)$ và giải $\overrightarrow{HK} \perp (-3; 1)$ được $t = -\dfrac{4}{5} \Rightarrow K\left(\dfrac{2}{5}; -\dfrac{4}{5}\right) \Rightarrow H'\left(-\dfrac{1}{5}; -\dfrac{13}{5}\right)$. Đường thẳng $BC$ qua $C$ và $H'$ có phương trình $x - 7y - 18 = 0$. $\square$

## LOẠI 3. Biết tọa độ một số điểm đặc biệt của tam giác

### Bài toán 6

*Cho $\triangle ABC$ nhọn, biết tọa độ chân ba đường cao hạ từ $A, B, C$ lần lượt là $A_1(-1; -2)$, $B_1(2; 2)$, $C_1(-1; 2)$. Viết phương trình cạnh $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/tamgiac-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6 biết chân ba đường cao A1, B1, C1">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Trực tâm $H$ của $\triangle ABC$ nhọn là tâm đường tròn nội tiếp $\triangle A_1B_1C_1$ (h. 6). Ta có $A_1B_1: 4x - 3y - 2 = 0$ và $B_1C_1: y - 2 = 0$. Cặp đường phân giác của $\widehat{A_1B_1C_1}$ là $\dfrac{4x - 3y - 2}{5} = \pm(y - 2) \Leftrightarrow x - 2y + 2 = 0$ ($\Delta_1$) hoặc $2x + y - 6 = 0$ ($\Delta_2$).

Thay $A_1, C_1$ vào $\Delta_1$ thu được hai giá trị trái dấu ($5 > 0$ và $-3 < 0$), nên $\Delta_1$ là phân giác trong ($BB_1$). Vậy $AC$ là phân giác ngoài $\Delta_2: 2x + y - 6 = 0$. $\square$

## Bài tập trắc nghiệm tự luyện

1. Cho $\triangle ABC$ có $B(2; -1)$, đường cao từ $A$ là $3x - 4y + 27 = 0$ và phân giác trong góc $C$ là $x + 2y - 5 = 0$. Tọa độ đỉnh $A$ là: A) $\left(\dfrac{79}{13}; \dfrac{147}{13}\right)$ &nbsp; B) $\left(\dfrac{79}{13}; -\dfrac{147}{13}\right)$ &nbsp; C) $\left(-\dfrac{79}{13}; \dfrac{147}{13}\right)$ &nbsp; D) Cả ba đáp án trên đều sai.
2. Cho $\triangle ABC$ có $A(-2; 3)$, hai phân giác trong góc $B, C$ là $4x - 2y - 1 = 0$ và $x + 3y - 2 = 0$. Phương trình $BC$ là: A) $x = 0$ &nbsp; B) $y = 0$ &nbsp; C) $x + y = 0$ &nbsp; D) Một đáp án khác.
3. Cho $\triangle ABC$ có góc $B$ tù và chân ba đường cao từ $A, B, C$ là $M(-1; -1), N(1; 9), P(9; 1)$. Phương trình $AC$ là: A) $(5 - \sqrt{13})x - (1 + \sqrt{13})y - 4 + 10\sqrt{13} = 0$ &nbsp; B) $(5 - \sqrt{13})x + (1 + \sqrt{13})y - 4 + 10\sqrt{13} = 0$ &nbsp; C) $(5 - \sqrt{13})x + (1 + \sqrt{13})y - 4 - 10\sqrt{13} = 0$ &nbsp; D) Một đáp số khác.
4. Cho $\triangle ABC$ có $A(-2; 1)$ và hai đường cao $2x - y + 1 = 0$, $3x + y + 2 = 0$. Đường trung tuyến qua $A$ có phương trình: A) $x - 18y + 20 = 0$ &nbsp; B) $x + 18y + 20 = 0$ &nbsp; C) $x - 18y - 20 = 0$ &nbsp; D) $x + 18y - 20 = 0$.
5. Cho $\triangle ABC$ có phân giác trong $AD: x - y = 0$, đường cao $CH: x + 2y + 3 = 0$, trung điểm $M(0; -1)$ của $AC$ và $AB = 2AM$. Tọa độ điểm $B$ là: A) $\left(-\dfrac{5}{3}; -\dfrac{1}{3}\right)$ &nbsp; B) $\left(\dfrac{5}{3}; \dfrac{1}{3}\right)$ &nbsp; C) $\left(\dfrac{5}{3}; -\dfrac{1}{3}\right)$ &nbsp; D) $\left(-\dfrac{5}{3}; \dfrac{1}{3}\right)$.
