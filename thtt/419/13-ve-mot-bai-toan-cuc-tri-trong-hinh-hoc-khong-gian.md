---
layout: thtt_article
title: "Về một bài toán cực trị trong hình học không gian"
slug: "13-ve-mot-bai-toan-cuc-tri-trong-hinh-hoc-khong-gian"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (GV Trường THPT chuyên ĐHSP Hà Nội)"
issue: 419
month: "05"
year: 2012
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/419/13-ve-mot-bai-toan-cuc-tri-trong-hinh-hoc-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/photos/header-bdtt.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong cuốn sách *CÁC BÀI TOÁN HÌNH HỌC KHÔNG GIAN* của V.V. PRAXOLOV và I.F. SARYGIN trang 25, Nhà xuất bản Đà Nẵng, năm 1997 có một bài toán cực trị hình học khá hay.

**Bài toán 1.** *Xét tứ diện đều $A_1A_2A_3A_4$ có cạnh bằng $a$ và mặt phẳng $(P)$. $\mathbb{S}$ là diện tích hình chiếu vuông góc của $A_1A_2A_3A_4$ trên $(P)$. Tính giá trị lớn nhất của $\mathbb{S}$ theo $a$.*

Một cách tự nhiên, bài toán sau được đặt ra.

**Bài toán 2.** *Xét tứ diện đều $A_1A_2A_3A_4$ có cạnh bằng $a$ và mặt phẳng $(P)$. $\mathbb{S}$ là diện tích hình chiếu vuông góc của $A_1A_2A_3A_4$ trên $(P)$. Tính giá trị nhỏ nhất của $\mathbb{S}$ theo $a$.*

Bài báo này sẽ giới thiệu lời giải Bài toán 2.

Cho tứ diện $A_1A_2A_3A_4$ và mặt phẳng $(P)$, ta kí hiệu diện tích các tam giác $A_2A_3A_4, \; A_3A_4A_1, \; A_4A_1A_2, \; A_1A_2A_3$ theo thứ tự là $S_1, S_2, S_3, S_4$; diện tích hình chiếu vuông góc của các tam giác $A_2A_3A_4, \; A_3A_4A_1, \; A_4A_1A_2, \; A_1A_2A_3$ trên mặt phẳng $(P)$ theo thứ tự là $S'_1, S'_2, S'_3, S'_4$; diện tích hình chiếu vuông góc của tứ diện $A_1A_2A_3A_4$ trên mặt phẳng $(P)$ là $\mathbb{S}$.

Trước hết, ta cần có ba bổ đề.

---

### Bổ đề 1

*Cho tứ diện $A_1A_2A_3A_4$ và mặt phẳng $(P)$, ta có $\mathbb{S} = \dfrac{1}{2}\displaystyle\sum_{1 \le i \le 4} S'_i$.*

**Chứng minh.** Gọi $H_1, H_2, H_3, H_4$ theo thứ tự là hình chiếu vuông góc của $A_1, A_2, A_3, A_4$ trên mặt phẳng $(P)$. Có hai trường hợp xảy ra.

- **Trường hợp 1.** Hình chiếu vuông góc của khối tứ diện đều $A_1A_2A_3A_4$ trên mặt phẳng $(P)$ là một tứ giác lồi, không mất tính tổng quát giả sử tứ giác lồi đó là $H_1H_2H_3H_4$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-13-h1.svg' | relative_url }}" alt="Hình 1 — Trường hợp hình chiếu là tứ giác lồi">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có

$$\mathbb{S} = S_{H_1H_2H_3H_4} = \frac{1}{2}\left(S_{H_2H_3H_4} + S_{H_3H_4H_1} + S_{H_4H_1H_2} + S_{H_1H_2H_3}\right) = \frac{1}{2}\sum_{1 \le i \le 4} S'_i.$$

