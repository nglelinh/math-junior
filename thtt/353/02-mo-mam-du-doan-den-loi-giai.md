---
layout: thtt_article
title: "Mò mẫm, dự đoán... đến lời giải"
slug: "02-mo-mam-du-doan-den-loi-giai"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Tấn (GV TP Hồ Chí Minh)"
issue: 353
month: "11"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/353/02-mo-mam-du-doan-den-loi-giai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

> *Trong giải toán và đặc biệt là giải các bài toán về cực trị, việc mò mẫm và dự đoán kết quả bài toán có vẻ thiếu tự nhiên để từ đó "điều chỉnh" thích hợp tìm ra lời giải bài toán là một suy nghĩ rất độc đáo và sáng tạo.*
>
> *Bài viết này nhằm trao đổi cùng bạn đọc về việc tìm kiếm lời giải cho ba bài toán cực trị hay và khó sau đây.*

### Bài toán 1

*Tìm kích thước của tam giác có diện tích lớn nhất nội tiếp đường tròn $(O; R)$ cho trước.*
*(Đề thi tuyển sinh vào lớp 10 trường THPT chuyên Lê Hồng Phong TP. Hồ Chí Minh, 1993–1994)*

**Mò mẫm và dự đoán.** Tam giác $ABC$ nội tiếp đường tròn $(O; R)$, vẽ đường cao $AH$ thì $S_{ABC} = \dfrac{1}{2} AH \cdot BC$. Nếu cố định $BC$ thì $S_{ABC}$ lớn nhất khi $AH$ lớn nhất, lúc đó $A$ nằm chính giữa cung $BC$ và tam giác $ABC$ cân tại $A$. Tương tự, nếu cố định $AB$ thì $S_{ABC}$ lớn nhất khi tam giác $ABC$ cân tại $C$. Vì vậy, ta dự đoán $S_{ABC}$ lớn nhất khi tam giác $ABC$ là tam giác đều, lúc đó

$$S_{ABC} = \frac{3\sqrt{3}R^2}{4}.$$

Từ đó gợi ý cho ta đi chứng minh $S_{ABC} \le \dfrac{3\sqrt{3}R^2}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC nội tiếp đường tròn (O; R)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(h. 1).* Với tam giác $ABC$ bất kì nội tiếp đường tròn $(O; R)$, kẻ $AH$ và $OK$ cùng vuông góc với $BC$. Đặt $OK = x$ ($0 \le x < R$), ta có:

$$BC = 2\sqrt{R^2 - x^2}; \qquad AH \le AK \le OA + OK = R + x.$$

Do đó

$$S_{ABC} = \frac{1}{2} AH \cdot BC \le \frac{1}{2}(R + x) \cdot 2\sqrt{R^2 - x^2} = R\sqrt{R^2 - x^2} + x\sqrt{R^2 - x^2}$$

$$= \frac{2\sqrt{3}}{3}\left(\frac{\sqrt{3}R}{2}\sqrt{R^2 - x^2}\right) + \frac{\sqrt{3}}{3}\left(\sqrt{3}x \cdot \sqrt{R^2 - x^2}\right).$$

Áp dụng BĐT Cauchy với hai số không âm dẫn đến:

$$S_{ABC} \le \frac{2\sqrt{3}}{3} \cdot \frac{1}{2}\left(\frac{3R^2}{4} + R^2 - x^2\right) + \frac{\sqrt{3}}{3} \cdot \frac{1}{2}\left(3x^2 + R^2 - x^2\right) = \frac{3\sqrt{3}R^2}{4}.$$

Đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases} H \equiv K \\ O \text{ nằm giữa } A \text{ và } K \\ \dfrac{\sqrt{3}}{2}R = \sqrt{R^2 - x^2} = \sqrt{3}x \end{cases} \iff \begin{cases} AB = AC \\ \widehat{BAC} = 60^\circ. \end{cases}$$

Tức là tam giác $ABC$ đều có cạnh bằng $R\sqrt{3}$. $\blacksquare$

### Bài toán 2

*Xét các tứ giác lồi $ABCD$ có $AB = BC = CD = a$. Tìm giá trị lớn nhất của diện tích tứ giác $ABCD$.*

**Mò mẫm và dự đoán.** Nhận thấy

$$S_{ABCD} = S_{ABC} + S_{ADC} \le S_{ABC} + \frac{1}{2} AH \cdot CD.$$

Nếu cố định tam giác $ABC$ thì $S_{ABCD}$ lớn nhất khi $\widehat{ACD} = 90^\circ$. Tương tự, cố định tam giác $BCD$ thì $S_{ABCD}$ lớn nhất khi $\widehat{ABD} = 90^\circ$. Vì vậy, ta dự đoán $S_{ABCD}$ lớn nhất khi $\widehat{ABD} = \widehat{ACD} = 90^\circ$, tứ giác $ABCD$ là hình thang cân ($AD \parallel BC$) nội tiếp đường tròn đường kính $AD = 2a$ có $AB = BC = CD = a$, lúc đó $S_{ABCD} = \dfrac{3\sqrt{3}a^2}{4}$.

