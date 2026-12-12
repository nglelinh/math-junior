---
layout: thtt_article
title: "Ứng dụng đạo hàm vào giải quyết bài toán thực tiễn (Kỳ 2)"
slug: "ung-dung-dao-ham-vao-giai-quyet-bai-toan-thuc-tien-ky-2"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Hữu Tiến (GV Khoa Kỹ thuật Cơ sở, Học viện PK–KQ, Sơn Tây, Hà Nội)"
issue: 579
month: 9
year: 2025
magazine_pages: "10–13"
pages: "10–13"
lang: vi
permalink: /thtt/579/ung-dung-dao-ham-vao-giai-quyet-bai-toan-thuc-tien-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*(Kỳ 2)*

**Câu 7.** *Một chuyến xe bus có sức chứa tối đa 60 hành khách. Nếu một chuyến xe chở $$x$$ hành khách thì giá cho mỗi hành khách là $$10\left(3 - \frac{x}{40}\right)^2$$ (nghìn đồng). Doanh thu lớn nhất của một chuyến xe bus là*

A. $$1,6$$ triệu đồng. $$\qquad$$ B. $$0,6$$ triệu đồng. $$\qquad$$ C. $$3,2$$ triệu đồng. $$\qquad$$ D. $$1,2$$ triệu đồng.

**Lời giải.** Điều kiện: $$x \in \mathbb{N}, x \le 60$$. Ta có doanh thu mỗi chuyến là:

$$\begin{aligned}
R(x) &= 10x\left(3 - \frac{x}{40}\right)^2 = \frac{10}{2 \cdot 40^2}(120 - x)(120 - x) \cdot 2x \\
&\le \frac{10}{2 \cdot 40^2}\left(\frac{120 - x + 120 - x + 2x}{3}\right)^3 = 1600 \text{ (nghìn đồng)}.
\end{aligned}$$

$$R(x) = 1600 \Leftrightarrow 120 - x = 2x \Leftrightarrow x = 40$$ (thỏa mãn).

Vậy doanh thu lớn nhất của một chuyến xe bus là $$1,6$$ triệu đồng. Chọn **A**.

**Câu 8.** *Mức cường độ âm $$L$$ (đơn vị: dB) được tính bởi công thức $$L = 10\log\left(\frac{I}{10^{-12}}\right)$$, trong đó $$I$$ (đơn vị: $$\text{W/m}^2$$) là cường độ âm. Biết rằng tai người có thể nghe được âm với cường độ âm từ $$10^{-12}\text{ W/m}^2$$ đến $$10\text{ W/m}^2$$. Hãy tính mức cường độ âm lớn nhất mà tai người có thể nghe được.*

A. $$130\text{ dB}$$. $$\qquad$$ B. $$135\text{ dB}$$. $$\qquad$$ C. $$120\text{ dB}$$. $$\qquad$$ D. $$110\text{ dB}$$.

**Lời giải.** Ta có:

$$\begin{aligned}
10^{-12} \le I \le 10 &\Leftrightarrow \frac{10^{-12}}{10^{-12}} \le \frac{I}{10^{-12}} \le \frac{10}{10^{-12}} \Leftrightarrow 1 \le \frac{I}{10^{-12}} \le 10^{13} \\
&\Leftrightarrow \log 1 \le \log\left(\frac{I}{10^{-12}}\right) \le \log 10^{13} \Leftrightarrow 0 \le 10\log\left(\frac{I}{10^{-12}}\right) \le 130 \text{ (do } 10 > 1\text{)} \\
&\Leftrightarrow 0 \le L \le 130.
\end{aligned}$$

Vậy mức cường độ âm lớn nhất mà tai người có thể nghe được là $$130\text{ dB}$$. Chọn **A**.

