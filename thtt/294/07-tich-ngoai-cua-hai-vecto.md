---
layout: thtt_article
title: "Tích ngoài của hai vectơ"
slug: "07-tich-ngoai-cua-hai-vecto"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà (GV khối PTCTT, ĐHSP Hà Nội)"
issue: 294
month: "12"
year: 2001
magazine_pages: "9–11, 23"
pages: "9–11, 23"
lang: vi
permalink: /thtt/294/07-tich-ngoai-cua-hai-vecto/
---

Cùng với tích vô hướng, tích ngoài của hai vectơ cũng là một trong các nội dung quy định đối với cuộc thi học sinh giỏi toán quốc gia (công văn 11636/THPT). Tuy nhiên, vấn đề này vẫn được coi là mới lạ đối với nhiều giáo viên và học sinh chuyên toán. Vì lẽ đó, bài viết này xin giới thiệu với bạn đọc những tính chất cơ bản của tích ngoài cũng như những kỹ thuật quan trọng nhất để giải một bài toán bằng tích ngoài. Hy vọng rằng nó sẽ có ích đối với các bạn đồng nghiệp và các em học sinh trong việc giảng dạy và học tập.

Trong toàn bộ bài viết này, mặt phẳng mà ta xét đã được định hướng. Theo quy ước thông thường, hướng dương ngược với hướng quay của kim đồng hồ, hướng âm trùng với hướng quay của kim đồng hồ. Ta kí hiệu $(\vec{a}, \vec{b})$ là góc định hướng giữa hai vectơ $\vec{a}, \vec{b}$.

## I. Định nghĩa và tính chất của tích ngoài

### 1. Định nghĩa
Tích ngoài của hai vectơ $\vec{a}, \vec{b}$ là một số, ký hiệu là $\vec{a} \wedge \vec{b}$ và xác định như sau:
- Nếu $\vec{a} = \vec{0}$ hoặc $\vec{b} = \vec{0}$ thì $\vec{a} \wedge \vec{b} = 0$.
- Nếu $\vec{a} \ne \vec{0}$ và $\vec{b} \ne \vec{0}$ thì $\vec{a} \wedge \vec{b} = |\vec{a}| \cdot |\vec{b}| \sin(\vec{a}, \vec{b})$.

Từ định nghĩa trên ta có ngay hệ quả hiển nhiên:
$$\vec{a} \text{ và } \vec{b} \text{ cùng phương} \iff \vec{a} \wedge \vec{b} = 0.$$

### 2. Tính chất

#### a. Biểu thức tọa độ của tích ngoài
Để có thể chứng minh được các tính chất của tích ngoài trước hết ta cần định lý sau:

**Định lý 1.** *Trên mặt phẳng tọa độ cho hai vectơ $\vec{a} = (x_1, y_1),\; \vec{b} = (x_2, y_2)$. Khi đó:*
$$\vec{a} \wedge \vec{b} = x_1 y_2 - x_2 y_1.$$

*Chứng minh.* Lấy các điểm $A, B$ sao cho $\overrightarrow{OA} = \vec{a};\; \overrightarrow{OB} = \vec{b}$ (h.1). Lấy điểm $A'$ sao cho $(\overrightarrow{OA}, \overrightarrow{OA'}) = 90^\circ$ và $|\overrightarrow{OA'}| = |\overrightarrow{OA}|$. Đặt $\vec{a}' = \overrightarrow{OA'}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/figures/fig-07-h1-tich-ngoai.svg' | relative_url }}" alt="Hình 1 — Biểu thức tọa độ của tích ngoài">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có:
$$(\vec{a}, \vec{b}) \equiv (\vec{a}, \vec{a}') + (\vec{a}', \vec{b}) \equiv 90^\circ + (\vec{a}', \vec{b}) \pmod{360^\circ} \implies \sin(\vec{a}, \vec{b}) = \cos(\vec{a}', \vec{b}). \qquad (1)$$
Mặt khác: $(Ox, \vec{a}') \equiv (Ox, \vec{a}) + (\vec{a}, \vec{a}') \equiv (Ox, \vec{a}) + 90^\circ \pmod{360^\circ}$. Từ đó:
$$\begin{cases} |\vec{a}'|\cos(Ox, \vec{a}') = -|\vec{a}|\sin(Ox, \vec{a}) = -y_1 \\ |\vec{a}'|\sin(Ox, \vec{a}') = |\vec{a}|\cos(Ox, \vec{a}) = x_1 \end{cases} \implies \vec{a}' = (-y_1, x_1). \qquad (2)$$
Từ (1) và (2) suy ra:
$$\vec{a} \wedge \vec{b} = |\vec{a}| |\vec{b}| \sin(\vec{a}, \vec{b}) = |\vec{a}'| |\vec{b}| \cos(\vec{a}', \vec{b}) = \vec{a}' \cdot \vec{b} = (-y_1, x_1)(x_2, y_2) = x_1 y_2 - x_2 y_1.$$

