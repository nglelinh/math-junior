---
layout: thtt_article
title: "Hình chữ nhật vàng"
slug: "06-hinh-chu-nhat-vang"
section: "Chuyên đề toán học"
author: "Lê Quang Ánh (TP Hồ Chí Minh)"
issue: 218
month: "8"
year: 1995
magazine_pages: "14–16"
pages: "14–16"
lang: vi
permalink: /thtt/218/06-hinh-chu-nhat-vang/
---

Trong bài này chúng ta sẽ xem xét một số tính chất thú vị của một lớp hình chữ nhật, gọi là *hình chữ nhật vàng* được người Hy Lạp khám phá ra vào khoảng 500 năm trước Tây lịch mà dấu vết ngày nay vẫn còn thấy trong Hội họa, điêu khắc, kiến trúc. Phép dựng loại hình chữ nhật này dẫn đến số $\sqrt{5}$, con số này là chìa khóa để dựng được ngũ giác đều bằng thước kẻ và compas. Ngũ giác đều lại là mặt của khối 12 mặt đều và là đa giác "nội tiếp" trong khối 20 mặt đều, khối đa diện nổi tiếng nhất trong số 5 khối đa diện đều. Hình chữ nhật vàng được người Hy Lạp đánh giá cao bởi vẻ đẹp riêng của nó và vẻ đẹp của các sự vật toán học có liên quan đến nó.

Ta hãy quan sát dãy số sau đây:

$$1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \ldots$$

Ta thấy ngay là mỗi số hạng (từ số hạng thứ ba trở đi) bằng tổng hai số hạng đứng ngay trước nó. Dãy số này được Leonard de Pise phát hiện ra từ năm 1200 nhân một bài toán về sự sinh đẻ của một cặp thỏ và từ đó người ta gọi đó là **dãy Fibonacci** (Fibonacci = con trai của sự giàu có). Mối liên hệ giữa hình chữ nhật vàng và dãy số này đã là nguồn cảm hứng của bao nhiêu khám phá Toán học mà một số sẽ được trình bày trong bài này. Vào thế kỉ 18 người ta còn tìm thấy rằng hình chữ nhật vàng có liên hệ với đường xoắn Logarit mà đường này thì lại có liên hệ với thế giới tự nhiên: cây cỏ, sinh vật...

### 1. Hình chữ nhật vàng là gì?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-12-hcn-vang-h1.svg' | relative_url }}" alt="Hình 1a và 1b — Gấp hình chữ nhật 3x5 thành hình vuông 3x3 và hình chữ nhật 2x3">
  <figcaption>Hình 1a và Hình 1b</figcaption>
</figure>

Hình 1a cho thấy một hình chữ nhật kích thước $3 \times 5$ (một thẻ thư viện chẳng hạn). Nếu ta gấp thẻ theo hình 1b thì một hình chữ nhật mới kích thước $2 \times 3$ xuất hiện.

Tỉ số cạnh nhỏ trên cạnh lớn trong hai hình chữ nhật ấy là:

$$\frac{3}{5} = 0{,}6; \qquad \frac{2}{3} \approx 0{,}67.$$

Hai tỉ số gần bằng nhau.

**Hình chữ nhật vàng** là hình chữ nhật ứng với hai tỉ số ấy bằng nhau. Một cách chính xác hơn: *Hình chữ nhật vàng là hình chữ nhật mà khi ta cắt đi hình vuông có cạnh là cạnh nhỏ của hình chữ nhật thì ta được hình chữ nhật mới đồng dạng với hình chữ nhật cũ.*

Gọi chiều dài của hai cạnh hình chữ nhật đầu tiên là $a + b$ (lớn) và $a$ (nhỏ).

Các cặp cạnh của các hình chữ nhật được thành lập theo cách trên là (cạnh lớn trên, cạnh nhỏ dưới):

$$\begin{cases} a + b \\ a \end{cases}; \quad \begin{cases} a \\ b \end{cases}; \quad \begin{cases} b \\ a - b \end{cases}; \quad \begin{cases} a - b \\ 2b - a \end{cases}; \quad \begin{cases} 2a - 3b \\ 5b - 3a \end{cases}; \quad \begin{cases} 5b - 3a \\ 5a - 8b \end{cases}; \ldots$$

Qua đó ta thấy cạnh lớn của hình chữ nhật bằng tổng của hai cạnh của hình chữ nhật kế tiếp sau nó. Ngoài ra ta còn thấy rằng các hệ số của $a$ và $b$ trong các biểu thức cạnh ở trên có liên hệ mật thiết với các số hạng trong dãy Fibonacci.

