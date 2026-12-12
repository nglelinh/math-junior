---
layout: thtt_article
title: "Ứng dụng phần mềm GeoGebra sáng tác một số bài toán giải tích"
slug: "04-ung-dung-phan-mem-geogebra-sang-tac-mot-so-bai-toan-giai-tich"
section: "Diễn đàn dạy học toán"
author: "Dương Thị Xuân An (GV THPT chuyên Bến Tre, tỉnh Bến Tre)"
issue: 543
month: 9
year: 2022
magazine_pages: "12–20"
pages: "12–20"
lang: vi
permalink: /thtt/543/04-ung-dung-phan-mem-geogebra-sang-tac-mot-so-bai-toan-giai-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Hiện nay trong việc nghiên cứu và soạn giảng của một giáo viên toán, GeoGebra luôn đồng hành và hỗ trợ hiệu quả thông qua sự kết hợp khéo léo giữa tư duy kiến thức chuyên môn và kỹ năng sử dụng phần mềm toán, giúp cho chất lượng dạy và học ngày càng nâng cao. Đặc biệt, việc khai thác các ứng dụng của GeoGebra thực sự giúp cho giáo viên toán THPT dễ dàng sáng tác hàng loạt câu trắc nghiệm ở mức độ vận dụng hoặc vận dụng cao với chất lượng tương đồng. Nhờ đó, giúp cho việc đánh giá kết quả học tập bộ môn toán của học sinh được khách quan và công bằng, đáp ứng được một số mục tiêu dạy học của Bộ Giáo dục và Đào tạo. Sau đây là một số dạng toán và thí dụ minh họa cho ý tưởng trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/photo-04-geogebra-ui.webp' | relative_url }}" alt="Hình 1. Giao diện của GeoGebra 5">
  <figcaption>Hình 1. Giao diện của GeoGebra 5</figcaption>
</figure>

## Dạng 1. Sử dụng chức năng tịnh tiến theo vectơ

- **Biểu tượng trên thanh công cụ:** Tịnh tiến theo vec-tơ (**Translate by Vector**).
- **Câu lệnh:** `Translate(<Object>,<Vector>)`
- **Thao tác lệnh:**
  - *Bước 1:* Chọn biểu tượng tịnh tiến theo vec-tơ.
  - *Bước 2:* Chọn đối tượng cần tịnh tiến.
  - *Bước 3:* Chọn vec-tơ tịnh tiến.

**Thí dụ 1.** *Cho hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = |x^2 - 1|,\ y = \dfrac{5}{3}|x| + 3$. Diện tích hình $(H)$ là*
- **A.** $\dfrac{55}{3}$. *(Đáp án đúng)*
- **B.** $\dfrac{59}{3}$.
- **C.** $\dfrac{55}{6}$.
- **D.** $\dfrac{59}{6}$.

**Lời giải.** Đồ thị như hình vẽ:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-2.svg' | relative_url }}" alt="Hình 2. Đồ thị hình phẳng (H) trong Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Diện tích cần tìm là
$$S = 2\int_0^3 \left|\frac{5}{3}x + 3 - |x^2 - 1|\right|dx = \frac{55}{3}.$$

