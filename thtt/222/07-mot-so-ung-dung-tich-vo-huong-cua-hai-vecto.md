---
layout: thtt_article
title: "Một số ứng dụng tích vô hướng của hai véctơ"
slug: "07-mot-so-ung-dung-tich-vo-huong-cua-hai-vecto"
section: "Phương pháp giải toán"
author: "Tô Xuân Hải (Trường PTNK Hải Hưng)"
issue: 222
month: "12"
year: 1995
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/222/07-mot-so-ung-dung-tich-vo-huong-cua-hai-vecto/
---

Trong chương trình hình học lớp 10, khái niệm về véctơ chiếm một phần quan trọng. Trong bài viết này, tôi xin trình bày một số ứng dụng nhỏ của **tích vô hướng**.

Trước hết xin nhắc lại định nghĩa. Cho hai véctơ $\vec{a} = (x_1, y_1)$, $\vec{b} = (x_2, y_2)$. Tích vô hướng của chúng, kí hiệu $\vec{a} \cdot \vec{b}$, được xác định bởi:
$$\vec{a} \cdot \vec{b} = \frac{1}{2}\left(|\vec{a} + \vec{b}|^2 - |\vec{a}|^2 - |\vec{b}|^2\right) \quad \text{hoặc} \quad \vec{a} \cdot \vec{b} = |\vec{a}| \cdot |\vec{b}| \cdot \cos(\widehat{\vec{a}, \vec{b}})$$
với $(\widehat{\vec{a}, \vec{b}})$ là góc giữa hai véctơ $\vec{a}, \vec{b}$.

Biểu thức tọa độ: $\vec{a} \cdot \vec{b} = x_1x_2 + y_1y_2$. Từ đó ta có:
$$\cos(\widehat{\vec{a}, \vec{b}}) = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}| \cdot |\vec{b}|} = \frac{x_1x_2 + y_1y_2}{\sqrt{x_1^2 + y_1^2}\sqrt{x_2^2 + y_2^2}}.$$

Sau đây là một số ứng dụng của tích vô hướng.

---

### 1. Ứng dụng để chứng minh đẳng thức

**Ví dụ 1.** Cho $\triangle ABC$ có $AB = c$, $BC = a$, $CA = b$; trên $AB$ lấy điểm $M$. Chứng minh rằng:
$$c^2 \cdot CM^2 = a^2 AM^2 + b^2 BM^2 + (a^2 + b^2 - c^2)AM \cdot BM.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-21-tich-vo-huong-vd1.svg' | relative_url }}" alt="Hình vẽ Ví dụ 1 — Tam giác ABC với điểm M trên cạnh AB">
  <figcaption>Hình vẽ Ví dụ 1</figcaption>
</figure>

**Giải.** Giả sử $\dfrac{MA}{MB} = k$. Ta có:
$$\overrightarrow{CM} = \frac{\overrightarrow{CA} + k\overrightarrow{CB}}{1 + k}. \tag{*}$$

Suy ra:
$$\overrightarrow{CM} = \frac{|BM| \cdot \overrightarrow{CA} + |AM| \cdot \overrightarrow{CB}}{|AM| + |BM|} \iff c \cdot \overrightarrow{CM} = |BM| \cdot \overrightarrow{CA} + |AM| \cdot \overrightarrow{CB}$$
$$\iff c^2 |CM|^2 = b^2 |BM|^2 + a^2 |AM|^2 + 2|AM| \cdot |BM|(\overrightarrow{CA} \cdot \overrightarrow{CB}).$$

Do $2\overrightarrow{CA} \cdot \overrightarrow{CB} = a^2 + b^2 - c^2$ nên:
$$c^2 \cdot |CM|^2 = b^2 \cdot |BM|^2 + a^2 \cdot |AM|^2 + (a^2 + b^2 - c^2) \cdot |AM| \cdot |BM|.$$

---

**Ví dụ 2.** $O$ là tâm đường tròn nội tiếp $\triangle ABC$ với các cạnh $BC = a, CA = b, AB = c$. Chứng minh:
$$\frac{OA^2}{bc} + \frac{OB^2}{ca} + \frac{OC^2}{ab} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-22-tich-vo-huong-vd2.svg' | relative_url }}" alt="Hình vẽ Ví dụ 2 — Tâm đường tròn nội tiếp O của tam giác ABC">
  <figcaption>Hình vẽ Ví dụ 2</figcaption>
</figure>

**Giải.** Sử dụng tính chất của các đường phân giác $OA, OB, OC$ cùng với nhận xét $(*)$ ở Ví dụ 1, ta dễ dàng chứng minh được $a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} = \vec{0}$. Từ đó:
$$(a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC})^2 = 0$$
$$\iff a^2 OA^2 + b^2 OB^2 + c^2 OC^2 + 2ab\overrightarrow{OA}\cdot\overrightarrow{OB} + 2bc\overrightarrow{OB}\cdot\overrightarrow{OC} + 2ca\overrightarrow{OC}\cdot\overrightarrow{OA} = 0.$$