### 2. Tỉ số vàng

- Quá trình thành lập liên tiếp các hình chữ nhật này là không thể kết thúc được và điều này nói lên rằng $a$ và $b$ là các đại lượng "không đo lường được" *(vô ước)*. Và tỉ số $m = \dfrac{b}{a}$ là số vô tỉ. Paccioli (1502) gọi số $m$ là "số thiêng liêng", "số của trời", chính Leonard de Vinci (1452–1519) gọi nó là "số vàng". Chứng minh số $m$ là số vô tỉ được Campanus đưa ra vào năm 1260 như sau:

Giả sử $m$ là số hữu tỉ tức là tỉ số của hai số nguyên dương $a$ và $b$ ($a > b$). Các cạnh của các hình chữ nhật vàng được viết liên tiếp là:

$$a, \; b, \; a - b, \; 2b - a, \; 2a - 3b, \; 3a - 5b, \; 5a - 8b, \ldots$$

Tất cả đều là số nguyên dương tiếp diễn vô tận và giảm dần: điều này không chấp nhận được trong tập hợp $\mathbb{N}$. Vậy $m$ vô tỉ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-13-hcn-vang-h2.svg' | relative_url }}" alt="Hình 2 — Chia liên tiếp hình chữ nhật vàng thành các hình vuông">
  <figcaption>Hình 2</figcaption>
</figure>

- **Tính $m$:** Do tính chất của hình chữ nhật vàng ta có:

$$\frac{b}{a} = \frac{a}{a + b} \iff \frac{b}{a} = \frac{1}{1 + \dfrac{b}{a}}$$

Hay là: $m = \dfrac{1}{1 + m} \iff m^2 + m - 1 = 0$.

Do $m > 0$ nên ta được:

$$m = \frac{\sqrt{5} - 1}{2}.$$

Nếu lấy 9 số thập phân thì ta có: $m \approx 0{,}618033989$.

- Có thể dựng $m$ bằng thước kẻ và compas theo hình vẽ sau đây mà bạn đọc có thể kiểm tra dễ dàng ($AE \parallel IF$, $EF = FB = m$):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-14-hcn-vang-h3.svg' | relative_url }}" alt="Hình 3 — Dựng tỉ số vàng m bằng thước kẻ và compas">
  <figcaption>Hình 3</figcaption>
</figure>

### 3. Xa hơn một chút nữa

- Theo trên ta có: $m = \dfrac{1}{1 + m}$.

Ta lại thay $m$ vào vế phải của phương trình:

$$m = \frac{1}{1 + \dfrac{1}{1 + m}}$$

và cứ thế tiếp tục:

$$m = \cfrac{1}{1 + \cfrac{1}{1 + \cfrac{1}{1 + \cfrac{1}{1 + \cdots}}}}$$

Như vậy $m$ là giới hạn của dãy số:

$$\frac{1}{1}; \quad \frac{1}{1 + \dfrac{1}{1}}; \quad \frac{1}{1 + \dfrac{1}{1 + \dfrac{1}{1}}}; \ldots$$

Năm số hạng đầu tiên được tính ra là: $1; \dfrac{1}{2}; \dfrac{2}{3}; \dfrac{3}{5}; \dfrac{5}{8}; \ldots$

Sau một chút suy nghĩ ta có thể viết được số hạng tiếp theo là $\dfrac{8}{13}$ và cứ thế tiếp tục. Bạn đọc có nhận ra là tử số của các phân số ấy chính là các số hạng của dãy số Fibonacci không? Và cả các mẫu số nữa. Thử đặt vấn đề ngược lại: Liệu dãy số $1; \dfrac{1}{2}; \dfrac{2}{3}; \dfrac{3}{5}; \dfrac{5}{8}; \ldots$ có phải là dãy số hội tụ đến $m$ không? Simson (1734) đã chứng minh rằng dãy con gồm các số hạng ở vị trí chẵn giảm và dãy con các số hạng ở vị trí lẻ tăng và cả hai cùng hội tụ về $m$, như vậy dãy số ấy hội tụ về $m$.

- Đến đây bạn đọc nào thích thú vấn đề trên chúng tôi xin giới thiệu hai bài toán có liên quan đến số $m$ và dãy số Fibonacci do Lagrange đặt ra:

1) Kiểm tra lại các đẳng thức:

$$m^2 = 1 - m; \quad m^3 = m - m^2 = 2m - 1; \quad m^4 = 2m^2 - m = 2 - 3m, \ldots$$

