---
layout: thtt_article
title: "Sáng tạo từ một bài toán"
slug: 02-sang-tao-tu-mot-bai-toan
section: "Dành cho THCS"
author: "Nguyễn Khánh Nguyên (3/29E, Đà Nẵng, Hải Phòng)"
issue: 494
month: "08"
year: 2018
magazine_pages: "5, 9"
pages: [7, 11]
lang: vi
permalink: /thtt/494/02-sang-tao-tu-mot-bai-toan/
---

Có nhiều con đường để tạo ra một bài toán mới. Khi gặp một bài toán hay, nhiều bạn làm toán chắc cũng thắc mắc như tôi: Tại sao họ lại nghĩ ra được bài toán đó nhỉ? Ở bài viết này tôi xin nêu một cách (con đường) đề xuất các bài toán mới từ một bài toán đơn giản. Ta hãy bắt đầu từ bài toán sau:

**BÀI TOÁN MỞ ĐẦU.** *Cho tam giác $ABC$ có $\widehat{A} > \widehat{B}$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{CAD} = \widehat{B}$. Tính độ dài các đoạn thẳng $AD$ và $BD$ theo các cạnh của tam giác $ABC$, với quy ước $BC = a$, $AC = b$, $AB = c$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-01-sang-tao-tam-giac.svg' | relative_url }}" alt="Tam giác ABC có điểm D trên BC sao cho góc CAD bằng góc B">
<figcaption>Hình vẽ Bài toán mở đầu.</figcaption>
</figure>

**Lời giải.** Ta có $\triangle CAD \backsim \triangle CBA$ (g.g)

$$\Rightarrow \frac{CD}{CA} = \frac{CA}{CB} = \frac{AD}{AB}$$

$$\Rightarrow AD = \frac{CA \cdot AB}{CB} = \frac{bc}{a} \quad (1)$$

$$\Rightarrow CD = \frac{CA^2}{CB} = \frac{b^2}{a} \quad (2) \quad \text{và} \quad BD = a - \frac{b^2}{a}. \quad (3)$$

Bây giờ ta sẽ đề xuất các bài toán mới dựa vào tam giác $ADB$ nếu biết quan hệ về các cạnh của tam giác này.

1) Cho tam giác $ADB$ cân tại $D \Leftrightarrow \widehat{A_2} = \widehat{B} \Leftrightarrow \widehat{A} = 2\widehat{B}$. Khi đó từ các kết quả (1), (2) và (3) ta có:

$$DA = DB \Leftrightarrow \frac{bc}{a} = a - \frac{b^2}{a} \Leftrightarrow a^2 = b^2 + bc.$$

Từ đó ta có bài toán quen thuộc sau:

**BÀI TOÁN 1.** *Chứng minh rằng trong tam giác $ABC$ có: $\widehat{A} = 2\widehat{B} \Leftrightarrow a^2 = b^2 + bc$.*

2) Cho tam giác $ADB$ cân tại $B$

$$\Leftrightarrow \widehat{A_2} = 90^\circ - \frac{\widehat{B}}{2} \Leftrightarrow \widehat{A_2} + \widehat{A_1} = 90^\circ - \frac{\widehat{B}}{2} + \widehat{B}.$$

Hay $\widehat{A} = 90^\circ + \dfrac{\widehat{B}}{2}$. Khi đó:

$$BD = BA \Leftrightarrow a - \frac{b^2}{a} = c \Leftrightarrow a^2 = b^2 + ac.$$

Từ đó ta có bài toán sau:

**BÀI TOÁN 2.** *Chứng minh rằng trong tam giác $ABC$ có: $\widehat{A} = 90^\circ + \dfrac{\widehat{B}}{2} \Leftrightarrow a^2 = b^2 + ac$.*

(Chú ý rằng: $\widehat{A} = 90^\circ + \dfrac{\widehat{B}}{2} \Leftrightarrow 3\widehat{B} + 2\widehat{C} = 180^\circ$).