- **Trường hợp 2.** Hình chiếu vuông góc của khối tứ diện đều $A_1A_2A_3A_4$ trên mặt phẳng $(P)$ là một tam giác, không mất tính tổng quát giả sử tam giác đó là $H_1H_2H_3$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-13-h2.svg' | relative_url }}" alt="Hình 2 — Trường hợp hình chiếu là tam giác">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có

$$\mathbb{S} = S_{H_1H_2H_3} = \frac{1}{2}\left(S_{H_2H_3H_4} + S_{H_3H_4H_1} + S_{H_4H_1H_2} + S_{H_1H_2H_3}\right) = \frac{1}{2}\sum_{1 \le i \le 4} S'_i \text{ (đpcm)}.$$

---

### Bổ đề 2

*Nếu $O$ là tâm của tứ diện đều $A_1A_2A_3A_4$ và $M$ là điểm bất kì khác $O$ thì*

$$\sum_{1 \le i \le 4} \cos^2\!\left(\overrightarrow{OA_i}, \overrightarrow{OM}\right) = \frac{4}{3}.$$

**Chứng minh.** Không mất tính tổng quát giả sử khối tứ diện $A_1A_2A_3A_4$ có cạnh bằng $2\sqrt{2}$. Gọi $A_1A_7A_2A_8.A_6A_4A_5A_3$ là hình lập phương ngoại tiếp khối tứ diện đều $A_1A_2A_3A_4$ (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-13-h3.svg' | relative_url }}" alt="Hình 3 — Hình lập phương ngoại tiếp tứ diện đều">
  <figcaption>Hình 3</figcaption>
</figure>

Dễ thấy hình lập phương này có cạnh bằng $2$. Gọi $O$ là tâm của tứ diện đều $A_1A_2A_3A_4$, $X, Y, Z$ theo thứ tự là trung điểm của $A_2A_3, \; A_3A_1, \; A_1A_2$.

Lập hệ tọa độ Descartes $Oxyz$ sao cho các tia $Ox, Oy, Oz$ tương ứng chính là các tia $OX, OY, OZ$.

Ta thấy $A_1(-1; 1; 1), \; A_2(1; -1; 1), \; A_3(1; 1; -1), \; A_4(-1; -1; -1)$. Giả sử $M(x; y; z)$, ta có

$$\sum_{1 \le i \le 4} \cos^2\!\left(\overrightarrow{OA_i}, \overrightarrow{OM}\right) = \frac{(-x + y + z)^2 + (x - y + z)^2 + (x + y - z)^2 + (-x - y - z)^2}{\left(\sqrt{3}\sqrt{x^2 + y^2 + z^2}\right)^2}$$

$$= \frac{4(x^2 + y^2 + z^2)}{3(x^2 + y^2 + z^2)} = \frac{4}{3} \text{ (đpcm)}.$$

---

### Bổ đề 3

*Nếu các số $a_i$ ($1 \le i \le 4$) thỏa mãn các điều kiện $\displaystyle\sum_{1 \le i \le 4} a_i = 0$ và $\displaystyle\sum_{1 \le i \le 4} a_i^2 = \dfrac{4}{3}$ thì*

$$\sum_{1 \le i \le 4} |a_i| \ge 2\sqrt{\frac{2}{3}}.$$

**Chứng minh.** Ta thấy

$$\left(\sum_{1 \le i \le 4} |a_i|\right)^2 = \left(\sum_{1 \le i \le 4} |a_i|\right)\left(\sum_{1 \le j \le 4} |a_j|\right) = \sum_{1 \le i \le 4} \left(|a_i| \sum_{1 \le j \le 4} |a_j|\right)$$

$$= \sum_{1 \le i \le 4} \left(a_i^2 + |a_i| \sum_{\substack{1 \le j \le 4 \\ j \ne i}} |a_j|\right) \ge \sum_{1 \le i \le 4} \left(a_i^2 + |a_i| \left|\sum_{\substack{1 \le j \le 4 \\ j \ne i}} a_j\right|\right)$$

$$= \sum_{1 \le i \le 4} \left(a_i^2 + |a_i| \cdot |-a_i|\right) = \sum_{1 \le i \le 4} (a_i^2 + a_i^2) = 2\sum_{1 \le i \le 4} a_i^2 = 2 \cdot \frac{4}{3} = \frac{8}{3}.$$

Đẳng thức xảy ra khi và chỉ khi ba số bất kì trong bốn số $a_i$ ($1 \le i \le 4$) hoặc cùng không âm hoặc cùng không dương, khi và chỉ khi hai số nào đó trong bốn số $a_i$ ($1 \le i \le 4$) bằng không và trong hai số còn lại một số bằng $\sqrt{\dfrac{2}{3}}$, một số bằng $-\sqrt{\dfrac{2}{3}}$ (đpcm).

---

### Trở lại giải Bài toán 2

Dễ thấy

$$S_1 = S_2 = S_3 = S_4 = \frac{\sqrt{3}}{4} a^2. \tag{1}$$

Gọi $O$ là tâm của tứ diện đều $A_1A_2A_3A_4$ và $M$ là hình chiếu vuông góc của $O$ trên mặt phẳng $(P)$, chú ý rằng $OA_1, OA_2, OA_3, OA_4$ theo thứ tự vuông góc với các mặt phẳng $(A_2A_3A_4), \; (A_3A_4A_1), \; (A_4A_1A_2), \; (A_1A_2A_3)$, ta có

$$\mathbb{S} = \frac{1}{2}\sum_{1 \le i \le 4} S'_i \quad (\text{theo Bổ đề 1}) = \frac{1}{2}\sum_{1 \le i \le 4} S_i \left|\cos\!\left(\overrightarrow{OA_i}, \overrightarrow{OM}\right)\right| = \frac{\sqrt{3}}{8} a^2 \sum_{1 \le i \le 4} \left|\cos\!\left(\overrightarrow{OA_i}, \overrightarrow{OM}\right)\right| \quad (\text{theo (1)}). \tag{2}$$

Vì $A_1A_2A_3A_4$ là tứ diện đều nên $\displaystyle\sum_{1 \le i \le 4} \overrightarrow{OA_i} = \overrightarrow{0}$. Do đó $\displaystyle\sum_{1 \le i \le 4} \overrightarrow{OA_i} \cdot \overrightarrow{OM} = 0$.

Từ đó, chú ý rằng $OA_1 = OA_2 = OA_3 = OA_4$, suy ra

$$\sum_{1 \le i \le 4} \cos\!\left(\overrightarrow{OA_i}, \overrightarrow{OM}\right) = 0. \tag{3}$$

Theo Bổ đề 2, ta có

$$\sum_{1 \le i \le 4} \cos^2\!\left(\overrightarrow{OA_i}, \overrightarrow{OM}\right) = \frac{4}{3}. \tag{4}$$

Từ (2), (3) và (4), theo Bổ đề 3, suy ra $\mathbb{S} \ge \dfrac{a^2}{2\sqrt{2}}$.

Đẳng thức xảy ra $\Leftrightarrow OM$ vuông góc với hai trong bốn đường thẳng $OA_1, OA_2, OA_3, OA_4 \Leftrightarrow OM$ vuông góc với một trong sáu mặt phẳng $(OA_1A_2), \; (OA_1A_3), \; (OA_1A_4), \; (OA_2A_3), \; (OA_2A_4), \; (OA_3A_4) \Leftrightarrow OM$ song song với một cạnh nào đó của tứ diện $A_1A_2A_3A_4 \Leftrightarrow$ mặt phẳng $(P)$ vuông góc với một cạnh nào đó của tứ diện $A_1A_2A_3A_4$.

Tóm lại giá trị nhỏ nhất của $\mathbb{S}$ là $\dfrac{a^2}{2\sqrt{2}}$. $\blacksquare$