**Câu 9.** *Một công ty bất động sản có 50 căn hộ cho thuê. Biết rằng nếu cho thuê mỗi căn hộ với giá $$2\,000\,000$$ đồng mỗi tháng thì mọi căn hộ đều có người thuê và cứ mỗi lần tăng giá cho thuê mỗi căn hộ $$50\,000$$ đồng mỗi tháng thì có thêm 1 căn hộ bị bỏ trống. Muốn có thu nhập cao nhất, công ty đó phải cho thuê với giá mỗi căn hộ là bao nhiêu?*

A. $$2\,250\,000$$. $$\qquad$$ B. $$2\,350\,000$$. $$\qquad$$ C. $$2\,450\,000$$. $$\qquad$$ D. $$2\,550\,000$$.

**Lời giải.** Gọi $$x$$ là số lần tăng giá $$50\,000$$ đồng ($$x \in \mathbb{N}$$). Khi đó giá thuê mỗi căn hộ sẽ là:

$$P(x) = 2\,000\,000 + 50\,000x \text{ (đồng)}.$$

Số căn hộ bị bỏ trống là $$x$$; số căn hộ được thuê là $$50 - x$$. Tổng số tiền thu được mỗi tháng là:

$$R(x) = (50 - x)(2\,000\,000 + 50\,000x) = -50\,000x^2 + 500\,000x + 100\,000\,000 \text{ (đồng)}.$$

Ta có: $$R'(x) = -100\,000x + 500\,000$$; $$R'(x) = 0 \Leftrightarrow -100\,000x + 500\,000 = 0 \Leftrightarrow x = 5$$.

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig01.svg' | relative_url }}" alt="Bảng biến thiên của hàm doanh thu R(x) — Câu 9">
</figure>

Suy ra $$R(x)$$ đạt giá trị lớn nhất tại $$x = 5$$. Khi đó giá cần thuê căn hộ là:

$$2\,000\,000 + 50\,000 \cdot 5 = 2\,250\,000 \text{ (đồng)}.$$

Chọn **A**.

## C.2. Câu trắc nghiệm đúng sai

*Trong mỗi ý ở mỗi câu, hãy chọn đúng hay sai.*

**Câu 1.** *Một con cá hồi bơi ngược dòng nước (từ nơi sinh sống) để vượt một khoảng cách $$300\text{ km}$$ (tới nơi sinh sản). Vận tốc dòng nước là $$6\text{ km/h}$$. Nếu vận tốc bơi của cá khi dòng nước đứng yên là $$v\text{ km/h}$$, thì năng lượng tiêu hao của cá trong $$t$$ giờ được cho bởi công thức: $$E(v) = cv^3 t$$, với $$c$$ là một hằng số dương, $$E$$ được tính bằng Jun.*

*a) Vận tốc của con cá khi bơi ngược dòng nước là $$v - 6\text{ (km/h)}$$.*

*b) Thời gian con cá bơi ngược dòng nước quãng đường $$300\text{ km}$$ là $$t = \frac{300}{v - 6}$$ giờ.*

*c) $$E(10) = 75\,000\text{ Jun}$$.*

*d) Để năng lượng tiêu hao là thấp nhất thì $$v = 9\text{ km/h}$$.*

**Lời giải.**

a) Vận tốc của con cá khi bơi ngược dòng nước là $$v - 6\text{ (km/h)}$$. Vậy a) **đúng**.

b) Thời gian con cá bơi ngược dòng nước quãng đường $$300\text{ km}$$ là $$t = \frac{300}{v - 6}$$ giờ. Vậy b) **đúng**.

c) Ta có:

$$E(v) = cv^3 \cdot \frac{300}{v - 6} = 300c \cdot \frac{v^3}{v - 6} \Rightarrow E(10) = 300c \cdot \frac{1000}{10 - 6} = 75\,000c \text{ (Jun)}.$$

Vậy c) **sai**.

d) Ta có:

$$E'(v) = 300c \cdot \frac{2v^3 - 18v^2}{(v - 6)^2} = 0 \Leftrightarrow 2v^2(v - 9) = 0 \Rightarrow v = 9.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig02.svg' | relative_url }}" alt="Bảng biến thiên của hàm E(v) — C.2 Câu 1">
</figure>

Vậy d) **đúng**.