*Nhận xét:* (2) sẽ được chứng minh đơn giản hơn nếu ta dùng phép quay vectơ.

#### b. Tính chất
Tích ngoài của hai vectơ có ba tính chất cơ bản sau đây:
i) $\vec{a} \wedge \vec{b} = -\vec{b} \wedge \vec{a}$ (phản giao hoán).
ii) $\vec{a} \wedge (\vec{b} + \vec{c}) = \vec{a} \wedge \vec{b} + \vec{a} \wedge \vec{c}$ (phân phối).
iii) $(k\vec{a}) \wedge (t\vec{b}) = (kt)(\vec{a} \wedge \vec{b})$.

*Chứng minh.*
i) $\vec{a} \wedge \vec{b} = |\vec{a}| |\vec{b}| \sin(\vec{a}, \vec{b}) = -|\vec{b}| |\vec{a}| \sin(\vec{b}, \vec{a}) = -\vec{b} \wedge \vec{a}$.
ii) Giả sử $\vec{a} = (x_1, y_1);\; \vec{b} = (x_2, y_2);\; \vec{c} = (x_3, y_3)$, ta có:
$$\vec{a} \wedge (\vec{b} + \vec{c}) = (x_1, y_1) \wedge (x_2 + x_3, y_2 + y_3) = x_1(y_2 + y_3) - (x_2 + x_3)y_1 = (x_1 y_2 - x_2 y_1) + (x_1 y_3 - x_3 y_1) = \vec{a} \wedge \vec{b} + \vec{a} \wedge \vec{c}.$$
iii) Giả sử $\vec{a} = (x_1, y_1);\; \vec{b} = (x_2, y_2)$, ta có:
$$(k\vec{a}) \wedge (t\vec{b}) = (kx_1, ky_1) \wedge (tx_2, ty_2) = ktx_1 y_2 - ktx_2 y_1 = kt(x_1 y_2 - x_2 y_1) = (kt)(\vec{a} \wedge \vec{b}).$$

## II. Hướng và diện tích đại số của tam giác

### 1. Hướng của tam giác
Cho tam giác $ABC$, ta thấy các hướng $A \to B \to C;\; B \to C \to A;\; C \to A \to B$ trùng nhau và gọi là hướng của tam giác $ABC$. Đương nhiên các tam giác $ABC; BCA; CAB$ có cùng hướng. Nếu hướng của tam giác $ABC$ trùng với hướng của mặt phẳng thì ta nói tam giác $ABC$ có hướng dương. Nếu tam giác $ABC$ có hướng ngược với hướng của mặt phẳng thì ta nói tam giác $ABC$ có hướng âm.

### 2. Diện tích đại số của tam giác

#### a. Tam giác suy biến
Theo định nghĩa thông thường, ba đỉnh của một tam giác phải là ba điểm không thẳng hàng. Tuy nhiên, khi xét các bài toán về diện tích, yêu cầu này đôi khi trở nên không cần thiết mà còn gây trở ngại cho việc làm toán. Vì vậy, ta đưa ra khái niệm *tam giác suy biến*, tức là tam giác mà ba đỉnh của nó là ba điểm thẳng hàng. Để cho thuận tiện, trong bài viết này, ta sử dụng cụm từ "tam giác" chung cho cả hai trường hợp tam giác không suy biến hoặc suy biến.