Từ đó gợi ý cho ta đi chứng minh $S_{ABCD} \le \dfrac{3\sqrt{3}a^2}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác lồi ABCD có AB = BC = CD = a">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Vẽ $AH \perp CD$, $BK \perp AC$. Đặt $AC = x$ ($0 < x < 2a$), khi đó

$$BK = \sqrt{a^2 - \frac{x^2}{4}} \quad \text{và} \quad AH \le AC = x.$$

Ta có:

$$S_{ABCD} = S_{ABC} + S_{ADC} = \frac{1}{2} BK \cdot AC + \frac{1}{2} AH \cdot CD \le \frac{1}{2}\sqrt{a^2 - \frac{x^2}{4}} \cdot x + \frac{1}{2} \cdot x \cdot a$$

$$= \frac{1}{2} \cdot 2\sqrt{3}\left(\sqrt{a^2 - \frac{x^2}{4}} \cdot \frac{\sqrt{3}}{6}x\right) + \frac{1}{2}\sqrt{3}\left(a \cdot \frac{\sqrt{3}}{3}x\right).$$

Áp dụng BĐT Cauchy với hai số không âm dẫn đến:

$$S_{ABCD} \le \frac{1}{2} \cdot 2\sqrt{3} \cdot \frac{1}{2}\left(a^2 - \frac{x^2}{4} + \frac{x^2}{12}\right) + \frac{1}{2}\sqrt{3} \cdot \frac{1}{2}\left(a^2 + \frac{x^2}{3}\right) = \frac{3\sqrt{3}a^2}{4}.$$

Đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases} H \equiv C \\ \sqrt{a^2 - \dfrac{x^2}{4}} = \dfrac{\sqrt{3}}{6}x \\ a = \dfrac{\sqrt{3}}{3}x \end{cases} \iff \begin{cases} \widehat{ACD} = 90^\circ \\ AC = \sqrt{3}a. \end{cases}$$

Vậy giá trị lớn nhất của diện tích tứ giác $ABCD$ là $\dfrac{3\sqrt{3}a^2}{4}$, đạt được khi nó là hình thang cân ($AD \parallel BC$) có $AB = BC = CD = \dfrac{DA}{2} = a$. $\blacksquare$

### Bài toán 3

*Cho $x, y$ là hai số dương. Đặt $S$ là số nhỏ nhất trong các số $x$, $y + \dfrac{1}{x}$, $\dfrac{1}{y}$. Tìm giá trị lớn nhất của $S$.*

**Mò mẫm và dự đoán.** Khi cho $x = y + \dfrac{1}{x} = \dfrac{1}{y}$ thì ta có $xy = 1$; $x^2 = xy + 1 = 2$. Khi đó $S = x = \sqrt{2}$. Ta dự đoán $S$ lớn nhất bằng $\sqrt{2}$. Gợi ý cho việc đi chứng minh $S \le \sqrt{2}$.

**Lời giải.** Giả sử $S > \sqrt{2}$ thì $x > \sqrt{2}$, $\dfrac{1}{y} > \sqrt{2}$, $y + \dfrac{1}{x} > \sqrt{2}$ (1). Suy ra $\dfrac{1}{x} < \dfrac{\sqrt{2}}{2}$, $y < \dfrac{\sqrt{2}}{2}$, do đó

$$y + \frac{1}{x} < \frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2} = \sqrt{2}.$$

Mâu thuẫn với (1). Vậy $S > \sqrt{2}$ là sai, suy ra $S \le \sqrt{2}$. Đẳng thức xảy ra khi và chỉ khi $x = \sqrt{2}$; $y = \dfrac{\sqrt{2}}{2}$. $\blacksquare$

---

### Bài tập rèn luyện

Các bạn hãy rèn luyện thêm bằng cách tìm lời giải cho các bài toán sau đây:

- **Bài 1.** Cho điểm $I$ cố định nằm trong đường tròn $(O; R)$ với $I$ không trùng với $O$. $AC, BD$ là hai dây cung đi qua $I$ và vuông góc với nhau. Xác định vị trí của các dây $AC, BD$ để diện tích tam giác $ICD$ lớn nhất.
- **Bài 2.** Tìm kích thước của tam giác có chu vi lớn nhất nội tiếp trong đường tròn $(O; R)$ cho trước.
- **Bài 3.** Cho $S$ là số nhỏ nhất trong các số $x, \dfrac{y}{z}, \dfrac{z}{t}, \dfrac{1}{y}, \dfrac{1}{x}, t$ (với $x, y, z, t$ là các số dương). Hãy tìm giá trị lớn nhất của $S$.
- **Bài 4.** Cho $x, y$ là các số dương. Giả sử $S$ là số lớn nhất trong ba số $x, \dfrac{1}{y}, y + \dfrac{1}{x}$. Hãy tìm giá trị nhỏ nhất của $S$.
