---
layout: thtt_article
title: "Một mô hình của Fractal cho THCS"
slug: "02-mot-mo-hinh-cua-fractal-cho-thcs"
section: "Dành cho Trung học cơ sở"
author: "Trương Công Thành"
issue: 329
month: "11"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/329/02-mot-mo-hinh-cua-fractal-cho-thcs/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*TRƯƠNG CÔNG THÀNH (NXB GD Hà Nội)*

Theo cách hiểu hiện nay của nhiều nhà khoa học thì Fractal là *hình học của thế kỉ 21 – Hình học của kỉ nguyên tin học* và các ứng dụng của nó vào cuộc sống thực là rất phong phú.

Dưới đây, chúng tôi xin giới thiệu một đường cong, một ví dụ trong SGK của Hoa Kỳ và nhiều nước khác, một bài tập suy ra được từ SGK lớp 8 mới của Việt Nam.

Một trong những đặc trưng phổ biến của nhiều fractal là: người ta có thể phân chia chúng thành những thành phần nhỏ tùy ý, mỗi một bộ phận có *cấu trúc* y hệt như tổng thể. Như vậy, mỗi "bộ phận" chính là bản sao thu nhỏ của tổng thể fractal, theo ý tưởng ban đầu của Mandelbrot đó là *những hình tự đồng dạng*.

Một trong những khái niệm hết sức quan trọng của hình học lớp 8 mới là: chu vi, diện tích (xung quanh và toàn phần), thể tích... và các tính chất của hình đồng dạng (chương III – hình 8). Rõ ràng là, để nắm chắc và hiểu một cách thấu đáo những khái niệm này, người học cũng như người dạy cần có những khái niệm ban đầu về dãy và dãy hữu hạn... Thông qua một trong những mô hình của đường cong Vôn Cốc (Von Koch), bạn đọc có thêm những khái niệm và tự phát hiện, mở rộng những khái niệm đó trong không gian ba chiều, từ đó có cách nhìn lại về những khái niệm mới được học.

### Tạo ra Bông tuyết Koch *(tên nhà toán học Thụy Điển sáng tạo ra đường cong này)*

- Với một tam giác đều cạnh bằng $1$ thì chu vi của nó là $3$ và diện tích là $\frac{\sqrt{3}}{4}$ (hình 1). Ta viết $C_1 = 3$, $S_1 = \frac{\sqrt{3}}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/fractal-hinh-1-tam-giac-deu.svg' | relative_url }}" alt="Hình 1 — Tam giác đều ban đầu">
  <figcaption>Hình 1: $C_1 = 3;\; S_1 = \frac{\sqrt{3}}{4}$</figcaption>
</figure>

- Chia mỗi cạnh của hình đang xét ra thành ba phần bằng nhau, lấy phần giữa của mỗi cạnh và về phía ngoài của hình ban đầu dựng tam giác đều với cạnh là phần giữa rồi bỏ đi phần giữa đó (tức là cạnh của tam giác đều vừa dựng mà nằm trên cạnh của hình cũ) ta được hình mới.

Nếu hình đang xét có $n$ cạnh thì hình mới có $4n$ cạnh. Quy tắc biến đổi trên được gọi là *quy tắc sinh*.

Áp dụng quy tắc sinh đó với hình 1 ta được hình 2 có $12$ cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/fractal-hinh-2-koch-buoc-2.svg' | relative_url }}" alt="Hình 2 — Bông tuyết Koch bước 2 (12 cạnh)">
  <figcaption>Hình 2</figcaption>
</figure>

Ở hình 2, mỗi cạnh được thêm vào $1/3$ nghĩa là chu vi được nhân thêm $1 + 1/3 = 4/3$. Như vậy, chu vi của hình 2 là:

$$C_2 = C_1 + C_1 \cdot \frac{1}{3} = C_1 \left(\frac{4}{3}\right) = 3 \left(\frac{4}{3}\right).$$

Mỗi một tam giác nhỏ có cạnh chỉ bằng $1/3$ cạnh ban đầu, do đó diện tích mỗi tam giác mới theo quy tắc đồng dạng có diện tích bằng $1/9$ diện tích của hình ban đầu. Như vậy diện tích của hình 2 là:

$$S_2 = S_1 + S_1 \left(\frac{1}{9}\right)(3) = \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)(3).$$

- Lặp lại quy tắc sinh nói trên đối với hình 2 ta được hình 3 có $48$ cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/fractal-hinh-3-koch-buoc-3.svg' | relative_url }}" alt="Hình 3 — Bông tuyết Koch bước 3 (48 cạnh)">
  <figcaption>Hình 3</figcaption>
</figure>

Khi đó, chu vi và diện tích của hình 3 là:

$$C_3 = C_2 + C_2 \frac{1}{3} = C_2 \left(\frac{4}{3}\right) = 3 \left(\frac{4}{3}\right)\left(\frac{4}{3}\right) = 3\left(\frac{4}{3}\right)^2.$$

$$S_3 = S_2 + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^2 (3)(4) = \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)(3) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^2 (3)(4).$$

