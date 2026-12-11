---
layout: thtt_article
title: "Về một bài toán thi & Thông báo tăng giá tạp chí"
slug: "07-ve-mot-bai-toan-thi"
section: "Bạn đọc tìm tòi"
author: "Trần Ngọc Thắng (GV THPT Đoàn Thị Điểm, Hà Nội)"
issue: 397
month: "07"
year: 2010
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/397/07-ve-mot-bai-toan-thi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/photos/header-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong THTT số 385 (tháng 7/2009), bài T10/THCS (Cuộc thi giải toán Kỉ niệm 45 năm tạp chí THTT) có nội dung:

> **Bài T10/THCS.** *Các điểm $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$ của tam giác $ABC$ sao cho $BX = CY = AZ$. Chứng minh rằng tam giác $XYZ$ đều khi và chỉ khi tam giác $ABC$ đều.*

Trong THTT số 389 (tháng 11/2009), thầy giáo Nguyễn Minh Hà đã đưa ra một lời giải đẹp chỉ dùng kiến thức hình học lớp 7. Dưới đây ta trình bày một lời giải khác bằng kiến thức hình học lớp 9, từ đó mở rộng cho các lớp bài toán về tam giác và tứ giác.

### Lời giải

Trước hết ta nêu ba bổ đề quen thuộc (phần chứng minh nhường cho bạn đọc):

- **Bổ đề 1 (Bất đẳng thức Ptolemy).** *Cho tứ giác $ABCD$. Khi đó $AC\cdot BD \le AB\cdot CD + AD\cdot BC$.*
- **Bổ đề 2 (Công thức Leibnitz).** *Với mọi điểm $M$ trong mặt phẳng chứa tam giác $ABC$ và $G$ là trọng tâm tam giác $ABC$, ta có*
$$MA^2 + MB^2 + MC^2 = 3MG^2 + GA^2 + GB^2 + GC^2.$$
- **Bổ đề 3.** *Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$ và $G$ là trọng tâm. Khi đó*
$$GA^2 + GB^2 + GC^2 = \frac{1}{3}(a^2 + b^2 + c^2).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/07-tam-giac-abc-xyz.svg' | relative_url }}" alt="Tam giác ABC với tam giác đều XYZ nội tiếp tâm I">
  <figcaption>Minh họa lời giải bài T10/THCS</figcaption>
</figure>

Trở lại bài toán:
- Từ tam giác $ABC$ đều dễ dàng suy ra tam giác $XYZ$ đều.
- Giả sử tam giác $XYZ$ đều và đường tròn ngoại tiếp tam giác $XYZ$ có tâm $I$, bán kính $R$ (hình vẽ). Khi đó $XY = YZ = ZX = R\sqrt{3}$.

Áp dụng bổ đề 1 vào tứ giác $IYAZ$ ta có

$$IA\cdot YZ \le IY\cdot AZ + IZ\cdot AY = R\cdot b \implies IA \le \frac{b}{\sqrt{3}}.$$

Tương tự, thu được $IB \le \dfrac{c}{\sqrt{3}}$, $IC \le \dfrac{a}{\sqrt{3}}$. Do đó

$$IA^2 + IB^2 + IC^2 \le \frac{1}{3}(a^2 + b^2 + c^2). \tag{1}$$

Sử dụng bổ đề 2 và bổ đề 3 ta có

$$IA^2 + IB^2 + IC^2 = 3IG^2 + \frac{1}{3}(a^2 + b^2 + c^2) \ge \frac{1}{3}(a^2 + b^2 + c^2). \tag{2}$$

Từ (1) và (2) suy ra đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} I \equiv G \\ IA = \dfrac{b}{\sqrt{3}}, \; IB = \dfrac{c}{\sqrt{3}}, \; IC = \dfrac{a}{\sqrt{3}} \end{cases} \Leftrightarrow a = b = c,$$

hay tam giác $ABC$ đều.

### Các bài toán mở rộng

Dựa theo lời giải trên, ta có các bài toán mở rộng sau (phần lời giải dành cho bạn đọc):

- **Bài toán 1.** *Cho tam giác $ABC$, các điểm $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho $AY + AZ = b,\; BX + BZ = c,\; CX + CY = a$. Khi đó, tam giác $XYZ$ đều khi và chỉ khi tam giác $ABC$ đều.*
- **Bài toán 2.** *Cho tam giác $ABC$, các điểm $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho*
$$AY + AZ = \frac{b+c}{2};\quad BX + BZ = \frac{c+a}{2};\quad CX + CY = \frac{a+b}{2}.$$
*Khi đó, tam giác $XYZ$ đều khi và chỉ khi tam giác $ABC$ đều.*
- **Bài toán 3.** *Cho tam giác $ABC$, các điểm $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho*
$$AY + AZ = \sqrt{\frac{b^2+c^2}{2}};\quad BX + BZ = \sqrt{\frac{c^2+a^2}{2}};\quad CX + CY = \sqrt{\frac{a^2+b^2}{2}}.$$
*Khi đó, tam giác $XYZ$ đều khi và chỉ khi tam giác $ABC$ đều.*
- **Bài toán 4.** *Cho hình bình hành $ABCD$. Trên các cạnh $AB, BC, CD, DA$ lần lượt lấy các điểm $X, Y, Z, T$ sao cho $AX = BY = CZ = DT$. Chứng minh rằng hình bình hành $ABCD$ trở thành hình vuông khi và chỉ khi tứ giác $XYZT$ là hình vuông.*

---

### Thông báo tăng giá tạp chí

Tạp chí *Toán học và Tuổi trẻ* xin kính báo với toàn thể bạn đọc: từ tháng 7 năm 2010, giá bìa của Tạp chí được điều chỉnh thành **8.000 đồng / cuốn**.

Rất mong tiếp tục nhận được sự ủng hộ của các bạn. Trân trọng cảm ơn. — *THTT*