#### b. Diện tích đại số của tam giác
Diện tích đại số của tam giác $ABC$ là một số đại số (có thể dương, âm hoặc bằng không), ký hiệu là $S[ABC]$ và xác định như sau:
$$S[ABC] = \frac{1}{2} \overrightarrow{AB} \wedge \overrightarrow{AC}.$$
Từ định nghĩa trên, ta có ngay hệ quả $S[ABC] = S[BCA] = S[CAB]$. Thật vậy:
$$S[ABC] = \frac{1}{2} \overrightarrow{AB} \wedge \overrightarrow{AC} = \frac{1}{2} \overrightarrow{AB} \wedge (\overrightarrow{BC} - \overrightarrow{BA}) = \frac{1}{2}(\overrightarrow{AB} \wedge \overrightarrow{BC} - \overrightarrow{AB} \wedge \overrightarrow{BA}) = \frac{1}{2} \overrightarrow{BC} \wedge \overrightarrow{BA} = S[BCA].$$

#### c. Mối liên hệ giữa diện tích đại số và diện tích hình học của tam giác
Khái niệm *diện tích hình học* chính là khái niệm *diện tích* mà ta vẫn hiểu theo nghĩa thông thường, lúc đó không xét hướng của tam giác và số đo diện tích luôn là dương. Kí hiệu diện tích hình học của tam giác $ABC$ là $S(ABC)$.

**Định lí 2.**
1) Nếu tam giác $ABC$ có hướng dương thì $S[ABC] = S(ABC)$.
2) Nếu tam giác $ABC$ có hướng âm thì $S[ABC] = -S(ABC)$.

*Chứng minh.*
1) $S[ABC] = \dfrac{1}{2} \overrightarrow{AB} \wedge \overrightarrow{AC} = \dfrac{1}{2} AB \cdot AC \cdot \sin(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{1}{2} AB \cdot AC \cdot \sin\widehat{BAC} = S(ABC)$.
2) $S[ABC] = -S[ACB] = -S(ACB) = -S(ABC)$.

*Hệ quả:* Trên mặt phẳng tọa độ cho tam giác $ABC$. Biết rằng $\overrightarrow{AB} = (x_1, y_1),\; \overrightarrow{AC} = (x_2, y_2)$. Khi đó $S(ABC) = \dfrac{1}{2}|x_1 y_2 - x_2 y_1|$.

#### d. Tính chất
Diện tích đại số của tam giác có hai tính chất cơ bản sau:
i) Cho tam giác $ABC$, với mỗi điểm $M$ ta có $S[ABC] = S[MAB] + S[MBC] + S[MCA]$ (hệ thức Salơ về diện tích).
ii) Cho tam giác $ABC$, với mỗi điểm $M$ thuộc đường thẳng $BC$ ta có:
$$S[ABC] = S[MAB] + S[MCA] = \frac{1}{2} \overrightarrow{BC} \wedge \overrightarrow{MA}.$$

*Chứng minh.*
i) $$S[ABC] = \dfrac{1}{2} \overrightarrow{AB} \wedge \overrightarrow{AC} = \dfrac{1}{2}(\overrightarrow{MB} - \overrightarrow{MA}) \wedge (\overrightarrow{MC} - \overrightarrow{MA}) = \dfrac{1}{2}(\overrightarrow{MB} \wedge \overrightarrow{MC} - \overrightarrow{MA} \wedge \overrightarrow{MC} - \overrightarrow{MB} \wedge \overrightarrow{MA} + \overrightarrow{MA} \wedge \overrightarrow{MA}) = \dfrac{1}{2}(\overrightarrow{MA} \wedge \overrightarrow{MB} + \overrightarrow{MB} \wedge \overrightarrow{MC} + \overrightarrow{MC} \wedge \overrightarrow{MA}) = S[MAB] + S[MBC] + S[MCA]$$.
ii) $M \in BC$ thì $S[MBC] = 0$ nên $S[ABC] = S[MAB] + S[MCA] = \dfrac{1}{2}\overrightarrow{MA} \wedge \overrightarrow{MB} + \dfrac{1}{2}\overrightarrow{MC} \wedge \overrightarrow{MA} = \dfrac{1}{2}(\overrightarrow{MC} - \overrightarrow{MB}) \wedge \overrightarrow{MA} = \dfrac{1}{2}\overrightarrow{BC} \wedge \overrightarrow{MA}$.

