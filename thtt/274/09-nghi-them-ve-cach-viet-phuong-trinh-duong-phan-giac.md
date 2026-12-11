---
layout: thtt_article
title: "Nghĩ thêm về cách viết phương trình đường phân giác"
slug: "09-nghi-them-ve-cach-viet-phuong-trinh-duong-phan-giac"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Cảnh Toàn"
issue: 274
month: "04"
year: 2000
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/274/09-nghi-them-ve-cach-viet-phuong-trinh-duong-phan-giac/
---

*Trong THTT số 259 (1/1999) và số 267 (9/1999) khi xét cách viết phương trình đường phân giác một góc của tam giác, các tác giả đã nêu ra $5$ phương pháp nhằm xác định xem đường phân giác trong của tam giác ứng với dấu $+$ hay dấu $-$ của công thức đã cho. Còn phương pháp nào khác nữa không? Với giả thiết nào của bài toán thì sử dụng phương pháp này sẽ thuận lợi hơn? Xin giới thiệu một phương pháp nữa:*

## Phương pháp 6

**Bài toán.** Cho hai đường thẳng $a$ và $b$ có phương trình tương ứng là:
$$2x - y + 1 = 0, \qquad x + y + 1 = 0.$$
Viết phương trình đường phân giác $d$ của góc chứa điểm $P(-3, 3)$ tạo bởi các đường thẳng $a, b$.

Ta đã biết phương trình đường phân giác $d$ có dạng sau ứng với một trong hai giá trị $1$ hoặc $-1$ của $\varepsilon$:
$$\frac{2x - y + 1}{\sqrt{5}} = \varepsilon \frac{x + y + 1}{\sqrt{2}} \iff (2\sqrt{2} - \varepsilon\sqrt{5})x - (\sqrt{2} + \varepsilon\sqrt{5})y + \sqrt{2} - \varepsilon\sqrt{5} = 0. \qquad (1)$$

Gọi $Q$ là giao điểm của $a$ và $b$. Để xác định $d$ ta xét một đường thẳng $\Delta$ nào đó sao cho $\Delta$ cắt cả bốn đường thẳng $a, b, d, QP$ tại các điểm $A, B, D, E$ tương ứng. Vì $d$ và $QP$ cùng thuộc hai góc đối đỉnh nên có $2$ trường hợp xảy ra:

- Các điểm $E, D$ cùng thuộc đoạn thẳng $AB$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-09-phan-giac-h1.svg' | relative_url }}" alt="Hình 1: Các điểm E, D cùng thuộc đoạn thẳng AB">
  <figcaption>Hình 1</figcaption>
</figure>

- Các điểm $E, D$ đều nằm ngoài đoạn thẳng $AB$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-09-phan-giac-h2.svg' | relative_url }}" alt="Hình 2: Các điểm E, D đều nằm ngoài đoạn thẳng AB">
  <figcaption>Hình 2</figcaption>
</figure>

Ta sẽ chọn $\varepsilon$ để điểm $D$ thỏa mãn điều kiện trên thì xác định được phương trình đường thẳng $d$.

Dễ tính được tọa độ điểm $Q$ là $\left(-\dfrac{2}{3}; -\dfrac{1}{3}\right)$. Đường thẳng $QP$ có phương trình:
$$\frac{x + (2/3)}{-3 + (2/3)} = \frac{y + (1/3)}{3 + (1/3)} \iff 10x + 7y + 9 = 0.$$

Để dễ tính toán, trong bài toán này có thể chọn $\Delta$ là trục hoành ($y = 0$). Lúc đó hoành độ các điểm $A, B, D, E$ theo thứ tự là
$$x_A = -\frac{1}{2}, \quad x_B = -1, \quad x_D = \frac{\sqrt{2} - \varepsilon\sqrt{5}}{\varepsilon\sqrt{5} - 2\sqrt{2}}, \quad x_E = -\frac{9}{10}.$$

Vì $-1 < -\dfrac{9}{10} < -\dfrac{1}{2}$ hay $x_B < x_E < x_A$ nên điểm $E$ nằm trong đoạn thẳng $AB$. Nếu lấy $\varepsilon = 1$ thì $x_A < 0 < x_D \implies$ điểm $D$ nằm ngoài đoạn thẳng $AB$ nên điều kiện trên không thỏa mãn. Do đó các điểm $D$ và $E$ đều nằm trong đoạn thẳng $AB$ ứng với $\varepsilon = -1$. Vậy góc chứa điểm $P$ tạo bởi $2$ đường thẳng $a, b$ có đường phân giác $d$ với phương trình là:
$$(2\sqrt{2} + \sqrt{5})x + (\sqrt{5} - \sqrt{2})y + \sqrt{2} + \sqrt{5} = 0.$$

Phương pháp trên sử dụng thuận lợi để viết phương trình đường phân giác trong của góc $A$ của $\triangle ABC$ khi biết phương trình $2$ đường thẳng $AB, AC$ và tọa độ một điểm $P$ nằm trong (hoặc nằm ngoài không thuộc góc đối đỉnh) của góc $A$, còn nếu biết tọa độ của $B, C$ thì ta chọn $P$ là trung điểm của $BC$.

Để dễ tính toán nếu chọn $\Delta$ là trục hoành (trục tung) hoặc đường thẳng song song với trục hoành (đường thẳng song song với trục tung) thì việc so sánh vị trí các điểm đưa về so sánh hoành độ (tung độ) của chúng.

Các bạn thấy không, trong chuyện chọn cách viết phương trình đường phân giác góc trong của một tam giác tưởng chừng đã được khảo sát bằng nhiều khía cạnh, có nhiều phương pháp nhưng nếu ta biết cách đặt lại vấn đề, tìm tòi suy nghĩ thì vẫn có thể mở được những con đường mới.
