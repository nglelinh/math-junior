---
layout: thtt_article
title: "Rèn luyện tư duy sáng tạo của học sinh qua một bài toán"
slug: "10-ren-luyen-tu-duy-sang-tao-cua-hoc-sinh-qua-mot-bai-toan"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Tuấn Ngọc (GV THPT chuyên Tiền Giang)"
issue: 434
month: "8"
year: 2013
magazine_pages: "27–29"
pages: "27–29"
lang: vi
permalink: /thtt/434/10-ren-luyen-tu-duy-sang-tao-cua-hoc-sinh-qua-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Diễn đàn dạy học toán — Rèn luyện tư duy sáng tạo của học sinh qua một bài toán">
</figure>

Thay vì chỉ giải những bài toán có sẵn, học sinh cần được rèn kĩ năng tự đặt vấn đề mới từ một bài toán gốc quen thuộc. Ta minh họa cách khai thác đó qua bài toán tọa độ phẳng sau.

**Bài toán gốc.** Trong mặt phẳng $Oxy$, cho tam giác $ABC$ có $A(2; -14)$, $B(-2; 14)$, $C(-5; -7)$. Hãy tìm tọa độ trọng tâm $G$, trực tâm $H$, tâm ngoại tiếp $I$ và tâm nội tiếp $J$ của $\triangle ABC$.

*Kết quả:* $G\left(-\dfrac{5}{3}; -\dfrac{7}{3}\right)$, $H(-26; -10)$, $I\left(\dfrac{21}{2}; \dfrac{3}{2}\right)$, $J(-2; -6)$.

Từ bài toán cơ bản này, ta phát triển thành bài toán đảo: cho tọa độ của $3$ trong $7$ điểm $A, B, C, G, H, I, J$ (gồm tối đa hai đỉnh), yêu cầu khôi phục các đỉnh còn lại.

## Nhóm 1: Biết hai đỉnh $A, B$ và một tâm — tìm đỉnh $C$

**Bài 1.** Biết $A(2; -14)$, $B(-2; 14)$, $G\left(-\dfrac{5}{3}; -\dfrac{7}{3}\right)$.
- *Giải:* Dùng công thức trọng tâm $x_C = 3x_G - x_A - x_B = -5$, $y_C = 3y_G - y_A - y_B = -7$, suy ra $C(-5; -7)$. $\blacksquare$

**Bài 2.** Biết $A(2; -14)$, $B(-2; 14)$, $H(-26; -10)$.
- *Giải:* Đường thẳng $AC$ qua $A$ nhận $\overrightarrow{BH} = (-24; -24)$ làm vectơ pháp tuyến có phương trình $x + y + 12 = 0$ (1). Tương tự $BC$ qua $B$ vuông góc $AH$ có phương trình $7x - y + 28 = 0$ (2). Giải hệ (1)–(2) thu được $C(-5; -7)$. $\blacksquare$

**Bài 3.** Biết $A(2; -14)$, $B(-2; 14)$, $I\left(\dfrac{21}{2}; \dfrac{3}{2}\right)$.
- *Giải:* Đường tròn ngoại tiếp tâm $I$, bán kính $R = IA = \dfrac{25\sqrt{2}}{2}$ có phương trình $\left(x - \dfrac{21}{2}\right)^2 + \left(y - \dfrac{3}{2}\right)^2 = \dfrac{625}{2}$ (1). Mọi điểm $C$ trên đường tròn này (khác $A, B$) đều thỏa mãn, nên bài toán có vô số nghiệm hình. $\blacksquare$

**Bài 4.** Biết $A(2; -14)$, $B(-2; 14)$, $J(-2; -6)$.
- *Cách 1:* $AB: 7x + y = 0$, bán kính nội tiếp $r = d(J, AB) = 2\sqrt{2}$. Viết tiếp tuyến thứ hai từ $A$ và từ $B$ tới đường tròn $(J; r)$ thu được $AC: x + y + 12 = 0$ và $BC: 7x - y + 28 = 0$, suy ra $C(-5; -7)$.
- *Cách 2:* Đường thẳng $AJ: 2x + y + 10 = 0$. Điểm đối xứng của $B$ qua $AJ$ là $B'(-18; 6)$, nên $AC$ là đường thẳng $AB': x + y + 12 = 0$. Tương tự $BC: 7x - y + 28 = 0$, suy ra $C(-5; -7)$. $\blacksquare$

## Nhóm 2: Biết một đỉnh $A$ và hai tâm — tìm hai đỉnh $B, C$

**Bài 5.** $A(2; -14)$, $H(-26; -10)$, $I\left(\dfrac{21}{2}; \dfrac{3}{2}\right)$.

**Bài 6.** $A(2; -14)$, $G\left(-\dfrac{5}{3}; -\dfrac{7}{3}\right)$, $I\left(\dfrac{21}{2}; \dfrac{3}{2}\right)$.

**Bài 7.** $A(2; -14)$, $G\left(-\dfrac{5}{3}; -\dfrac{7}{3}\right)$, $H(-26; -10)$.