**Câu 2.** *Một công ty chuyên sản xuất máy công nghiệp. Bộ phận bán hàng ước tính rằng với $$q$$ sản phẩm được sản xuất trong một tháng thì tổng chi phí sẽ là $$C(q) = 8q^2 + 40q + 1400$$ (triệu đồng) và mỗi sản phẩm công ty bán với giá $$P(q) = 1400 - 2q$$ (triệu đồng).*

*a) Chi phí mỗi tháng công ty phải bỏ ra để sản xuất 50 sản phẩm là $$23\,400$$ (triệu đồng).*

*b) Lợi nhuận khi bán được $$q$$ sản phẩm mỗi tháng là $$F(q) = -10q^2 + 1440q - 1400$$ (triệu đồng).*

*c) Lợi nhuận bán được 20 sản phẩm mỗi tháng của công ty là $$21\,800$$ (triệu đồng).*

*d) Lợi nhuận cao nhất trong một tháng của công ty là hơn $$45\,000$$ (triệu đồng).*

**Lời giải.**

a) Ta có chi phí mỗi tháng công ty bỏ ra để sản xuất 50 sản phẩm là:

$$C(50) = 8 \cdot 50^2 + 40 \cdot 50 + 1400 = 23\,400 \text{ (triệu đồng)}.$$

Vậy a) **đúng**.

b) Lợi nhuận (triệu đồng) khi bán được $$q$$ sản phẩm là:

$$F(q) = q(1400 - 2q) - (8q^2 + 40q + 1400) = -10q^2 + 1360q - 1400.$$

Vậy b) **sai**.

c) Lợi nhuận của công ty (triệu đồng) khi bán được 20 sản phẩm mỗi tháng là:

$$F(20) = -10 \cdot 20^2 + 1360 \cdot 20 - 1400 = 21\,800.$$

Vậy c) **đúng**.

d) Ta có $$F'(q) = -20q + 1360$$; $$F'(q) = 0 \Leftrightarrow q = 68$$. Mà $$F''(q) = -20 < 0$$, suy ra lợi nhuận cao nhất trong một tháng của công ty là:

$$F(68) = 44\,840 \text{ (triệu đồng)}.$$

Vậy d) **sai**.

**Câu 3.** *Người ta muốn làm một cái bình thủy tinh hình lăng trụ đứng không có nắp, đáy là tam giác đều để đựng 16 lít nước (xem tấm thủy tinh làm vỏ bình là rất mỏng). Gọi $$x\text{ (dm)}$$ là độ dài cạnh đáy và $$h\text{ (dm)}$$ là chiều cao của hình lăng trụ đứng ($$x, h > 0$$).*

*a) Chiều cao của bình là $$h = \frac{64}{\sqrt{3}x^2}\text{ (dm)}$$.*

*b) Để tiết kiệm chi phí nhất thì diện tích xung quanh của bình là nhỏ nhất.*

*c) Gọi $$S$$ là tổng diện tích xung quanh và diện tích đáy của bình. Khi đó $$S = x^2\frac{\sqrt{3}}{2}\text{ dm}^2$$.*

*d) Để tiết kiệm chi phí nhất thì cạnh đáy của bình phải bằng $$4\text{ dm}$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig03.svg' | relative_url }}" alt="Hình lăng trụ đứng đáy tam giác đều — C.2 Câu 3">
</figure>

a) Gọi $$x$$ là độ dài cạnh đáy và $$h$$ là chiều cao của hình lăng trụ đứng ($$x, h > 0$$). Khi đó thể tích của khối lăng trụ đã cho là:

$$V = 16 = h \cdot x^2 \frac{\sqrt{3}}{4} \Rightarrow h = \frac{64}{\sqrt{3}x^2} \text{ (dm)}.$$

Vậy a) **đúng**.

b) Để tiết kiệm chi phí nhất thì tổng diện tích xung quanh và diện tích đáy bình phải nhỏ nhất. Vậy b) **sai**.

c) Ta có:

