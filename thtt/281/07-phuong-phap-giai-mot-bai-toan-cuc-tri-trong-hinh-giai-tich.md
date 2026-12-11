---
layout: thtt_article
title: "Phương pháp giải một bài toán cực trị trong hình giải tích"
slug: "07-phuong-phap-giai-mot-bai-toan-cuc-tri-trong-hinh-giai-tich"
section: "Diễn đàn dạy và học toán"
author: "Hoàng Hoa Trại (GV trường THPT Lê Khiết – Quảng Ngãi)"
issue: 281
month: "11"
year: 2000
magazine_pages: "10–11, 5"
pages: "10–11, 5"
lang: vi
permalink: /thtt/281/07-phuong-phap-giai-mot-bai-toan-cuc-tri-trong-hinh-giai-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Bài viết này xin giới thiệu với bạn đọc phương pháp giải một bài toán cực trị quen thuộc trong hình giải tích. Phương pháp này không hoàn toàn khác với phương pháp thông thường mà nhiều bạn đã biết. Tuy nhiên, so với phương pháp thông thường, việc tính toán đơn giản hơn rất nhiều. Xin bắt đầu với thí dụ thứ nhất.

**Bài toán 1.** Cho hai điểm $A(1, 2)$; $B(0, -1)$ và đường thẳng $d$ có phương trình tham số:
$$\begin{cases} x = t \\ y = 2t + 1 \end{cases}$$
Tìm $M$ thuộc $d$ sao cho:
a) $(MA + MB)$ nhỏ nhất.
b) $|MA - MB|$ lớn nhất.

Trong hình học phẳng ta biết:

- Nếu $A, B$ nằm về hai phía đối với $d$ thì: $(MA + MB)\min \iff M = AB \cap d$.
- Nếu $A, B$ nằm về một phía đối với $d$ và $B'$ là điểm đối xứng của $B$ qua $d$ thì: $(MA + MB)\min \iff M = AB' \cap d$.
- Nếu $A, B$ nằm về một phía đối với $d$ mà $AB$ cắt $d$ thì: $|MA - MB|\max \iff M = AB \cap d$.
- Nếu $A, B$ nằm về hai phía đối với $d$ và $B''$ là điểm đối xứng của $B$ qua $d$ mà $AB''$ cắt $d$ thì: $|MA - MB|\max \iff M = AB'' \cap d$.

Dựa vào kết quả đã biết trong hình học phẳng, ta có thể giải được bài toán 1. Tuy nhiên việc tính toán sẽ khá phức tạp. Cụ thể là:

- Nếu phương trình của $d$ được cho dưới dạng tham số thì ta buộc phải chuyển về dạng tổng quát để có thể kiểm tra được $A$ và $B$ nằm về một phía hay hai phía đối với $d$.
- Nếu phải tìm tọa độ điểm $B'$ (trong câu a) hoặc $B''$ (trong câu b) thì việc tính toán còn phức tạp hơn nữa.

Để khắc phục tình trạng trên, tôi xin đưa ra một lời giải mới.

**a)** Vì $M \in d$ nên $M$ có tọa độ $(t, 2t + 1)$. Khi đó ta có:
$$\begin{aligned}
MA + MB &= \sqrt{(t - 1)^2 + (2t - 1)^2} + \sqrt{t^2 + (2t + 2)^2} \\
&= \sqrt{5t^2 - 6t + 2} + \sqrt{5t^2 + 8t + 4} \\
&= \sqrt{5}\left(\sqrt{\left(t - \frac{3}{5}\right)^2 + \frac{1}{25}} + \sqrt{\left(t + \frac{4}{5}\right)^2 + \frac{4}{25}}\right).
\end{aligned}$$
Xét $A'\left(\dfrac{3}{5}, \dfrac{-1}{5}\right)$; $B'\left(\dfrac{-4}{5}, \dfrac{2}{5}\right)$; $M'(t, 0)$.

Khi đó: $MA + MB = \sqrt{5}(M'A' + M'B')$.