**Sáng tác bài mới từ Thí dụ 1.**
- Nhập vectơ tịnh tiến $\vec{u}\ (\vec{u} \ne \vec{0})$. Chẳng hạn $\vec{u} = (8; 1)$.
- Tịnh tiến hình phẳng $(H)$ theo $\vec{u}$, được hình phẳng $(H')$.
- Do tính chất của phép tịnh tiến nên diện tích của $(H')$ bằng diện tích của $(H)$.
- **Phát biểu đề bài mới:** Cho hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = |x^2 - 16x + 63| + 1$ và $y = \dfrac{5}{3}|x - 8| + 4$. Diện tích hình $(H)$ là
  - **A.** $\dfrac{55}{9}$.
  - **B.** $\dfrac{55}{3}$. *(Đáp án đúng)*
  - **C.** $\dfrac{55}{6}$.
  - **D.** $\dfrac{59}{6}$.
- Minh họa đồ thị qua phép tịnh tiến theo $\vec{u} = (8; 1)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-3.svg' | relative_url }}" alt="Hình 3. Minh họa đồ thị qua phép tịnh tiến theo vectơ u = (8; 1)">
  <figcaption>Hình 3</figcaption>
</figure>

*Nhận xét.* Bằng cách thay tọa độ của vec-tơ tịnh tiến $\vec{u}$ rồi thực hiện quy trình như trên, ta nhanh chóng thu được hàng loạt các bài toán cùng dạng.

**Thí dụ 2.** *Tính diện tích hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = x^2,\ y = \dfrac{1}{27}x^2$ và $y = \dfrac{27}{x}$.*
- **A.** $27\ln 6 - \dfrac{26}{3}$.
- **B.** $27\ln 6$.
- **C.** $27\ln 3$. *(Đáp án đúng)*
- **D.** $27\ln 3 - \dfrac{26}{3}$.

**Lời giải.** Đồ thị như hình vẽ:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-4.svg' | relative_url }}" alt="Hình 4. Đồ thị hình phẳng (H) trong Thí dụ 2">
  <figcaption>Hình 4</figcaption>
</figure>

Diện tích cần tìm là
$$S = \int_0^3 \left(x^2 - \frac{1}{27}x^2\right)dx + \int_3^9 \left(\frac{27}{x} - \frac{1}{27}x^2\right)dx = 27\ln 3.$$

**Sáng tác bài mới từ Thí dụ 2.**
- Nhập vectơ tịnh tiến $\vec{u}\ (\vec{u} \ne \vec{0})$. Chẳng hạn $\vec{u} = (14; -5)$.
- Tịnh tiến hình phẳng $(H)$ theo $\vec{u}$ được hình phẳng $(H')$.
- Do tính chất của phép tịnh tiến nên diện tích của $(H')$ bằng diện tích của $(H)$.
- **Phát biểu đề bài mới:** Tính diện tích hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = x^2 - 28x + 191,\ y = \dfrac{1}{27}x^2 - \dfrac{28}{27}x + \dfrac{61}{27}$ và $y = \dfrac{-5x + 97}{x - 14}$.
  - **A.** $27\ln 6 - \dfrac{26}{3}$.
  - **B.** $27\ln 6$.
  - **C.** $27\ln 3 - \dfrac{26}{3}$.
  - **D.** $27\ln 3$. *(Đáp án đúng)*
- Minh họa đồ thị qua phép tịnh tiến:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-5.svg' | relative_url }}" alt="Hình 5. Minh họa đồ thị Thí dụ 2 qua phép tịnh tiến theo vectơ u = (14; -5)">
  <figcaption>Hình 5</figcaption>
</figure>

*Nhận xét.* Bằng cách thay tọa độ của vectơ tịnh tiến $\vec{u}$ rồi thực hiện quy trình như trên, ta nhanh chóng thu được hàng loạt các bài toán cùng dạng.

## Dạng 2. Sử dụng chức năng đối xứng tâm

- **Biểu tượng trên thanh công cụ:** Đối xứng qua tâm (**Reflect about Point**).
- **Câu lệnh:** `Reflect(<Object>,<Point>)`
- **Thao tác lệnh:**
  - *Bước 1:* Chọn biểu tượng đối xứng qua tâm.
  - *Bước 2:* Chọn đối tượng cần đối xứng qua tâm.
  - *Bước 3:* Chọn tâm đối xứng.

**Thí dụ 3.** *Cho hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = x^4 - 2x^3 - x^2 + x$ và $y = -x$. Diện tích hình $(H)$ là*
- **A.** $\dfrac{49}{30}$. *(Đáp án đúng)*
- **B.** $\dfrac{19}{10}$.
- **C.** $\dfrac{47}{30}$.
- **D.** $\dfrac{17}{10}$.

**Lời giải.** Phương trình hoành độ giao điểm giữa hai đồ thị hàm số:
$$x^4 - 2x^3 - x^2 + x = -x \Leftrightarrow \left[\begin{aligned} &x = -1 \\ &x = 0 \\ &x = 1 \\ &x = 2. \end{aligned}\right.$$

Diện tích cần tìm là
$$S = \int_{-1}^2 \left|x^4 - 2x^3 - x^2 + x - (-x)\right|dx = \frac{49}{30}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-6.svg' | relative_url }}" alt="Hình 6. Đồ thị hình phẳng (H) trong Thí dụ 3">
  <figcaption>Hình 6</figcaption>
</figure>

**Sáng tác bài mới từ Thí dụ 3.**
- Nhập tâm đối xứng $I$. Chẳng hạn $I = (4; 1)$.
- Lấy đối xứng hình phẳng $(H)$ qua tâm $I$ (bằng cách lấy đối xứng đồ thị các hàm số $y = x^4 - 2x^3 - x^2 + x$ và $y = -x$ qua $I$), được hình phẳng $(H')$. Khi đó trên cửa sổ đại số (Algebra) sẽ hiển thị các hàm số $y = -(x - 8)^4 - 2(x - 8)^3 + (x - 8)^2 + (x - 8) + 2$ và $y = -x + 10$ có đồ thị là ảnh của đồ thị các hàm số $y = x^4 - 2x^3 - x^2 + x$ và $y = -x$ qua phép đối xứng tâm $I$.
- Do tính chất của phép đối xứng tâm nên diện tích của $(H')$ bằng diện tích $(H)$.
- **Phát biểu đề bài mới:** Cho hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = -x^4 + 30x^3 - 335x^2 + 1649x - 3014$, $y = -x + 10$. Diện tích hình $(H)$ là
  - **A.** $\dfrac{19}{10}$.
  - **B.** $\dfrac{49}{30}$. *(Đáp án đúng)*
  - **C.** $\dfrac{47}{30}$.
  - **D.** $\dfrac{17}{10}$.
- Minh họa đồ thị qua phép đối xứng tâm $I = (4; 1)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-7.svg' | relative_url }}" alt="Hình 7. Minh họa đồ thị qua phép đối xứng tâm I = (4; 1)">
  <figcaption>Hình 7</figcaption>
</figure>

*Nhận xét.* Bằng cách thay tọa độ của tâm đối xứng $I$ rồi thực hiện quy trình như trên, ta nhanh chóng thu được hàng loạt các bài toán cùng dạng.

**Thí dụ 4.** *Diện tích hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = \dfrac{1}{2}(x - 4)^3 - 2x + 11$, $y = -\dfrac{1}{3}(x - 3)^3 + 2x$ và các đường thẳng $x = 2,\ x = 5$ là*
- **A.** $\dfrac{49}{30}$.
- **B.** $\dfrac{19}{10}$.
- **C.** $\dfrac{77}{8}$. *(Đáp án đúng)*
- **D.** $\dfrac{17}{10}$.

**Lời giải.** Diện tích cần tìm là
$$S = \int_2^5 \left|-\frac{1}{3}(x - 3)^3 + 2x - \left(\frac{1}{2}(x - 4)^3 - 2x + 11\right)\right|dx = \frac{77}{8}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-8.svg' | relative_url }}" alt="Hình 8. Minh họa đồ thị Thí dụ 4">
  <figcaption>Hình 8</figcaption>
</figure>

**Sáng tác bài mới từ Thí dụ 4.**
- Nhập tâm đối xứng $I$. Chẳng hạn $I = (8; 5)$.
- Lấy đối xứng hình phẳng $(H)$ qua tâm $I$ được hình phẳng $(H')$. Khi đó, trên cửa sổ đại số (Algebra) hiển thị các hàm số $f_1(x) = -\dfrac{1}{3}(x - 13)^3 + 2x - 22$, $g_1(x) = \dfrac{1}{2}(x - 12)^3 - 2x + 31$ lần lượt có đồ thị là ảnh của đồ thị các hàm số $f(x) = -\dfrac{1}{3}(x - 3)^3 + 2x$, $g(x) = \dfrac{1}{2}(x - 4)^3 - 2x + 11$, và cũng hiển thị các phương trình $x = 14,\ x = 11$ lần lượt là phương trình các đường thẳng ảnh của các đường thẳng $x = 2,\ x = 5$ qua phép đối xứng tâm $I$.
- Do tính chất của phép đối xứng tâm nên diện tích của $(H')$ bằng diện tích $(H)$.
- **Phát biểu đề bài mới:** Cho hình phẳng $(H)$ giới hạn bởi đồ thị các hàm số $y = -\dfrac{1}{3}(x - 13)^3 + 2x - 22$, $y = \dfrac{1}{2}(x - 12)^3 - 2x + 31$ và các đường $x = 11,\ x = 14$. Diện tích hình $(H)$ là
  - **A.** $\dfrac{49}{30}$.
  - **B.** $\dfrac{19}{10}$.
  - **C.** $\dfrac{17}{10}$.
  - **D.** $\dfrac{77}{8}$. *(Đáp án đúng)*
- Minh họa đồ thị qua phép đối xứng qua $I = (8; 5)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-9.svg' | relative_url }}" alt="Hình 9. Minh họa đồ thị Thí dụ 4 qua phép đối xứng tâm I = (8; 5)">
  <figcaption>Hình 9</figcaption>
</figure>

*Nhận xét.* Bằng cách thay tọa độ của tâm đối xứng $I$ rồi thực hiện quy trình như trên, ta nhanh chóng thu được hàng loạt các bài toán cùng dạng.

*Chú ý.* Có thể dùng câu lệnh `Simplify` để khai triển, rút gọn các đa thức $f_1, g_1$ ta được biểu thức thu gọn và diễn đạt trong đề bài toán mới:
$$f_1(x) = -\frac{1}{3}x^3 + 13x^2 - 167x + \frac{2131}{3},\qquad g_1(x) = \frac{1}{2}x^3 - 18x^2 + 214x - 833.$$

## Dạng 3. Sử dụng lệnh đa thức nội suy để mô phỏng đồ thị hàm số

Trong nhiều trường hợp, ta chỉ cần quan tâm đến một số thuộc tính nào đó của đồ thị hàm số khi biết đồ thị đó đi qua một số hữu hạn điểm (mà không biết cụ thể công thức hàm số) thì ta có thể ứng dụng chức năng nội suy đa thức của GeoGebra để mô phỏng tương đối đồ thị hàm số đó. Chẳng hạn, ta cần nội suy đa thức khi biết đồ thị của nó đi qua $6$ điểm $A, B, C, D, E, F$ (trong đó có $2$ điểm được đề bài cho cụ thể là và $4$ điểm còn lại do ta ước lượng) thì ta thực hiện như sau:
- **Câu lệnh:** `Polynomial(<List of Point>)`
- **Thao tác lệnh:**
  - *Bước 1:* Nhập tọa độ $6$ điểm $A, B, C, D, E, F$.
  - *Bước 2:* Dùng câu lệnh để vẽ đồ thị hàm số đi qua $6$ điểm $A, B, C, D, E, F$ theo cú pháp `Polynomial(A,B,C,D,E,F)`.
  - *Bước 3:* Vào thiết lập để chỉnh thuộc tính của đồ thị.

*Chú ý.* Khi ta ước lượng tọa độ các điểm mà đồ thị hàm số đi qua càng gần với giá trị thực sự của tọa độ các điểm đó và đa thức nội suy càng nhiều nút thì tất nhiên GeoGebra sẽ mô phỏng càng chính xác đồ thị hàm số đã cho.

Đôi khi, chúng ta muốn mô phỏng đồ thị hàm số dựa theo phiên bản đề đã cho trước (chẳng hạn từ đề minh họa, đề tham khảo thi THPT Quốc gia của Bộ Giáo dục và Đào tạo) để thuận lợi hơn trong việc soạn giảng và phát triển đề. Khi đó, ứng dụng chức năng nội suy đa thức của GeoGebra thực sự là một sự lựa chọn thích hợp và tuyệt vời.

**Thí dụ 5 (Câu 46, Đề minh họa 2020, Bộ Giáo dục – Đào tạo).** *Cho hàm số bậc bốn $y = f(x)$ có đồ thị như hình dưới đây.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-10.svg' | relative_url }}" alt="Hình 10. Đồ thị hàm số bậc bốn y = f(x) trong Thí dụ 5">
  <figcaption>Hình 10</figcaption>
</figure>

*Số điểm cực trị của hàm số $g(x) = f(x^3 + 3x^2)$ là*
- **A.** $5$.
- **B.** $3$.
- **C.** $7$. *(Đáp án đúng)*
- **D.** $11$.

Ta thực hiện nội suy đa thức $f(x)$ theo quy trình nói trên để được đồ thị mô phỏng:
- Trên hình vẽ, ta biết chính xác tọa độ $2$ điểm và ta gọi là $C \equiv O(0; 0),\ E(4; 0)$.
- Ta ước lượng thêm $4$ điểm là $A(-2; 0),\ B(-1; -1{,}5),\ D(2; 2)$ và $F(5; 0)$.
- Nhập tọa độ $6$ điểm trên và thực hiện câu lệnh `Polynomial(A,B,C,D,E,F)`.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/photo-04-geogebra-interp.webp' | relative_url }}" alt="Hình 11. Mô phỏng đa thức nội suy trên GeoGebra">
  <figcaption>Hình 11</figcaption>
</figure>

**Lời giải.** Xét hàm số $u = x^3 + 3x^2$, ta có:
$$u' = 3x^2 + 6x = 0 \Leftrightarrow \left[\begin{aligned} &x = -2 \\ &x = 0. \end{aligned}\right.$$

Bảng biến thiên của $u = x^3 + 3x^2$:

| $x$ | $-\infty$ | | $-2$ | | $0$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $u'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $u$ | $-\infty$ | $\nearrow$ | $4$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

Xét hàm số $g(x) = f(x^3 + 3x^2)$, ta có:
$$g'(x) = (3x^2 + 6x)f'(x^3 + 3x^2) = 0 \Leftrightarrow \left[\begin{aligned} &3x^2 + 6x = 0 \\ &f'(x^3 + 3x^2) = 0. \end{aligned}\right.$$

Phương trình $3x^2 + 6x = 0$ có hai nghiệm phân biệt $x_1 = -2,\ x_2 = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-12.svg' | relative_url }}" alt="Hình 12. Đồ thị hàm số y = f'(x) với các nghiệm t1, t2, t3">
  <figcaption>Hình 12</figcaption>
</figure>

Từ đồ thị hàm số $y = f'(x)$, suy ra phương trình:
$$f'(x^3 + 3x^2) = 0 \Leftrightarrow \left[\begin{aligned} &x^3 + 3x^2 = t_1 \in (-\infty; 0) & (1) \\ &x^3 + 3x^2 = t_2 \in (0; 4) & (2) \\ &x^3 + 3x^2 = t_3 \in (4; +\infty) & (3). \end{aligned}\right.$$

Dựa vào bảng biến thiên của hàm số $u = x^3 + 3x^2$, ta thấy:
- $(1)$ có $1$ nghiệm duy nhất là $x_3$ với $x_3 < -2$;
- $(2)$ có $3$ nghiệm phân biệt là $x_4, x_5, x_6$ với $x_4 > x_3,\ -2 < x_5 < 0,\ x_6 > 0$;
- $(3)$ có $1$ nghiệm duy nhất $x_7$ với $x_7 > x_6$.

Suy ra $g'(x) = 0$ có $7$ nghiệm phân biệt $x_1, x_2, \ldots, x_7$ và $g'(x)$ đổi dấu qua các nghiệm này nên hàm số $g(x)$ có $7$ điểm cực trị.

*Nhận xét.* Nhờ chức năng nội suy hàm số của GeoGebra, ta mô phỏng được đồ thị hàm số và thực hiện một số thao tác phụ trên đồ thị nhằm minh họa trực quan cho lời giải bài toán. Khi sáng tác những bài toán giải tích trắc nghiệm vận dụng cao, ta có thể ứng dụng chức năng nội suy đa thức của GeoGebra vào các bài toán tổng hợp nhiều kiến thức như tính đơn điệu hàm số, ứng dụng tích phân tính diện tích hình phẳng, bất đẳng thức... mà không cần biết chính xác công thức hàm số đó. Chẳng hạn, ý tưởng sau đây để sáng tác thí dụ 6.

**Ý tưởng sáng tác Thí dụ 6.**
- Chọn ít nhất $4$ điểm thẳng hàng có tọa độ nguyên. Chẳng hạn $4$ điểm thẳng hàng lần lượt có tọa độ $(-1; -3),\ (1; -1),\ (3; 1),\ (5; 3)$ và các điểm phụ có tọa độ là $(0; 1),\ (2; -1)$.
- Nội suy hàm đa thức có đồ thị đi qua $6$ điểm trên, được đồ thị $f'(x)$.
- Vẽ đường thẳng đi qua $2$ trong $4$ điểm thẳng hàng đã chọn, gọi phương trình đường thẳng là $y = h'(x)$.
- Lập phương trình $g(x) = 2f(x) - 2h(x) + C$, $C$ là hằng số.
- Phát biểu đề bài Thí dụ 6.

**Thí dụ 6.** *Cho hàm số $y = f(x)$. Đồ thị của hàm số $y = f'(x)$ như hình vẽ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-13.svg' | relative_url }}" alt="Hình 13. Đồ thị hàm số y = f'(x) trong Thí dụ 6">
  <figcaption>Hình 13</figcaption>
</figure>

*Đặt $g(x) = 2f(x) - x^2 + 4x + 2$. Mệnh đề nào dưới đây là đúng?*
- **A.** $g(5) > g(3) > g(1) > g(-1)$.
- **B.** $g(1) > g(5) > g(-1) > g(3)$.
- **C.** $g(5) > g(1) > g(3) > g(-1)$. *(Đáp án đúng)*
- **D.** Kết quả khác.

**Lời giải.** Ta có:
$$g'(x) = 2f'(x) - 2(x - 2) = 0 \Leftrightarrow \left[\begin{aligned} &x = -1 \\ &x = 1 \\ &x = 3 \\ &x = 5. \end{aligned}\right.$$

Đặt $h'(x) = x - 2$, suy ra $h(x) = \dfrac{x^2}{2} - 2x + C$; $C$ là hằng số và $g(x) = 2f(x) - 2h(x)$.

Vẽ đường thẳng $(d): y = x - 2$ cùng hệ trục với đồ thị của $f'(x)$ tạo thành hình phẳng gồm $3$ phần có diện tích lần lượt là $S_1, S_2, S_3$ như hình bên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-04-14.svg' | relative_url }}" alt="Hình 14. Đồ thị f'(x) và đường thẳng y = x - 2 tạo thành các miền S1, S2, S3">
  <figcaption>Hình 14</figcaption>
</figure>

Dựa vào đồ thị, ta có bảng biến thiên:

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $3$ | | $5$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $g(-1)$ | $\nearrow$ | $g(1)$ | $\searrow$ | $g(3)$ | $\nearrow$ | $g(5)$ | $\searrow$ | $-\infty$ |

Từ bảng biến thiên, ta có:
$$\begin{cases} g(5) > g(-1),\ g(3) \\ g(1) > g(-1),\ g(3) \end{cases} \quad (4).$$

Mặt khác, từ hình vẽ ta thấy $S_1, S_3 > S_2$:
$$\Leftrightarrow \begin{cases} \displaystyle\int_{-1}^1 (f'(x) - h'(x))\,dx > -\int_1^3 (f'(x) - h'(x))\,dx \\ \displaystyle\int_3^5 (f'(x) - h'(x))\,dx > -\int_1^3 (f'(x) - h'(x))\,dx \end{cases} \Leftrightarrow \begin{cases} g(x)\Big|_{-1}^1 > -g(x)\Big|_1^3 \\ g(x)\Big|_3^5 > -g(x)\Big|_1^3 \end{cases}$$
$$\Leftrightarrow \begin{cases} g(1) - g(-1) > -g(3) + g(1) \\ g(5) - g(3) > -g(3) + g(1) \end{cases} \Leftrightarrow \begin{cases} g(3) > g(-1) \\ g(5) > g(1) \end{cases} \quad (5).$$

Từ $(4)$ và $(5)$, suy ra:
$$g(5) > g(1) > g(3) > g(-1).$$

*Nhận xét.* Có thể sử dụng đồ thị ở **Thí dụ 3** để sáng tác bài tương tự **Thí dụ 6**.

Phần mềm GeoGebra còn nhiều ứng dụng thú vị trong các bài toán *"Ứng dụng tích phân tính thể tích vật thể tròn xoay"* sẽ được trình bày trong bài viết ở các số sau.