Để ý rằng tam giác $ADB$ không thể cân tại $A$, vì khi đó $\widehat{D_2} = \widehat{B} = \widehat{A_1}$ là điều không thể có được!

3) Bây giờ cho tam giác $ADB$ vuông tại $A$, nghĩa là $\widehat{A_2} = 90^\circ$ hay $\widehat{A} = 90^\circ + \widehat{B}$. Khi đó

$$BD^2 = BA^2 + AD^2 \Leftrightarrow \left(a - \frac{b^2}{a}\right)^2 = c^2 + \frac{b^2c^2}{a^2} \Leftrightarrow (a^2 - b^2)^2 = c^2(a^2 + b^2).$$

Từ đó ta có bài toán sau:

**BÀI TOÁN 3.** *Chứng minh rằng trong tam giác $ABC$ có:*

$$\widehat{A} = 90^\circ + \widehat{B} \Leftrightarrow (a^2 - b^2)^2 = c^2(a^2 + b^2).$$

4) Cho tam giác $ADB$ vuông tại $D$. Khi đó $\widehat{A} = \widehat{A_1} + \widehat{A_2} = \widehat{B} + \widehat{A_2} = 90^\circ$, ta gặp lại định lý Pythagore quen thuộc. Để ý rằng tam giác $ADB$ không thể vuông tại $B$, vì khi đó góc $A$ sẽ là góc tù!

5) Bây giờ từ kết quả bài toán 1, cho tam giác $ADB$ có $\widehat{A_2} = 2\widehat{B} \Leftrightarrow \widehat{A} = 3\widehat{B}$, khi đó theo bài toán 1 ta có:

$$BD^2 = AD^2 + AD \cdot AB \Leftrightarrow \left(a - \frac{b^2}{a}\right)^2 = \frac{b^2c^2}{a^2} + \frac{bc^2}{a}$$

$$\Leftrightarrow (a^2 - b^2)^2 = bc^2(b + a) \Leftrightarrow (a - b)^2(a + b) = bc^2.$$

Từ đó ta có bài toán sau:

**BÀI TOÁN 4.** *Chứng minh rằng trong tam giác $ABC$ có: $\widehat{A} = 3\widehat{B} \Leftrightarrow (a - b)^2(a + b) = bc^2$.*

6) Cho tam giác $ADB$ có $\widehat{B} = 2\widehat{A_2} \Leftrightarrow \widehat{A} = \dfrac{3}{2}\widehat{B}$. Khi đó theo bài toán 1 ta có:

$$AD^2 = BD^2 + BD \cdot AB$$

$$\Leftrightarrow \frac{b^2c^2}{a^2} = \left(a - \frac{b^2}{a}\right)^2 + \left(a - \frac{b^2}{a}\right)c$$

$$\Leftrightarrow b^2c^2 = (a^2 - b^2)^2 + ac(a^2 - b^2)$$

$$\Leftrightarrow b^2c^2 = (a^2 - b^2)(a^2 - b^2 + ac).$$

Từ đó ta có bài toán sau:

**BÀI TOÁN 5.** *Chứng minh rằng trong tam giác $ABC$ có:*

$$\widehat{A} = \frac{3}{2}\widehat{B} \Leftrightarrow b^2c^2 = (a^2 - b^2)(a^2 - b^2 + ac).$$

Tương tự như vậy, dựa vào kết quả bài toán 4, ta cho tam giác $ADB$ có $\widehat{A_2} = 3\widehat{B}$ hoặc $\widehat{B} = 3\widehat{A_2}$, ... ta lại nhận được các bài toán mới với các kết quả phức tạp hơn. Cứ dựa vào kết quả đã có đối với tam giác $ABC$, đem áp dụng vào tam giác $ADB$ ta lại có một bài toán mới. Đây là một cách tạo ra các bài toán mới từ một bài toán đã biết, rất mong các bạn tham khảo, vận dụng. Chúc các bạn thành công!
