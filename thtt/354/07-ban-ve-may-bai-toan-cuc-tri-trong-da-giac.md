---
layout: thtt_article
title: "Bàn về mấy bài toán cực trị trong đa giác"
slug: "07-ban-ve-may-bai-toan-cuc-tri-trong-da-giac"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Vũ Quốc Lương (GV THCS Chu Văn An, Hà Nội)"
issue: 354
month: "12"
year: 2006
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/354/07-ban-ve-may-bai-toan-cuc-tri-trong-da-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/photos/banner-thst.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

## I. Ba bài toán cực trị trong tam giác và mở rộng sang đa giác

Chúng ta đều đã gặp ba bài toán sau: *Cho tam giác $ABC$. Tìm điểm $M$ thuộc miền tam giác $ABC$ sao cho (h. 1):*
1. Tổng $MA + MB + MC$ đạt giá trị bé nhất *(Bài toán Torricelli)*.
2. Tổng $MH_1 + MH_2 + MH_3$ đạt giá trị bé nhất, trong đó $MH_1, MH_2, MH_3$ là các khoảng cách từ $M$ tới ba cạnh tam giác.
3. Tổng $MH_1 + MH_2 + MH_3$ đạt giá trị lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thst-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm M trong tam giác ABC và khoảng cách tới ba cạnh">
  <figcaption>Hình 1</figcaption>
</figure>

Kết quả của ba bài toán này đã được giải quyết:
- **Bài toán 1:** Nếu tam giác $ABC$ có ba góc đều nhỏ hơn $120^\circ$ thì $M$ là điểm nhìn ba cạnh dưới góc $120^\circ$ (điểm Torricelli); nếu có một góc $\ge 120^\circ$ thì $M$ là đỉnh của góc đó.
- **Bài toán 2:** $M$ trùng với đỉnh có đường cao nhỏ nhất (hoặc toàn bộ miền tam giác nếu tam giác đều).
- **Bài toán 3:** $M$ trùng với đỉnh có đường cao lớn nhất (hoặc toàn bộ miền tam giác nếu tam giác đều).

Ba bài toán mở rộng tương ứng cho đa giác lồi $A_1 A_2 \dots A_n$: *Tìm điểm $M$ thuộc miền đa giác sao cho:*
- **Bài toán 1 (Bài toán Torricelli):** $\displaystyle\sum_{i=1}^n MA_i$ đạt giá trị bé nhất.
- **Bài toán 2:** $\displaystyle\sum_{i=1}^n MH_i$ đạt giá trị bé nhất.
- **Bài toán 3:** $\displaystyle\sum_{i=1}^n MH_i$ đạt giá trị lớn nhất (với $MH_i$ là khoảng cách từ $M$ tới cạnh $A_i A_{i+1}$, quy ước $A_{n+1} \equiv A_1$).

## II. Nhận xét