Liệu có thể đưa ra được một công thức tổng quát không?

2) Đem các số hạng của dãy số Fibonacci chia cho $2$ ta được các dư số là: $1, 1, 0, 1, 1, 0, \ldots$

Còn nếu chia cho $3$ ta được các dư số là: $1, 1, 2, 0, 2, 2, 1, 0, 1, 1, 2, \ldots$

Cả hai dãy số trên đều tuần hoàn chu kì lần lượt là $3$ và $8$.

Hãy chứng tỏ rằng dãy số có được ứng với phép chia cho $4$, cho $5$, ... cũng tuần hoàn?

*Tổng quát, chứng minh mệnh đề sau đây (Lagrange):* Dư số của các số hạng của dãy số Fibonacci cho bất kì số nguyên dương nào cũng tạo nên một dãy số tuần hoàn.

### 4. Đường xoắn ốc

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-15-hcn-vang-h4.svg' | relative_url }}" alt="Hình 4 — Đường xoắn zigzag ACEGI... trong hình chữ nhật vàng ABDF">
  <figcaption>Hình 4</figcaption>
</figure>

- Trước hết ta sẽ dựng một đường xoắn zigzag mà các đỉnh thuộc một đường xoắn logarit. Bắt đầu bằng một hình chữ nhật vàng $ABDF$ *(h.4)* chiều dài là $1 + m$ và chiều rộng là $1$. Từ đỉnh thấp nhất — đỉnh $A$ — ta dựng đường thẳng tạo với $AF$ một góc $45^\circ$, đường này cắt cạnh trên $BD$ tại $C$. Hạ $CH$ vuông góc với $AF$; ta được một hình chữ nhật vàng mới là $CDFH$. Từ $C$ vẽ một đường thẳng tạo với cạnh $CH$ một góc $45^\circ$; đường này cắt $DF$ tại $E$. Hạ $EJ$ vuông góc với $CH$. Ta lại được một hình chữ nhật vàng mới. Và cứ thế tiếp tục... Ta thu được đường xoắn zigzag $ACEGI\ldots$

Hình chữ nhật vàng thứ nhất $ABDF$ biến thành hình chữ nhật vàng thứ hai $CDFH$ bằng một phép quay $90^\circ$ tiếp theo là một phép co tỉ số $m$ (tức là một phép đồng dạng tỉ số $m$). Cũng như vậy từ hình chữ nhật thứ hai $CDFH$ sang hình chữ nhật thứ ba $GHJK$,...

Các cạnh của các hình chữ nhật này kể liên tiếp là:

$$1 + m, \; 1, \; m, \; 1 - m, \; 2m - 1, \ldots$$

Do $m = \dfrac{1}{1 + m}$ ta có thể viết biểu thức các cạnh trên như sau:

$$m^{-1}, \; m^0, \; m^1, \; m^2, \; m^3, \ldots$$

Như vậy độ dài các cạnh các hình chữ nhật tạo thành một cấp số nhân, công bội $q = m$.

- Ta chứng minh được đường xoắn zigzag $ACEGI\ldots$ nói trên "hội tụ" tại điểm $T$, giao điểm của $BF$ và $DH$, hai đường chéo tương ứng nhau trong hai hình chữ nhật thứ nhất và thứ hai. $T$ cũng chính là tâm đồng dạng đã nói ở trên. Bây giờ ta sẽ tìm các công thức đơn giản để định các đỉnh của đường xoắn zigzag ấy. Chọn $T$ là gốc, $r$ là khoảng cách từ gốc đến các đỉnh. Ta chú ý là từ đỉnh này sang đỉnh kế tiếp ta phải quay $\dfrac{\pi}{2}$ (chiều $ACEGI\ldots$ như hình 4) và các khoảng cách từ đỉnh đến gốc $T$ bị co lại theo tỉ số $m$. Nếu chỉ $t$ số lần của $\dfrac{\pi}{2}$ trong góc quay chẳng hạn $A$ ứng với $t = 0$; $C$ ứng với $t = 1$; $E$ ứng với $t = 2$, ... ta có công thức đơn giản để định các đỉnh của xoắn zigzag là:

$$r = AT \cdot m^t.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-16-hcn-vang-h5.svg' | relative_url }}" alt="Hình 5 — Đường xoắn logarit đi qua các đỉnh của hình chữ nhật vàng">
  <figcaption>Hình 5</figcaption>
</figure>

