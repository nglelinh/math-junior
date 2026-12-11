---
layout: thtt_article
title: "Giao điểm giữa Parabol và đường thẳng"
slug: "03-giao-diem-giua-parabol-va-duong-thang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đức Hảo"
issue: 204
month: "6"
year: 1994
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/204/03-giao-diem-giua-parabol-va-duong-thang/
---

Xét về sự tương quan giữa parabol $(P)$ và đường thẳng $(D)$ ai cũng biết giữa chúng có $3$ vị trí tương đối.

Bây giờ ta hãy tìm hiểu sâu hơn qua vấn đề cụ thể sau:

1. Với $(P): y = \dfrac{x^2}{2}$ và $(D)$ quay xung quanh điểm $I(0; 2)$ nhưng không trùng với trục tung, $(D)$ sẽ luôn luôn cắt $(P)$ tại hai điểm phân biệt $A$ và $B$.
2. Ta thử xét xem $\triangle OAB$ có gì đặc biệt không?
3. Và hãy nhìn xa hơn nữa, với $H$ và $K$ là hình chiếu của $A$ và $B$ trên trục hoành thì ta lại được $\triangle IHK$ cũng khá lí thú.

Với học sinh trung bình thì câu 1) có thể cảm nhận khá dễ dàng. Còn đối với các câu 2 và 3 thì học sinh khá giỏi lớp 9 phải tìm tòi đường lối chứng minh cũng khá vất vả.

Nhưng vấn đề lí thú ở bài toán trên là khi $(D)$ quay xung quanh $I(0; 2)$ thì hai tam giác $OAB$ và $IHK$ mới có tính chất đặc biệt đó. Còn nếu điểm $I$ có tọa độ khác thì chúng có được như thế không? Ta được bài toán tổng quát hơn: Với $(P): y = ax^2$ ($a \ne 0$) thì $I$ ở đâu?

### Bài toán tổng quát

*Trên cùng mặt phẳng tọa độ $xOy$, cho parabol $(P): y = ax^2$ và đường thẳng $(D)$ đi qua hai điểm $I(0; 1/a)$ và $M(m; 0)$ ($a \ne 0$ và tham số $m \ne 0$).*
1. *Chứng tỏ rằng $(P)$ cắt $(D)$ tại hai điểm $A$ và $B$.*
2. *Chứng minh $\triangle OAB$ vuông.*
3. *Gọi $H$ và $K$ là các hình chiếu của $A$ và $B$ trên trục $x'Ox$. Chứng minh $\triangle IHK$ vuông.*

Người viết xin trình bày lời giải theo cách giải của học sinh lớp 9.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-parabol-duong-thang.svg' | relative_url }}" alt="Đồ thị parabol y = ax^2 và đường thẳng (D) qua I(0; 1/a), M(m; 0)">
  <figcaption>Giao điểm $A, B$ của parabol $(P)$ và đường thẳng $(D)$ cùng hai tam giác vuông $OAB$ và $IHK$</figcaption>
</figure>

**Lời giải:**

**1) a)** Phương trình của $(D)$ có dạng $y = \alpha x + \beta$.
- $(D)$ qua $I(0; 1/a) \iff \dfrac{1}{a} = \alpha(0) + \beta$.
- $(D)$ qua $M(m; 0) \iff 0 = \alpha m + \beta$.

Ta có hệ phương trình

$$\begin{cases} \beta = \dfrac{1}{a} \\ \alpha m + \beta = 0 \end{cases} \iff \begin{cases} \beta = \dfrac{1}{a} \\ \alpha = -\dfrac{1}{am} \end{cases}$$

Vậy phương trình của $(D)$ là: $y = -\dfrac{1}{am}x + \dfrac{1}{a}$.

**b)** Tọa độ giao điểm của $(P)$ và $(D)$ là nghiệm của hệ phương trình

$$\begin{cases} y = ax^2 \\ y = -\dfrac{1}{am}x + \dfrac{1}{a} \end{cases}$$

Vậy hoành độ $x$ của giao điểm của $(P)$ và $(D)$ là nghiệm của phương trình:

$$ax^2 = -\frac{1}{am}x + \frac{1}{a} \iff a^2 m x^2 + x - m = 0 \qquad (*)$$

Ta được: $\Delta = 1 + 4a^2 m^2$.

Nhận thấy $1 + 4a^2 m^2 > 0 \iff \Delta > 0$. Vậy $(D)$ luôn cắt $(P)$ tại hai điểm phân biệt.

**2)** Tích các hệ số góc của hai đường thẳng $OA$ và $OB$ là:

$$\frac{y_A}{x_A} \cdot \frac{y_B}{x_B} = \frac{ax_A^2 \cdot ax_B^2}{x_A \cdot x_B} = a^2 x_A x_B = a^2\left(-\frac{m}{a^2 m}\right) = -1.$$

Vậy $OA \perp OB$ hay $\triangle OAB$ vuông tại $O$.

**3)** Hệ số góc của đường thẳng $IH$:

$$\frac{y_I - y_H}{x_I - x_H} = \frac{\dfrac{1}{a}}{-x_A} = \frac{1}{-ax_A} \qquad (\text{vì } x_I = 0,\; x_H = x_A).$$

Tương tự, hệ số góc của đường thẳng $IK$ là $\dfrac{1}{-ax_B}$.

Tích hệ số góc của hai đường thẳng này là:

$$\frac{1}{a^2 x_A x_B} = \frac{1}{-1} = -1.$$

Vậy $IH \perp IK$ hay $\triangle IHK$ vuông tại $I$.

### Chú thích

1. Ta không giải phương trình $(*)$ để tìm riêng rẽ từng nghiệm (hoành độ của $A$ và $B$) sẽ rắc rối vô ích mà áp dụng ngay định lí Viète vào phương trình $(*)$ để có được $x_A x_B = \dfrac{-m}{a^2 m} = -\dfrac{1}{a^2}$. Thiển nghĩ đây cũng là một bài tập khá lí thú để rèn luyện óc tổng hợp đối với phương trình bậc hai.
2. Sau khi đã chứng minh được câu 1), các bạn có thể tự tập dượt để chứng minh tương tự cho câu 3).

### Kết luận

Qua bài toán tổng quát trên chắc các bạn đã thấy vai trò của điểm $I$ rồi. Tọa độ của $I(0; 1/a)$ tùy thuộc vào hệ số $a$ của $(P)$. Xin các bạn tự đặt cho điểm này một tên riêng vậy (tiêu điểm của $(P)$ được chăng?) *(Lưu ý: Tiêu điểm hình học của parabol $y = ax^2$ thực chất nằm ở $\big(0; \frac{1}{4a}\big)$.)* Và đến đây chắc các bạn cũng đã thấy được cái đặc trưng khá lí thú của đường thẳng đi qua điểm cố định $I(0; 1/a)$ trên trục đối xứng của $(P)$ rồi.