$$S = S_{\text{đ}} + S_{\text{xq}} = x^2\frac{\sqrt{3}}{4} + 3xh = x^2\frac{\sqrt{3}}{4} + \frac{192}{\sqrt{3}x}.$$

*(Lưu ý: trong lời giải gốc viết hệ số $$x^2\frac{\sqrt{3}}{2}$$, ứng với $$f'(x) = \sqrt{3}x - \frac{192}{\sqrt{3}x^2}$$).* Vậy c) **sai**.

d) Với $$f(x) = x^2\frac{\sqrt{3}}{2} + \frac{192}{\sqrt{3}x}$$, ta có $$f'(x) = \sqrt{3}x - \frac{192}{\sqrt{3}x^2}$$; $$f'(x) = 0 \Leftrightarrow 3x^3 = 192 \Leftrightarrow x = 4$$.

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig04.svg' | relative_url }}" alt="Bảng biến thiên của hàm f(x) — C.2 Câu 3">
</figure>

Vậy $$\min f(x) = 24\sqrt{3}\text{ dm}^2$$ tại $$x = 4\text{ dm}$$. Để tiết kiệm chi phí nhất thì cạnh đáy của bình phải bằng $$4\text{ dm}$$. Vậy d) **đúng**.

## C.3. Câu trắc nghiệm trả lời ngắn

**Câu 1.** *Một con cá hồi bơi ngược dòng (từ nơi sinh sống) để vượt khoảng cách $$400\text{ km}$$ tới nơi sinh sản. Vận tốc dòng nước là $$6\text{ km/h}$$. Giả sử vận tốc bơi của cá khi nước đứng yên là $$v\text{ km/h}$$ thì năng lượng tiêu hao của cá trong $$t$$ giờ cho bởi công thức $$E(v) = cv^3 t$$, trong đó $$c$$ là hằng số cho trước, $$E$$ tính bằng Jun. Vận tốc bơi của cá khi nước đứng yên để năng lượng của cá tiêu hao ít nhất bằng bao nhiêu $$\text{km/h}$$?*

**Lời giải.** Vận tốc của cá khi bơi ngược dòng là: $$v - 6\text{ (km/h, } v > 6\text{)}$$.

Năng lượng tiêu hao của cả quá trình tìm về nguồn là: $$E(v) = cv^3 t = cv^3 \cdot \frac{400}{v - 6}$$.

Ta có:

$$E'(v) = c \cdot 400 \cdot \frac{2v^3 - 18v^2}{(v - 6)^2} \Rightarrow E'(v) = 0 \Leftrightarrow v = 9 \text{ (km/h)}.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig05.svg' | relative_url }}" alt="Bảng biến thiên của hàm E(v) — C.3 Câu 1">
</figure>

Từ bảng biến thiên ta có $$\min E(v) = E(9)$$. Vậy $$v = 9$$.

**Câu 2.** *Enzyme là protein hoạt động như một chất xúc tác làm tăng tốc độ phản ứng hóa học xuất hiện trong các tế bào. Trong một phản ứng, một enzyme được chuyển hóa thành một enzyme khác, được gọi là enzyme sản phẩm. Enzyme sản phẩm hoạt động như một chất xúc tác cho chính sự hình thành của nó. Kí hiệu $$R$$ là tốc độ tạo thành enzyme sản phẩm được cho bởi phương trình $$R(p) = kp(l - p)$$, trong đó $$l$$ là tổng lượng enzyme ban đầu và enzyme sản phẩm, $$p$$ là lượng enzyme sản phẩm, và $$k$$ là hằng số dương. Giả sử $$l = 10$$. Xác định giá trị của $$p$$ để $$R$$ đạt giá trị lớn nhất.*

**Lời giải.** Ta có: $$R(p) = kp(l - p) \Rightarrow R'(p) = k(l - 2p)$$.

Đạo hàm: $$R'(p) = 0 \Leftrightarrow k(l - 2p) = 0 \Leftrightarrow p = \frac{l}{2}$$.