Để có công thức đơn giản hơn nữa ta có thể đặt: $R = \dfrac{r}{AT}$ (xem $AT$ là đơn vị). Thế thì ta có phương trình xác định các đỉnh:

$$R = m^t$$

trong đó $t$ lấy các giá trị nguyên không âm: $0, 1, 2, 3, \ldots$

Bây giờ ta cho $t$ lấy các giá trị thực không âm ta sẽ được một đường cong liên tục như h.5 gọi là **đường xoắn logarit**.

### 5. Ngũ giác đều

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-17-hcn-vang-h6.svg' | relative_url }}" alt="Hình 6 — Ngũ giác đều P1P2P3P4P5 và tỉ số vàng">
  <figcaption>Hình 6</figcaption>
</figure>

- Ngũ giác đều cũng là một tặng phẩm nữa mà thiên nhiên gửi đến các nhà toán học. Nó có liên quan gì đến số vàng $m$? Có và đó là:

Tỉ số của độ dài mỗi cạnh trên độ dài đường chéo bằng $m$. Thật vậy, xem một ngũ giác đều $P_1P_2P_3P_4P_5$ — Giả sử các đường chéo bằng nhau và bằng $1$; cạnh của ngũ giác là $x$. Gọi $E$ là giao điểm của $P_1P_3$ và $P_2P_4$. Ta thấy dễ dàng rằng $\triangle P_1EP_3$ cân ở $P_4$ *(tức $P_4E = P_4P_3$ nên $EP_2 = 1 - x$)* và:

$$\triangle P_1P_2P_3 \sim \triangle EP_2P_3 \quad (h.6).$$

Từ đó:

$$\frac{P_1P_2}{P_1P_3} = \frac{EP_2}{P_2P_3} \Rightarrow \frac{x}{1} = \frac{1 - x}{x} \Rightarrow x^2 + x - 1 = 0.$$

Quả thật nghiệm dương của phương trình này chính là $m$ vậy.

- Khi nghiên cứu về ngũ giác đều người Hy Lạp đã thu được thêm hai tặng phẩm quý giá nữa: đó là khối 12 mặt đều và khối 20 mặt đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-18-hcn-vang-da-dien.svg' | relative_url }}" alt="Ba hình chữ nhật vàng nội tiếp trong khối 12 mặt đều và khối 20 mặt đều">
  <figcaption>Ba hình chữ nhật vàng trong khối 12 mặt đều và khối 20 mặt đều</figcaption>
</figure>

Trong khối 12 mặt đều ta chứng minh được khi nối tâm của các mặt thích hợp ta sẽ được 3 hình chữ nhật vàng, còn trong khối 20 mặt đều ta cũng được 3 hình chữ nhật vàng bằng cách nối các đỉnh thích hợp của khối ấy. Tất cả những vấn đề về khối đa diện đều (lồi hoặc lõm) sẽ là nội dung của một bài khác mà có dịp chúng tôi sẽ trình bày.

---

### Bài tập dành cho bạn đọc

Bạn đọc nào thích thú vấn đề chúng tôi đã trình bày ở trên xin đọc thêm các bài tập dưới đây và thử tìm cách trả lời xem:

**Câu hỏi (1):**
a) Từ $m^2 = 1 - m$ ta có:

$$m = \sqrt{1 - m} = \sqrt{1 - \sqrt{1 - m}} = \sqrt{1 - \sqrt{1 - \sqrt{1 - m}}} = \cdots$$

Ngược lại xem dãy số:

$$\sqrt{1}; \quad \sqrt{1 - \sqrt{1}}; \quad \sqrt{1 - \sqrt{1 - \sqrt{1}}}; \ldots$$

Dãy số này có hội tụ đến $m$ không?

b) Đặt $t = \dfrac{1}{m}$. Ta có: $t^2 = 1 + t$. Từ đó:

$$t = \sqrt{1 + t} = \sqrt{1 + \sqrt{1 + t}} = \sqrt{1 + \sqrt{1 + \sqrt{1 + t}}} = \cdots$$

Dãy số định bởi:

$$\sqrt{1}, \quad \sqrt{1 + \sqrt{1}}, \quad \sqrt{1 + \sqrt{1 + \sqrt{1}}}, \ldots$$

có hội tụ đến $t$ không?

**Câu hỏi (2):** Hãy chứng minh hai câu hỏi ở mục 3 (Lagrange gợi ý).

**Câu hỏi (3):** Xem hình 4. Tính chiều dài của hình xoắn zigzag?

*(Đáp số: $\dfrac{\sqrt{2}}{m^2}$)*