1. **Một tính chất "đẹp" của tam giác đều:** *Trong một tam giác đều, tổng các khoảng cách từ một điểm $M$ bất kì tới ba cạnh tam giác là một hằng số không phụ thuộc vào $M$.*
2. **Áp dụng giải một phần bài toán 1 trong tam giác:** *Nếu tam giác $ABC$ có điểm $T$ nhìn ba cạnh dưới ba góc $120^\circ$, thì $T$ chính là điểm Torricelli của tam giác đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thst-hinh-2.svg' | relative_url }}" alt="Hình 2 — Dựng tam giác đều A'B'C' ngoại tiếp tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh (h. 2).* Qua $A, B, C$ dựng các đường thẳng tương ứng vuông góc với $TA, TB, TC$, cắt nhau tại $A', B', C'$. Do $\widehat{ATB} = \widehat{BTC} = \widehat{ATC} = 120^\circ$ nên tam giác $A'B'C'$ đều. Lấy $M$ bất kì trong tam giác $ABC$; gọi $h_1, h_2, h_3$ là khoảng cách từ $M$ tới $B'C', C'A', A'B'$. Rõ ràng $MA \ge h_1,\; MB \ge h_2,\; MC \ge h_3$, nên $MA + MB + MC \ge h_1 + h_2 + h_3 = TA + TB + TC$ (theo tính chất tam giác đều $A'B'C'$).

*Nhận xét:* Tính chất "đẹp" của tam giác đều còn có ở những đa giác không đều (ví dụ hình bình hành). Ta gọi chúng là các *đa giác hằng số*.

## III. Đa giác hằng số và vectơ đặc trưng của một đa giác

1. **Định nghĩa 1.** Đa giác lồi $A_1 A_2 \dots A_n$ là một *đa giác hằng số* nếu tổng các khoảng cách đại số từ một điểm $M$ bất kì trong mặt phẳng chứa đa giác tới các cạnh của đa giác là một hằng số, không phụ thuộc vào $M$ (khoảng cách đại số $\overline{h_i}$ dương nếu $M$ và đa giác nằm cùng phía với cạnh $A_i A_{i+1}$, âm nếu khác phía).
2. **Định nghĩa 2 (h. 3).** *Hệ vectơ đơn vị* của đa giác $A_1 A_2 \dots A_n$ là hệ $\{\vec{e}_1, \vec{e}_2, \dots, \vec{e}_n\}$ đặt tại điểm gốc $O$ bất kì, thỏa mãn $|\vec{e}_i| = 1$ và $(\vec{e}_i, \overrightarrow{A_i A_{i+1}}) = +90^\circ$ ($i = \overline{1, n}$).
3. **Định nghĩa 3.** *Vectơ đặc trưng* $\vec{T}$ của đa giác $A_1 A_2 \dots A_n$ là $\vec{T} = \displaystyle\sum_{i=1}^n \vec{e}_i$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thst-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hệ vectơ đơn vị của đa giác A1A2...An">
  <figcaption>Hình 3</figcaption>
</figure>

4. **Định lí và áp dụng giải bài toán 2, 3:**
   - **a) Định lí:** Cho đa giác $A_1 A_2 \dots A_n$ với vectơ đặc trưng $\vec{T}$. Nếu $\sum_{i=1}^n r_i$ và $\sum_{i=1}^n \overline{h_i}$ là tổng các khoảng cách đại số từ $O$ và từ $M$ tới các cạnh đa giác thì:
     $$\sum_{i=1}^n \overline{h_i} = \sum_{i=1}^n r_i - \overrightarrow{OM} \cdot \vec{T}. \qquad (1)$$
   - *Chứng minh (h. 4):* Gọi $N$ là hình chiếu vuông góc của $M$ xuống $A_i A_{i+1}$. Ta có $\overrightarrow{MN} = \overrightarrow{ON} - \overrightarrow{OM}$. Nhân vô hướng hai vế với $\vec{e}_i$ được $\overline{h_i} = r_i - \overrightarrow{OM} \cdot \vec{e}_i$. Cộng theo $i = 1, \dots, n$ thu được (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/thst-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hình chiếu N của M xuống cạnh AiAi+1">
  <figcaption>Hình 4</figcaption>
</figure>

   - **b) Áp dụng vào bài toán 2 và 3:** Với $M$ thuộc miền đa giác thì $\overline{h_i} = h_i$, và (1) trở thành:
     $$\sum_{i=1}^n h_i = \sum_{i=1}^n r_i - |\vec{T}| \cdot \operatorname{Ch}_{\vec{T}} \overrightarrow{OM}. \qquad (2)$$
     Do $\sum r_i$ không đổi khi cố định $O$, nên $\sum_{i=1}^n h_i$ đạt giá trị nhỏ nhất (hay lớn nhất) khi và chỉ khi hình chiếu đại số $\operatorname{Ch}_{\vec{T}} \overrightarrow{OM}$ lớn nhất (hay nhỏ nhất). Khi đó $M$ thuộc biên của đa giác (và dựng được bằng thước và compa). Trường hợp đặc biệt $\vec{T} = \vec{0}$ thì $\sum h_i$ không đổi trên toàn bộ miền đa giác.

5. **Điều kiện cần và đủ để một đa giác là đa giác hằng số và áp dụng vào bài toán 1:**
   - **Hệ quả:** Đa giác $A_1 A_2 \dots A_n$ là đa giác hằng số khi và chỉ khi $\vec{T} = \vec{0}$ (vì $\overrightarrow{OM} \cdot \vec{T} = 0,\; \forall M \iff \vec{T} = \vec{0}$).
   - **Mệnh đề đủ cho bài toán Torricelli:** *Nếu đa giác lồi $A_1 A_2 \dots A_n$ có điểm $T$ thỏa mãn $\displaystyle\sum_{i=1}^n \dfrac{\overrightarrow{TA_i}}{|\overrightarrow{TA_i}|} = \vec{0}$ thì $T$ chính là điểm Torricelli của đa giác đó.*
     *(Gợi ý: Qua các đỉnh $A_i$ dựng các đường thẳng vuông góc với $TA_i$, tạo thành đa giác "ngoại tiếp" $B_1 B_2 \dots B_n$ có vectơ đặc trưng $\vec{T} = \sum \frac{\overrightarrow{TA_i}}{|\overrightarrow{TA_i}|} = \vec{0}$, tức là đa giác hằng số; rồi chứng minh tương tự hình 2.)*

### Bài tập tổng quát dành cho bạn đọc

Cho đa giác lồi $A_1 A_2 \dots A_n$ và bộ số $\alpha_i$ ($i = \overline{1, n}$). Tìm điểm $M$ ở miền đa giác sao cho:
1. $\displaystyle\sum_{i=1}^n \alpha_i \cdot MA_i$ đạt giá trị nhỏ nhất.
2. $\displaystyle\sum_{i=1}^n \alpha_i \cdot MH_i$ đạt giá trị nhỏ nhất.
3. $\displaystyle\sum_{i=1}^n \alpha_i \cdot MH_i$ đạt giá trị lớn nhất.
4. $\displaystyle\sum_{i=1}^n \alpha_i \cdot MH_i$ là một hằng số cho trước.