Vì $\overrightarrow{OA} - \overrightarrow{OB} = \overrightarrow{BA}$ và $(\overrightarrow{OA} - \overrightarrow{OB})^2 = c^2 \Rightarrow 2\overrightarrow{OA}\cdot\overrightarrow{OB} = OA^2 + OB^2 - c^2$. Tương tự, ta có:
$$a^2 OA^2 + b^2 OB^2 + c^2 OC^2 + ab(OA^2 + OB^2 - c^2) + bc(OB^2 + OC^2 - a^2) + ca(OC^2 + OA^2 - b^2) = 0$$
$$\iff (a + b + c)(a OA^2 + b OB^2 + c OC^2) = abc(a + b + c) \iff \frac{OA^2}{bc} + \frac{OB^2}{ca} + \frac{OC^2}{ab} = 1.$$

---

**Ví dụ 3.** Trên mặt phẳng cho hai hình vuông cùng hướng $ABCD$ và $A_1B_1C_1D_1$. Chứng minh rằng:
$$AA_1^2 + CC_1^2 = BB_1^2 + DD_1^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-23-tich-vo-huong-vd3.svg' | relative_url }}" alt="Hình vẽ Ví dụ 3 — Hai hình vuông cùng hướng ABCD và A1B1C1D1">
  <figcaption>Hình vẽ Ví dụ 3</figcaption>
</figure>

**Giải.** Đặt $\overrightarrow{AB} = \vec{a}$, $\overrightarrow{AD} = \vec{b}$, $\overrightarrow{A_1B_1} = \vec{a}_1$, $\overrightarrow{A_1D_1} = \vec{b}_1$, $\overrightarrow{CA_1} = \vec{c}$.

Bởi vì $\overrightarrow{AA_1} = \vec{a} + \vec{b} + \vec{c}$, $\overrightarrow{CC_1} = \vec{a}_1 + \vec{b}_1 + \vec{c}$, $\overrightarrow{BB_1} = \vec{a}_1 + \vec{b} + \vec{c}$, $\overrightarrow{DD_1} = \vec{a} + \vec{b}_1 + \vec{c}$ nên:
$$\overrightarrow{AA_1}^2 + \overrightarrow{CC_1}^2 = \vec{a}^2 + \vec{b}^2 + \vec{a}_1^2 + \vec{b}_1^2 + 2\vec{c}^2 + 2\vec{a}\cdot\vec{c} + 2\vec{b}\cdot\vec{c} + 2\vec{a}_1\cdot\vec{c} + 2\vec{b}_1\cdot\vec{c},$$
$$\overrightarrow{BB_1}^2 + \overrightarrow{DD_1}^2 = \vec{a}^2 + \vec{b}^2 + \vec{a}_1^2 + \vec{b}_1^2 + 2\vec{c}^2 + 2\vec{a}\cdot\vec{c} + 2\vec{b}\cdot\vec{c} + 2\vec{a}_1\cdot\vec{c} + 2\vec{b}_1\cdot\vec{c} + 2\vec{b}_1\cdot\vec{a} + 2\vec{a}_1\cdot\vec{b}.$$

Đẳng thức cần chứng minh $\iff \vec{a}_1\cdot\vec{b} + \vec{a}\cdot\vec{b}_1 = 0$.

Ta có $\begin{cases} (\widehat{\vec{a}, \vec{b}_1}) = 90^\circ + (\widehat{\vec{a}, \vec{a}_1}) \\ (\widehat{\vec{b}, \vec{a}_1}) = (\widehat{\vec{a}, \vec{a}_1}) + 270^\circ \end{cases} \Rightarrow \vec{a}_1\cdot\vec{b} + \vec{a}\cdot\vec{b}_1 = 0$ (đpcm).

---

### 2. Ứng dụng trong giải phương trình và hệ phương trình

**Ví dụ 1.** Giải phương trình:
$$x\sqrt{x + 1} + \sqrt{3 - x} = 2\sqrt{x^2 + 1}.$$

**Giải.** Đặt $\vec{a} = (x, 1)$, $\vec{b} = (\sqrt{x + 1}, \sqrt{3 - x})$. Khi đó:
$$\vec{a} \cdot \vec{b} = x\sqrt{x + 1} + \sqrt{3 - x}; \qquad |\vec{a}| \cdot |\vec{b}| = \sqrt{x^2 + 1} \cdot \sqrt{(\sqrt{x + 1})^2 + (\sqrt{3 - x})^2} = 2\sqrt{x^2 + 1}.$$

Do đó $\vec{a} \cdot \vec{b} = |\vec{a}| \cdot |\vec{b}| \Rightarrow \vec{a}, \vec{b}$ cùng hướng (cùng tuyến với $x > 0$):
$$\iff \frac{x}{1} = \frac{\sqrt{x + 1}}{\sqrt{3 - x}} \iff x^2 = \frac{x + 1}{3 - x} \iff x^3 - 3x^2 + x + 1 = 0$$
$$\iff (x - 1)(x^2 - 2x - 1) = 0 \iff x_1 = 1, \quad x_{2,3} = 1 \pm \sqrt{2}$$
(kiểm tra điều kiện $x > 0$ và $-1 \le x \le 3$, chọn các nghiệm thỏa mãn $x_1 = 1$ và $x_2 = 1 + \sqrt{2}$).