Đẳng thức $S[ABC] = \dfrac{1}{2}\overrightarrow{BC} \wedge \overrightarrow{MA}$ chính là sự mở rộng kết quả cơ bản đối với diện tích hình học của tam giác: $S(ABC) = \dfrac{1}{2} a \cdot h_a = \dfrac{1}{2} BC \cdot MA \sin(BC, MA)$.

## III. Hướng và diện tích đại số của đa giác lồi

### a. Định nghĩa
Diện tích đại số của đa giác lồi $A_1 A_2 \dots A_n$ là một số, kí hiệu là $S[A_1 A_2 \dots A_n]$ và được định nghĩa như sau:
- Nếu $A_1 A_2 \dots A_n$ có hướng dương (trùng với hướng của mặt phẳng) thì $S[A_1 A_2 \dots A_n] = S(A_1 A_2 \dots A_n)$.
- Nếu $A_1 A_2 \dots A_n$ có hướng âm (ngược với hướng của mặt phẳng) thì $S[A_1 A_2 \dots A_n] = -S(A_1 A_2 \dots A_n)$.

Từ định nghĩa trên, dễ thấy $S[A_1 A_2 \dots A_{n-1} A_n] = S[A_2 A_3 \dots A_n A_1] = \dots = S[A_n A_1 \dots A_{n-2} A_{n-1}]$.

### b. Định lí 3 (Hệ thức Salơ tổng quát về diện tích)
*Cho đa giác lồi $A_1 A_2 \dots A_n$, với mỗi điểm $M$ ta có:*
$$S[A_1 A_2 \dots A_n] = S[M A_1 A_2] + S[M A_2 A_3] + \dots + S[M A_n A_1].$$
*(Chứng minh bằng phương pháp qui nạp dành cho bạn đọc.)*

## IV. Mối liên hệ giữa độ dài đại số và diện tích đại số

**Định lí 4.** *Cho tam giác $ABC$. Các điểm $B', C'$ nằm trên đường thẳng $BC$. Ta có:*
$$\frac{\overline{BC}}{\overline{B'C'}} = \frac{S[ABC]}{S[AB'C']}.$$

*Chứng minh.* Gọi $\vec{e}$ là véctơ chỉ phương của trục $BC$, lấy $M$ trên đường thẳng $BC$, ta có:
$$\frac{S[ABC]}{S[AB'C']} = \frac{\overrightarrow{BC} \wedge \overrightarrow{MA}}{\overrightarrow{B'C'} \wedge \overrightarrow{MA}} = \frac{\overline{BC}(\vec{e} \wedge \overrightarrow{MA})}{\overline{B'C'}(\vec{e} \wedge \overrightarrow{MA})} = \frac{\overline{BC}}{\overline{B'C'}}.$$

**Định lí 5.** *Cho tam giác $ABC$ và điểm $O$. Giả sử các đường thẳng $AO$ và $BC$ cắt nhau tại điểm $M$ (khác $B, C$). Ta có:*
$$\frac{\overline{MB}}{\overline{MC}} = \frac{S[OBA]}{S[OCA]}.$$

*Chứng minh.* Gọi $\vec{e}$ là véctơ chỉ phương của trục $BC$, ta có:
$$\frac{S[OBA]}{S[OCA]} = \frac{S[BAO]}{S[CAO]} = \frac{\overrightarrow{AO} \wedge \overrightarrow{MB}}{\overrightarrow{AO} \wedge \overrightarrow{MC}} = \frac{\overline{MB}(\overrightarrow{AO} \wedge \vec{e})}{\overline{MC}(\overrightarrow{AO} \wedge \vec{e})} = \frac{\overline{MB}}{\overline{MC}}.$$

**Hệ quả.** *Cho tam giác $ABC$ và điểm $M$ nằm trên đường thẳng $BC$. Ta có:*
$$\frac{\overline{MB}}{\overline{MC}} = \frac{S[MBA]}{S[MCA]}.$$

*(Kỳ sau đăng tiếp)*