Cả ba bài 5, 6, 7 đều quy về nhau nhờ Bổ đề 1:

**Bổ đề 1 (Đường thẳng Euler).** *Trong $\triangle ABC$ có trực tâm $H$, trọng tâm $G$, tâm ngoại tiếp $O$, ta luôn có $\overrightarrow{OH} = 3\overrightarrow{OG}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-10-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1: Đường thẳng Euler">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh:* Đặt $\vec{u} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OH} = \overrightarrow{HA} + 2\overrightarrow{OM} = \overrightarrow{HB} + 2\overrightarrow{ON}$ (với $M, N$ là trung điểm $BC, AC$). Vì $\overrightarrow{HA}, \overrightarrow{OM} \perp \overrightarrow{BC}$ và $\overrightarrow{HB}, \overrightarrow{ON} \perp \overrightarrow{AC}$ nên $\vec{u}\cdot\overrightarrow{BC} = \vec{u}\cdot\overrightarrow{AC} = 0$, suy ra $\vec{u} = \vec{0} \Rightarrow \overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG}$. $\blacksquare$

*Giải Bài 5, 6, 7:* Từ hai trong ba điểm $I, G, H$ suy ra điểm còn lại. Đường tròn ngoại tiếp $(I; R)$ có phương trình $\left(x - \dfrac{21}{2}\right)^2 + \left(y - \dfrac{3}{2}\right)^2 = \dfrac{625}{2}$. Trung điểm $M$ của $BC$ thỏa $\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AM} \Rightarrow M\left(-\dfrac{7}{2}; \dfrac{7}{2}\right)$. Đường thẳng $BC$ qua $M$ có vectơ pháp tuyến $\overrightarrow{AH} = (-28; 4)$ nên $BC: 7x - y + 28 = 0$. Giao điểm của $BC$ với đường tròn $(I; R)$ cho hai đỉnh $B(-2; 14), C(-5; -7)$ (hoặc hoán vị). $\blacksquare$

*(Nhận xét: Đề thi Đại học khối D năm 2010 cũng có bài toán tương tự khi cho đỉnh $A(3; -7)$, trực tâm $H(3; -1)$ và tâm ngoại tiếp $I(-2; 0)$.)*

**Bài 8.** Biết $A(2; -14)$, $I\left(\dfrac{21}{2}; \dfrac{3}{2}\right)$, $J(-2; -6)$. Tìm tọa độ $B, C$.

Để giải Bài 8 ta dùng Bổ đề 2:

**Bổ đề 2 (Hệ thức Euler).** *Cho $\triangle ABC$ có đường tròn ngoại tiếp $(O; R)$ và đường tròn nội tiếp $(I; r)$. Khi đó $OI^2 = R^2 - 2Rr$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-10-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2: Hệ thức Euler OI^2 = R^2 - 2Rr">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh:* Gọi $M = AI \cap (O; R)$ thì $\triangle IBM$ cân tại $M$ nên $IM = BM$. Gọi $BD$ là đường kính của $(O; R)$ và $K$ là tiếp điểm của $(I; r)$ trên $AB$. Do $\triangle AKI \sim \triangle DMB$ nên $AI \cdot MB = DB \cdot KI \Rightarrow AI \cdot IM = 2Rr$. Mặt khác phương tích của $I$ đối với $(O)$ là $\mathscr{P}_{I/(O)} = OI^2 - R^2 = \overline{IA}\cdot\overline{IM} = -IA \cdot IM = -2Rr$, suy ra $OI^2 = R^2 - 2Rr$. $\blacksquare$

*Giải Bài 8:* Ta có $IJ = \dfrac{5\sqrt{34}}{2}$, $R = IA = \dfrac{25\sqrt{2}}{2}$. Theo Bổ đề 2, $r = \dfrac{R^2 - IJ^2}{2R} = 2\sqrt{2}$. Hai đường thẳng $AB, AC$ là hai tiếp tuyến kẻ từ $A$ đến đường tròn $(J; r)$, có phương trình $7x + y = 0$ và $x + y + 12 = 0$. Lấy giao điểm thứ hai của hai đường thẳng này với đường tròn $(I; R)$ thu được $B(-2; 14), C(-5; -7)$ (hoặc hoán vị). $\blacksquare$

## Bài tập dành cho bạn đọc

**Bài 9.** Cho $A(2; -14)$, $H(-26; -10)$, $J(-2; -6)$. Tìm tọa độ $B, C$.

**Bài 10.** Cho $A(2; -14)$, $G\left(-\dfrac{5}{3}; -\dfrac{7}{3}\right)$, $J(-2; -6)$. Tìm tọa độ $B, C$.

**Bài 11.** Cho $J(-2; -6)$, $I\left(\dfrac{21}{2}; \dfrac{3}{2}\right)$, $G\left(-\dfrac{5}{3}; -\dfrac{7}{3}\right)$, $H(-26; -10)$ (thực chất chỉ cần $J$ và hai trong ba điểm $I, G, H$). Tìm tọa độ $A, B, C$.