---

**Ví dụ 2.** Giải hệ phương trình:
$$\begin{cases} x^2 + y^2 = -y(x + z) \\ x^2 + x + y = -2yz \\ 3x^2 + 8y^2 + 8xy + 8yz = 2x + 4z + 2. \end{cases} \tag{1}$$

**Giải.** Biến đổi hệ $(1)$:
$$(1) \iff \begin{cases} x(x + y) + y(y + z) = 0 \\ x(x + 1) + y(2z + 1) = 0 \\ 4(x + y)^2 + 4(y + z)^2 = (x + 1)^2 + (2z + 1)^2. \end{cases}$$

Xét $\vec{a} = (x, y)$, $\vec{b} = (x + y, y + z)$, $\vec{c} = (x + 1, 2z + 1)$, suy ra $\vec{a}\cdot\vec{b} = 0$, $\vec{a}\cdot\vec{c} = 0$, $4\vec{b}^2 = \vec{c}^2$.

- Nếu $\vec{a} = \vec{0}$ thì $x = y = 0$, $z = -\dfrac{1}{2}$.
- Nếu $\vec{a} \ne \vec{0}$ thì $\vec{b}$ và $\vec{c}$ cùng tuyến $\Rightarrow \vec{c} = \pm 2\vec{b}$. Xét hai trường hợp $\vec{c} = 2\vec{b}$ và $\vec{c} = -2\vec{b}$ ta có $x = 0, y = \dfrac{1}{2}, z = -\dfrac{1}{2}$.

Vậy hệ có hai nghiệm là $\left(0, 0, -\dfrac{1}{2}\right)$ và $\left(0, \dfrac{1}{2}, -\dfrac{1}{2}\right)$.

---

### 3. Ứng dụng trong chứng minh bất đẳng thức

**Ví dụ 1.** Cho $8$ số thực $x_1, x_2, x_3, x_4, x_5, x_6, x_7, x_8$. Chứng minh rằng ít nhất một trong $6$ số:
$$x_1x_3 + x_2x_4;\quad x_1x_5 + x_2x_6;\quad x_1x_7 + x_2x_8;\quad x_3x_5 + x_4x_6;\quad x_3x_7 + x_4x_8;\quad x_5x_7 + x_6x_8$$
không âm.

**Giải.** Xét $4$ véctơ $\vec{v}_1 = (x_1, x_2)$, $\vec{v}_2 = (x_3, x_4)$, $\vec{v}_3 = (x_5, x_6)$, $\vec{v}_4 = (x_7, x_8)$. Ta có $\vec{v}_1\cdot\vec{v}_2 = x_1x_3 + x_2x_4$, $\vec{v}_1\cdot\vec{v}_3 = x_1x_5 + x_2x_6$, ..., $\vec{v}_3\cdot\vec{v}_4 = x_5x_7 + x_6x_8$. Ít nhất một trong các góc giữa $4$ véctơ không vượt quá $90^\circ$ nên ít nhất một trong $6$ tích vô hướng là không âm.

---

**Ví dụ 2.** Chứng minh $\triangle ABC$ có các trung tuyến ứng với các cạnh $AB$ và $BC$ vuông góc thì ta có $\cos B \ge \dfrac{4}{5}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-24-tich-vo-huong-bdt2.svg' | relative_url }}" alt="Hình vẽ Ví dụ 2 — Tam giác ABC có hai trung tuyến vuông góc">
  <figcaption>Hình vẽ Ví dụ 2 (mục 3)</figcaption>
</figure>

**Giải.** Đặt $\overrightarrow{BC} = \vec{a}$, $\overrightarrow{BA} = \vec{c}$, ta có $\vec{m}_a = \dfrac{1}{2}\vec{a} - \vec{c}$, $\vec{m}_c = \dfrac{1}{2}\vec{c} - \vec{a}$.

Do $\vec{m}_a \perp \vec{m}_c$ nên $\left(\dfrac{1}{2}\vec{a} - \vec{c}\right)\left(\dfrac{1}{2}\vec{c} - \vec{a}\right) = 0 \iff \vec{a}\cdot\vec{c} = \dfrac{2}{5}(\vec{a}^2 + \vec{c}^2)$.

Suy ra:
$$\cos B = \frac{\vec{a}\cdot\vec{c}}{|\vec{a}|\cdot|\vec{c}|} = \frac{2}{5} \cdot \frac{\vec{a}^2 + \vec{c}^2}{|\vec{a}|\cdot|\vec{c}|} = \frac{4}{5} \cdot \frac{|\vec{a}|^2 + |\vec{c}|^2}{2|\vec{a}|\cdot|\vec{c}|} \ge \frac{4}{5} \quad (\text{Cauchy}).$$

Đẳng thức xảy ra khi và chỉ khi $|\vec{a}| = |\vec{c}|$ hay $\triangle ABC$ cân tại $B$.
