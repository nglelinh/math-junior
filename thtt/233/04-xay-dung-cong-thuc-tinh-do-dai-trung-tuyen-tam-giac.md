---
layout: thtt_article
title: "Xây dựng công thức tính độ dài trung tuyến của tam giác"
slug: "04-xay-dung-cong-thuc-tinh-do-dai-trung-tuyen-tam-giac"
section: "Trao đổi giảng dạy"
author: "Đỗ Như Ngọc (Hải Hưng)"
issue: 233
month: "11"
year: 1996
magazine_pages: "9, 7"
pages: "9, 7"
lang: vi
permalink: /thtt/233/04-xay-dung-cong-thuc-tinh-do-dai-trung-tuyen-tam-giac/
---

Trong phần "Hệ thức lượng trong tam giác" của sách giáo khoa lớp 10 Ban Khoa học Tự nhiên, các tác giả đã xây dựng công thức tính độ dài đường trung tuyến tam giác bằng phương pháp vectơ (như đã làm đối với định lí hàm số côsin). Đây là cách làm gọn và dễ hiểu. Tuy nhiên, còn có cách trình bày khác hợp lí hơn.

Trước tiên, chúng ta xem các tác giả viết:

> "Gọi $I$ là trung điểm cạnh $BC$. Ta có:
> $$\overrightarrow{CA} = \overrightarrow{IA} - \overrightarrow{IC}, \qquad \overrightarrow{BA} = \overrightarrow{IA} - \overrightarrow{IB}.$$
> Do đó:
> $$CA^2 + BA^2 = (\overrightarrow{IA} - \overrightarrow{IC})^2 + (\overrightarrow{IA} - \overrightarrow{IB})^2 = (\overrightarrow{IA} - \overrightarrow{IC})^2 + (\overrightarrow{IA} + \overrightarrow{IC})^2 = 2IA^2 + 2IC^2.$$
> Hay $b^2 + c^2 = 2m_a^2 + 2\left(\dfrac{a}{2}\right)^2$. Suy ra công thức đối với $m_a$."

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-04-trung-tuyen.svg' | relative_url }}" alt="Tam giác ABC với đường trung tuyến AI">
  <figcaption>Tam giác $ABC$ và trung điểm $I$ của cạnh $BC$</figcaption>
</figure>

Ở đây, theo tôi việc viết $\overrightarrow{CA}, \overrightarrow{BA}$ là chưa tự nhiên, vì học sinh thường viết $AC, AB$ hoặc $CA, AB$ (kiểu hoán vị vòng quanh). Mặt khác, mục đích là tìm $m_a$ còn bị "khuất". Theo tôi nghĩ, có thể trình bày theo $1$ trong $2$ cách sau đây:

### a) Cách 1

Gọi $I$ là trung điểm cạnh $BC$. Theo công thức trung điểm của đoạn thẳng: $2\overrightarrow{AI} = \overrightarrow{AB} + \overrightarrow{AC}$. Suy ra:
$$\begin{aligned}
4AI^2 &= AB^2 + AC^2 + 2\overrightarrow{AB} \cdot \overrightarrow{AC} \\
&= AB^2 + AC^2 + 2 \cdot \frac{1}{4}\left(|\overrightarrow{AB} + \overrightarrow{AC}|^2 - |\overrightarrow{AB} - \overrightarrow{AC}|^2\right) \\
&= AB^2 + AC^2 + \frac{1}{2}(4AI^2 - CB^2).
\end{aligned}$$

Do đó:
$$AI^2 = \frac{AB^2 + AC^2}{2} - \frac{BC^2}{4}, \quad \text{hay là } m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4}.$$

### b) Cách 2

Gọi $I$ là trung điểm cạnh $BC$. Ta có:
$$\begin{aligned}
BC^2 = \overrightarrow{BC}^2 = (\overrightarrow{AC} - \overrightarrow{AB})^2
&= AC^2 + AB^2 - 2\overrightarrow{AC} \cdot \overrightarrow{AB} \\
&= AC^2 + AB^2 - 2 \cdot \frac{1}{4}\left(|\overrightarrow{AC} + \overrightarrow{AB}|^2 - |\overrightarrow{AC} - \overrightarrow{AB}|^2\right) \\
&= AC^2 + AB^2 - \frac{1}{2}(4AI^2 - BC^2).
\end{aligned}$$

Suy ra:
$$AI^2 = \frac{AC^2 + AB^2}{2} - \frac{BC^2}{4}, \quad \text{hay là } m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4}.$$

Ở đây cách trình bày 1 tự nhiên và cho thấy rõ yếu tố cần tìm, còn cách trình bày 2 lại sử dụng đúng kĩ thuật chứng minh mà các tác giả đã dùng trước đó đối với định lí hàm số côsin. Hơn nữa cả $2$ cách nêu trên đều có tác dụng củng cố định nghĩa tích vô hướng của $2$ vectơ mà các tác giả đã đưa ra.

Cuối cùng xin có một đề nghị với các tác giả: Nên chăng việc đưa định lí hàm số sin lên trước, gắn việc xây dựng định lí hàm số côsin với việc xây dựng công thức tính độ dài trung tuyến tam giác như thứ tự đã trình bày trong những năm trước đây.