Ta có $$R''(p) = -2k < 0, \; \forall k > 0$$, nên hàm số đạt cực đại tại $$p = \frac{l}{2}$$. Vậy $$R$$ đạt giá trị lớn nhất khi $$p = \frac{l}{2} = 5$$.

**Câu 3.** *Thể tích của $$1\text{ kg}$$ nước ở nhiệt độ $$t \in [0^\circ\text{C}; 30^\circ\text{C}]$$ được cho bởi công thức*

$$V(t) = 999,87 - 0,06426t + 0,0085043t^2 - 0,0000679t^3 \text{ (cm}^3\text{)}.$$

*Ở nhiệt độ nào ($$t \in [0^\circ\text{C}; 30^\circ\text{C}]$$) thì nước có khối lượng riêng lớn nhất (kết quả làm tròn đến hàng đơn vị)?*

**Lời giải.** Khối lượng riêng của vật lớn nhất khi và chỉ khi thể tích của vật nhỏ nhất.

Ta có:

$$V'(t) = -0,06426 + 0,0170086t - 0,0002037t^2 \Rightarrow V'(t) = 0 \Rightarrow t \approx 3,9665.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig06.svg' | relative_url }}" alt="Bảng biến thiên của hàm V(t) — C.3 Câu 3">
</figure>

Vậy nước có khối lượng riêng lớn nhất khi $$t \approx 4^\circ\text{C}$$.

**Câu 4.** *Lưu lượng ô tô vào một đường hầm được cho bởi công thức $$f(v) = \frac{290,4v}{0,36v^2 + 13,2v + 264}$$ (xe/giây), trong đó $$v\text{ (km/h)}$$ là vận tốc trung bình của các xe khi vào đường hầm. Vận tốc trung bình của các xe khi vào đường hầm là bao nhiêu $$\text{km/h}$$ thì lưu lượng xe đạt lớn nhất (làm tròn kết quả đến hàng đơn vị)?*

**Lời giải.** Ta có:

$$f'(v) = \frac{290,4(0,36v^2 + 13,2v + 264) - 290,4v(0,72v + 13,2)}{(0,36v^2 + 13,2v + 264)^2} = \frac{-104,544v^2 + 76\,665,6}{(0,36v^2 + 13,2v + 264)^2} = 0 \Leftrightarrow v = \frac{10\sqrt{66}}{3}.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig07.svg' | relative_url }}" alt="Bảng biến thiên của hàm f(v) — C.3 Câu 4">
</figure>

Vậy lưu lượng xe là lớn nhất khi vận tốc trung bình của các xe là $$\frac{10\sqrt{66}}{3} \approx 27\text{ km/h}$$.

**Câu 5.** *Một công ty sản xuất ra $$x$$ sản phẩm với giá bán một sản phẩm phụ thuộc vào số lượng sản xuất theo phương trình $$p(x) = 1312 - 2x$$. Tổng chi phí khi sản xuất $$x$$ sản phẩm là $$C(x) = x^3 - 77x^2 + 1000x + 100$$. Để công ty đạt lợi nhuận cao nhất thì số sản phẩm cần sản xuất là bao nhiêu?*

**Lời giải.** Lợi nhuận của công ty được tính như sau:

$$T(x) = xp(x) - C(x) = x(1312 - 2x) - (x^3 - 77x^2 + 1000x + 100) = -x^3 + 75x^2 + 312x - 100.$$

Với $$x > 0, x \in \mathbb{N}$$, ta có:

$$T'(x) = -3x^2 + 150x + 312 = 0 \Leftrightarrow \left[\begin{array}{l} x = 52 \\ x = -2 \text{ (loại)}. \end{array}\right.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art04-fig08.svg' | relative_url }}" alt="Bảng biến thiên của hàm lợi nhuận T(x) — C.3 Câu 5">
</figure>

Từ bảng biến thiên ta thấy $$T(x)$$ đạt giá trị lớn nhất tại $$x = 52$$. Vậy công ty cần sản xuất 52 sản phẩm để đạt lợi nhuận cao nhất.