- Áp dụng quy tắc sinh đối với hình 3 ta được hình 4 có $192$ cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/fractal-hinh-4-koch-buoc-4.svg' | relative_url }}" alt="Hình 4 — Bông tuyết Koch bước 4 (192 cạnh)">
  <figcaption>Hình 4</figcaption>
</figure>

Ở hình 4 công thức tính chu vi và diện tích sẽ là:

$$C_4 = C_3 \left(\frac{4}{3}\right) = 3\left(\frac{4}{3}\right)^2 \left(\frac{4}{3}\right) = 3\left(\frac{4}{3}\right)^3.$$

$$S_4 = S_3 + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^3 (3)(4)^2 = \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)(3) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^2 (3)(4) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^3 (3)(4)^2.$$

- Áp dụng quy tắc sinh đối với hình 4 ta được bông tuyết Von Koch ở hình 5 có $768$ cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/fractal-hinh-5-koch-buoc-5.svg' | relative_url }}" alt="Hình 5 — Bông tuyết Koch bước 5 (768 cạnh)">
  <figcaption>Hình 5</figcaption>
</figure>

Theo cách thiết lập công thức trên ta có chu vi hình 5 là:

$$C_5 = C_4 \left(\frac{4}{3}\right) = 3\left(\frac{4}{3}\right)^3 \left(\frac{4}{3}\right) = 3\left(\frac{4}{3}\right)^4.$$

Cũng như vậy, diện tích hình 5 là:

$$S_5 = S_4 + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^4 (3)(4)^3 = \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)(3) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^2 (3)(4) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^3 (3)(4)^2 + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^4 (3)(4)^3.$$

- **Tổng quát hóa:** ở hình thứ $n$ ($n > 1$) có $3 \cdot 4^{n-1}$ cạnh với chu vi và diện tích như sau:

*Công thức tính chu vi:*

$$C_n = 3\left(\frac{4}{3}\right)^{n-1}.$$

Do $\frac{4}{3} > 1$ nên $C_n$ tăng lên vô hạn khi $n$ tăng.

*Công thức tính diện tích:*

$$\begin{aligned}
S_n &= \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)(3) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^2 (3)(4) + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^3 (3)(4)^2 + \dots + \frac{\sqrt{3}}{4}\left(\frac{1}{9}\right)^{n-1} (3)(4)^{n-2} \\
&= \frac{\sqrt{3}}{4}\left[1 + \frac{1}{3} + \frac{1}{3}\left(\frac{4}{9}\right) + \frac{1}{3}\left(\frac{4}{9}\right)^2 + \dots + \frac{1}{3}\left(\frac{4}{9}\right)^{n-2}\right].
\end{aligned}$$

- Gọi giới hạn của $S_n$ là $S$. Ta tính $S$ bằng cách áp dụng công thức sau với $q = \frac{4}{9} < 1$ rồi cho $n$ dần tới vô hạn:

$$a + aq + aq^2 + \dots + aq^n = a(1 + q + q^2 + \dots + q^n) = a \cdot \frac{1 - q^{n+1}}{1 - q}.$$

$$S = \frac{\sqrt{3}}{4}\left[1 + \frac{\dfrac{1}{3}}{1 - \dfrac{4}{9}}\right] = \frac{\sqrt{3}}{4}\left(1 + \frac{1}{3} : \frac{5}{9}\right) = \frac{\sqrt{3}}{4}\left(1 + \frac{3}{5}\right) = \frac{\sqrt{3}}{4}\left(\frac{8}{5}\right) = \frac{2\sqrt{3}}{5} < 0{,}693.$$

Không mấy khó khăn bạn đọc có thể khẳng định được bông tuyết Von Koch nằm trong hình lục giác đều có diện tích $S_d = S_\Delta = 6 \cdot \frac{1}{2} \cdot \frac{1}{2} \cdot \frac{\sqrt{3}}{3} = \frac{\sqrt{3}}{2} < 0{,}8661$ (tức lục giác đều ngoại tiếp ngôi sao 6 cánh có cạnh bằng $\frac{1}{\sqrt{3}}$).

Như vậy chu vi của bông tuyết von Koch thì tăng lên vô hạn cho dù diện tích nó hữu hạn và nhỏ hơn một đơn vị diện tích.

- **Diện tích của hình thì dần đến một giới hạn còn chu vi của nó thì không!**

Bằng cách tương tự bạn đọc trẻ tuổi có thể tự tạo ra những trò chơi hấp dẫn hoặc đưa ra các phản ví dụ hữu ích!

*(Kì sau đăng tiếp)*

### Tài liệu tham khảo

1. H.O. Peitgen, H. Jürgens, D. Saupe, E. Maletsky, T. Perciante. *Fractals for the Classroom: Strategic Activities* – Springer, 1999.
2. Hoàng Chúng. *Hình học Fractal là gì*. Tạp chí THTT số 277 (7.2000).
3. Hoàng Chúng, Hoàng Quý, Hoàng Tụy. *Tìm hiểu Fractal, một hình học mới lạ*, NXBGD 2003.