Vì $M'$ chạy trên trục hoành $x'Ox$ và $A', B'$ nằm về hai phía đối với $x'Ox$ nên:
$$(MA + MB)\min \iff (M'A' + M'B')\min \iff M' = A'B' \cap x'Ox \iff \frac{\overline{M'A'}}{\overline{M'B'}} = \frac{-1/5}{2/5} = \frac{-1}{2}$$
$\iff M'$ chia đoạn $\left[\dfrac{-4}{5}; \dfrac{3}{5}\right]$ theo tỉ số $\dfrac{-1}{2}$ nên có tọa độ $\left(\dfrac{2}{15}, 0\right) \iff M$ có tọa độ $\left(\dfrac{2}{15},\; 2 \cdot \dfrac{2}{15} + 1\right) = \left(\dfrac{2}{15}, \dfrac{19}{15}\right)$.

**b)** Tương tự như câu a, ta có:
$$|MA - MB| = \sqrt{5}\left|\sqrt{\left(t - \frac{3}{5}\right)^2 + \frac{1}{25}} - \sqrt{\left(t + \frac{4}{5}\right)^2 + \frac{4}{25}}\right|.$$
Xét $A''\left(\dfrac{3}{5}, \dfrac{1}{5}\right)$; $B''\left(\dfrac{-4}{5}, \dfrac{2}{5}\right)$; $M''(t, 0)$.

Khi đó $|MA - MB| = \sqrt{5}|M''A'' - M''B''|$.

Vì $M''$ chạy trên $x'Ox$ và $A'', B''$ nằm về một phía đối với $x'Ox$ nên:
$$|MA - MB|\max \iff |M''A'' - M''B''|\max \iff M'' = A''B'' \cap x'Ox \iff \frac{\overline{M''A''}}{\overline{M''B''}} = \frac{1/5}{2/5} = \frac{1}{2}$$
$\iff M''$ có tọa độ $(2, 0) \iff M$ có tọa độ $(2, 2 \cdot 2 + 1) = (2, 5)$.

Ý tưởng cơ bản của lời giải trên vẫn là dựa vào kết quả đã biết trong hình học phẳng. Tuy nhiên việc "thay" đường thẳng $d$ bằng trục $x'Ox$ khi xét vị trí tương đối của các điểm đã làm cho độ phức tạp trong tính toán giảm đi rất nhiều. Bạn sẽ thấy rõ hơn hiệu lực của ý tưởng này trong ví dụ sau:

**Bài toán 2.** Trong không gian cho hai điểm $A(a, 0, a)$; $B\left(\dfrac{4a}{3}, \dfrac{-2a}{3}, \dfrac{-a}{3}\right)$ và đường thẳng $d$ có phương trình tham số:
$$\begin{cases} x = t \\ y = t \\ z = a - t \end{cases}$$
Tìm $M$ thuộc $d$ sao cho:
a) $(MA + MB)$ nhỏ nhất.
b) $|MA - MB|$ lớn nhất.

*Cách giải trong hình học không gian:*

- Để giải câu a), người ta tìm điểm $B'$ là ảnh của điểm $B$ qua phép quay quanh trục $d$ với góc quay thích hợp sao cho $A, B', d$ đồng phẳng và $A, B'$ nằm về hai phía đối với $d$. Khi đó: $(MA + MB)\min \iff M = AB' \cap d$.
- Để giải câu b), người ta tìm điểm $B''$ là ảnh của $B$ qua phép quay quanh trục $d$ với góc quay thích hợp sao cho $A, B'', d$ đồng phẳng và $A, B''$ nằm về một phía đối với $d$. Khi đó nếu $AB''$ cắt $d$ thì: $|MA - MB|\max \iff M = AB'' \cap d$.

Dựa vào kết quả đã biết trong hình học không gian, ta cũng có thể giải được bài toán 2. Tuy nhiên việc tìm tọa độ điểm $B'$ (trong câu a) hoặc $B''$ (trong câu b) buộc ta phải thực hiện những phép tính rất phức tạp. Để khắc phục tình trạng này, ta lại tiếp tục ý tưởng đã có trong lời giải bài toán 1.

**a)** Vì $M \in d$ nên $M$ có tọa độ $(t, t, a - t)$. Khi đó:
$$\begin{aligned}
MA + MB &= \sqrt{(t - a)^2 + t^2 + (-t)^2} + \sqrt{\left(t - \frac{4a}{3}\right)^2 + \left(t + \frac{2a}{3}\right)^2 + \left(\frac{4a}{3} - t\right)^2} \\
&= \sqrt{3t^2 - 2at + a^2} + \sqrt{3t^2 - 4at + 4a^2} \\
&= \sqrt{3}\left(\sqrt{\left(t - \frac{a}{3}\right)^2 + \frac{2a^2}{9}} + \sqrt{\left(t - \frac{2a}{3}\right)^2 + \frac{8a^2}{9}}\right).
\end{aligned}$$
Xét $A'\left(\dfrac{a}{3}, \dfrac{\sqrt{2}a}{3}\right)$; $B'\left(\dfrac{2a}{3}, -\dfrac{2\sqrt{2}a}{3}\right)$; $M'(t, 0)$.

Khi đó $MA + MB = \sqrt{3}(M'A' + M'B')$.

Vì $M'$ chạy trên $x'Ox$ và $A', B'$ nằm về hai phía đối với $x'Ox$ nên:
$$(MA + MB)\min \iff (M'A' + M'B')\min \iff M' = A'B' \cap x'Ox \iff \frac{\overline{M'A'}}{\overline{M'B'}} = \frac{\sqrt{2}\,a/3}{-2\sqrt{2}\,a/3} = \frac{-1}{2}$$
$\iff M'$ có tọa độ $\left(\dfrac{4a}{9}, 0\right) \iff M$ có tọa độ $\left(\dfrac{4a}{9}, \dfrac{4a}{9}, a - \dfrac{4a}{9}\right) = \left(\dfrac{4a}{9}, \dfrac{4a}{9}, \dfrac{5a}{9}\right)$.

**b)** Tương tự như câu a, ta có:
$$|MA - MB| = \sqrt{3}\left|\sqrt{\left(t - \frac{a}{3}\right)^2 + \frac{2a^2}{9}} - \sqrt{\left(t - \frac{2a}{3}\right)^2 + \frac{8a^2}{9}}\right|.$$
Đặt $A''\left(\dfrac{a}{3}; \dfrac{\sqrt{2}a}{3}\right)$; $B''\left(\dfrac{2a}{3}; \dfrac{2\sqrt{2}a}{3}\right)$; $M''(t, 0)$.

Vì $M''$ chạy trên $x'Ox$ và $A''$ và $B''$ nằm về một phía đối với $x'Ox$ nên:
$$|MA - MB|\max \iff |M''A'' - M''B''|\max \iff M'' = A''B'' \cap x'Ox \iff \frac{\overline{M''A''}}{\overline{M''B''}} = \frac{\sqrt{2}\,a/3}{2\sqrt{2}\,a/3} = \frac{1}{2}$$
$\iff M''$ có tọa độ $(0, 0) \iff M$ có tọa độ $(0, 0, a - 0) = (0, 0, a)$.

Trong lời giải trên, ta không những "thay" đường thẳng $d$ bằng trục $x'Ox$ khi xét vị trí tương đối của các điểm mà còn "chuyển hệ thống không đồng phẳng gồm hai điểm $A, B$ và đường thẳng $d$ thành hệ thống đồng phẳng gồm hai điểm $A', B'$ và trục $x'Ox$ (trong câu a) hoặc thành hệ thống đồng phẳng gồm hai điểm $A'', B''$ và trục $x'Ox$ (trong câu b)". Đó là những nguyên nhân cơ bản giúp ta có được một lời giải đơn giản.

Cuối cùng, xin cảm ơn TS Nguyễn Minh Hà về những góp ý quan trọng cho việc hoàn chỉnh bài báo này.
