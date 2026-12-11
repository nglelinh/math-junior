---
layout: thtt_article
title: "Một bài toán hình học hay và những vấn đề liên quan"
slug: "05-mot-bai-toan-hinh-hoc-hay-va-nhung-van-de-lien-quan"
section: "Bạn có biết"
author: "Hoàng Đức Tản (Hà Nội)"
issue: 558
month: 12
year: 2023
magazine_pages: "17–22"
lang: vi
permalink: /thtt/558/05-mot-bai-toan-hinh-hoc-hay-va-nhung-van-de-lien-quan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

### I. Đặt bài toán

Xét bài toán phẳng tổng quát sau:

*"Cho trước tam giác có diện tích bằng $1$. Gọi $k$ là số tự nhiên có tính chất là trong $k$ điểm được đặt bên trong tam giác luôn có $3$ điểm là đỉnh của tam giác có diện tích không vượt quá $\dfrac{1}{4}$. Hãy xác định số $k$ nhỏ nhất có thể ($k_{\min}$)?"*

Nếu trong $k$ điểm có $3$ điểm thẳng hàng thì tam giác lập bởi $3$ điểm này sẽ là đoạn thẳng và có diện tích bằng $0$, khi đó bài toán đặt ra sẽ không còn ý nghĩa. Bởi vậy ta quy ước trong $k$ điểm đã cho không có ba điểm nào thẳng hàng.

Trước hết ta hãy xem liệu có tồn tại $k$ hay không? Sử dụng nguyên lý Dirichlet về các chuồng chim, ta dễ dàng giải được bài toán sau.

**Bài toán 1.** *Cho $9$ điểm trong một tam giác (nghĩa là ở bên trong hoặc trên cạnh) có diện tích $1$, chứng minh rằng có ba điểm trong số $9$ điểm đó tạo thành một tam giác có diện tích lớn nhất là $\dfrac{1}{4}$.*

**Chứng minh.** Các đường trung bình phân chia tam giác đã cho thành bốn tam giác bằng nhau có diện tích $\dfrac{1}{4}$ (h.1). Các hình tam giác bằng nhau này là những chuồng chim và các điểm đã cho là các con chim. Vậy là chín con chim đang bị nhốt trong bốn chuồng chim. Vì $9 = 2 \times 4 + 1$ nên có ít nhất một chuồng chim chứa ít nhất ba con chim (điều phải chứng minh).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1 — Chia tam giác thành 4 tam giác nhỏ bằng các đường trung bình">
  <figcaption>Hình 1</figcaption>
</figure>

Vậy là số $k$ trong bài toán ban đầu luôn tồn tại. Bằng cách cải tiến dạng chuồng chim ta có thể giảm $k$ từ $9$ xuống $7$.

**Bài toán 2.** *Cho $7$ điểm trong một tam giác có diện tích bằng $1$, chứng minh rằng ba điểm trong số đó tạo thành một tam giác có diện tích lớn nhất là $\dfrac{1}{4}$.*

**Chứng minh.** Vì $7 = 2 \times 3 + 1$, nên chỉ cần cắt tam giác ban đầu thành ba chuồng chim là đủ: bởi sẽ có ít nhất một trong $3$ chuồng chim có chứa ít nhất ba con chim, và bài toán đã được giải quyết. Phương pháp cắt của ta là chỉ cần dựng hai đường trung bình của tam giác đã cho là xong (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2 — Chia tam giác bằng hai đường trung bình">
  <figcaption>Hình 2</figcaption>
</figure>

Ba lồng chim của ta gồm $2$ tam giác bằng nhau có diện tích $\dfrac{1}{4}$ và hình bình hành có diện tích $\dfrac{1}{2}$. Nếu $3$ điểm cho trước nằm trong một lồng tam giác thì bài toán đã được giải xong. Chỉ còn lại trường hợp hình bình hành chứa $3$ điểm đã cho. Khi đó, sử dụng kết quả sau: *"Diện tích lớn nhất của một tam giác nội tiếp trong một hình bình hành có diện tích $\dfrac{1}{2}$ là bằng $\dfrac{1}{4}$"*.

(Bạn đọc có thể dễ dàng chứng minh kết quả này, xem như một bài tập nhỏ). Và ta có điều phải chứng minh.

Và $k$ có thể giảm được nữa không? Bây giờ thì câu hỏi không còn đơn giản nữa rồi. Có thể thấy rằng $k$ sẽ không thể bằng $4$ được. Thật vậy, đối với $4$ điểm đã cho ta đặt $3$ điểm ở $3$ đỉnh tam giác, còn điểm thứ $4$ được đặt tại trọng tâm của tam giác. Vì vậy $4$ điểm đã cho tạo thành $3$ tam giác nhỏ có diện tích bằng $\dfrac{1}{3}$ và chính tam giác ban đầu có diện tích $1$. Chẳng có tam giác nào có diện tích lớn nhất là $\dfrac{1}{4}$ cả. Vì vậy, $k$ không thể bằng $4$ được. Vậy $k_{\min}$ sẽ bằng bao nhiêu? Nó sẽ bằng $5$!

Đây chính là nội dung một bài toán trong kỳ thi trong một khóa học giải quyết vấn đề dành cho học sinh trung học năng khiếu đến từ một số quốc gia như: Nhật Bản, Israel, Mỹ, Canada, Thụy Sĩ, Pháp và những nước khác do *Alexander Soifer* (Mỹ) tổ chức vào tháng 8 năm 1987. Bài toán được gọi là *Bài toán 5 điểm*.

**Bài toán 3 (Bài toán 5 điểm).** *Cho $5$ điểm trong tam giác có diện tích $1$, chứng minh rằng có ba điểm trong số đó tạo thành tam giác có diện tích lớn nhất bằng $\dfrac{1}{4}$.*

**Chứng minh** *(Của Royce Peng, một thí sinh trung học tham dự kỳ thi đó).* Các đường trung bình phân chia tam giác đã cho thành bốn chuồng chim (h.3). Ít nhất một trong số các chuồng chim phải có ít nhất là hai trong năm điểm đã cho. Nếu tam giác ở giữa $MNK$ chứa hai điểm cho trước $V_1$ và $V_2$ (h.3) thì ta đã hoàn thành việc chứng minh. Thật vậy, một trong các tam giác ở góc (giả sử $\triangle MBN$) phải chứa ít nhất một điểm $V_3$ trong ba điểm còn lại đã cho và chúng ta có thể bao quanh ba điểm $V_1, V_2$ và $V_3$ bởi một hình bình hành $MBNK$ có diện tích $\dfrac{1}{2}$. Từ lời giải của Bài toán 2 đảm bảo rằng diện tích của $\triangle V_1V_2V_3$ lớn nhất là $\dfrac{1}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3 — Trường hợp tam giác giữa MNK chứa V1, V2">
  <figcaption>Hình 3</figcaption>
</figure>

Bây giờ giả sử một trong các tam giác ở góc (giả sử $\triangle AMK$) chứa ít nhất hai điểm cho trước $V_1$ và $V_2$ (h.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4 — Dải giới hạn bởi hai đường thẳng l1 và l2">
  <figcaption>Hình 4</figcaption>
</figure>

Quỹ tích tất cả các đỉnh $K'$ của $\triangle V_1K'V_2$ có diện tích $\dfrac{1}{4}$ là một cặp đường thẳng $l_1$ và $l_2$ song song với $V_1V_2$. Nhưng $l_1$ và $l_2$ có thể nằm ở đâu? Chẳng hạn chúng có thể giao với $MN$ không? Vì mỗi tam giác $\triangle V_1MV_2, \triangle V_1NV_2, \triangle V_1KV_2, \triangle V_1AV_2$ được chứa trong hình bình hành $AMNK$ có diện tích $\dfrac{1}{2}$ nên mỗi hình tam giác này có diện tích nhiều nhất là $\dfrac{1}{4}$. Do đó, các điểm $A, M, N$ và $K$ đều phải nằm giữa hoặc trên các đường thẳng $l_1$ và $l_2$. Phần nào của tam giác $ABC$ có thể nằm bên ngoài dải giới hạn bởi các đường $l_1$ và $l_2$? Chỉ một mảnh $\mathbf{P}$ của $\triangle MBN$ hoặc $\triangle NCK$! (Bạn đọc có thể chứng minh được rằng các mảnh của cả hai hình $\triangle MBN$ và $\triangle NCK$ không thể cùng nằm bên ngoài dải).

Bây giờ thì ta có thể hoàn thành việc chứng minh: Một trong các điểm đã cho $V_3$ nằm giữa hai đường thẳng $l_1$ và $l_2$ (hoặc trên $l_1$ hoặc trên $l_2$), và khi đó diện tích của $\triangle V_1V_2V_3$ bằng $\dfrac{1}{4}$ hoặc nhỏ hơn (tại sao?), hoặc cả ba điểm $V_3, V_4, V_5$ đã cho còn lại nằm trong mảnh $\mathbf{P}$ của $\triangle MBN$ (hoặc $\triangle NCK$) thì khi đó diện tích $\triangle V_3V_4V_5$ chắc chắn nhỏ hơn hoặc bằng diện tích $\triangle MBN$ đúng bằng $\dfrac{1}{4}$!

Bài toán đã được giải xong. Vậy ta có $k_{\min} = 5$. Một lời giải khác của bài toán 3 bạn đọc có thể tham khảo trong cuốn sách [4].

### II. Làm chặt thêm kết quả bài toán

Trong phần I, bài toán phẳng đã được giải quyết trọn vẹn! Nhưng câu chuyện vẫn chưa dừng lại ở đó.

*Matthew Kahle* cũng là một thí sinh đã tham dự kỳ thi do *Alexander Soifer* tổ chức vào tháng 8 năm 1987. Anh thừa nhận mình đã không giải được Bài toán 5 điểm, nhưng bài toán vẫn cứ ám ảnh anh nhiều năm sau đó, và anh quyết tâm trả bằng được "món nợ" ấy. Năm 2008 *M. Kahle* đã công bố một bài báo trong đó chứng minh kết quả sau, cải thiện kết quả của Bài toán 3 ở trên.

**Định lý Kahle.** *Bất kỳ $5$ điểm nào trong tam giác có diện tích $1$ cũng chứa $3$ điểm tạo thành tam giác có diện tích nhiều nhất là $\dfrac{6}{25}$.*

Do $\dfrac{1}{4} = 0{,}25 > \dfrac{6}{25} = 0{,}24$ nên định lý *M. Kahle* mạnh hơn kết quả của Bài toán 3. Tuy nhiên chứng minh của *Kahle* khá phức tạp và dài dòng nên không thể trình bày ở trong bài báo này được, bạn đọc quan tâm có thể xem trong [1].

Sau khi chứng minh định lý của mình, *Kahle* đã nêu một câu hỏi rất tự nhiên như sau.

**Bài toán Mở.** *"Tìm $\alpha$ nhỏ nhất sao cho $5$ điểm bất kỳ trong tam giác có diện tích $1$ luôn chứa ba điểm tạo thành tam giác có diện tích lớn nhất là $\alpha$"*.

*Kahle* đã xác định được giới hạn dưới của $\alpha$ trong bài toán mở là $\alpha \ge \dfrac{1}{6}$. Điều này được suy ra một cách hiển nhiên bởi cấu hình hình 5 xếp đặt khéo léo bởi *Kahle* dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h5.svg' | relative_url }}" alt="Hình 5 — Cấu hình 5 điểm của Kahle">
  <figcaption>Hình 5</figcaption>
</figure>

Các điểm $B$ và $E$ là trung điểm của các cạnh bên, trong khi $C$ và $D$ chia đáy tam giác đều thành ba phần bằng nhau. Các tam giác $ABC, ADE, BCD$ và $CDE$ đều có diện tích bằng $\dfrac{1}{6}$.

Tất nhiên, định lý Kahle cho ta giới hạn trên: $\alpha \le \dfrac{6}{25}$. Và *Kahle* đã đưa ra phỏng đoán giá trị chính xác của $\alpha$:

**Phỏng đoán Kahle.** $\alpha = \dfrac{1}{6}$.

Có thể vẽ lại cấu hình của *Phỏng đoán Kahle* như sau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h6.svg' | relative_url }}" alt="Hình 6 — Phỏng đoán của Kahle α = 1/6">
  <figcaption>Hình 6. Phỏng đoán của Kahle $\alpha = \dfrac{1}{6}$</figcaption>
</figure>

Tuy nhiên, gần đây hai nhà toán học Pháp là *Francesco De Comité* và *Jean-Paul Delahaye* của Đại học Khoa học và Công nghệ Lille đã đưa ra một phản ví dụ cho Phỏng đoán Kahle và đồng thời cũng nêu ra một phỏng đoán mới cho giá trị của $\alpha$. Họ cũng đã đưa ra cấu hình dưới đây (h.7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h7.svg' | relative_url }}" alt="Hình 7 — Một phỏng đoán mới cho N = 5: α = 3 - 2√2">
  <figcaption>Hình 7. Một phỏng đoán mới cho $N = 5$: $\alpha = 3 - 2\sqrt{2}$ ($N$ là số điểm)</figcaption>
</figure>

Hình 7 cho thấy một cách sắp xếp mới gồm $5$ điểm bên trong một tam giác đều có diện tích đơn vị, chúng cho thấy rằng
$$\alpha \ge 3 - 2\sqrt{2} \approx 0{,}17157287\dots$$
(tất cả các tam giác được tạo bởi $3$ điểm trong số $5$ điểm đã cho có diện tích lớn hơn hoặc bằng $3 - 2\sqrt{2}$).

Họ cũng đã chứng minh được rằng $\alpha \le 121/625 = 0{,}1936$. Một chứng minh phức tạp, bạn đọc quan tâm có thể xem trong [2].

### III. Mở rộng ra không gian

Hoàn toàn tự nhiên ta có thể xét bài toán tương tự trong không gian:

*"Cho trước tứ diện $ABCD$ có thể tích bằng $V$. Gọi $k$ là số tự nhiên có tính chất là trong $k$ điểm được đặt bên trong tứ diện luôn có $4$ điểm là đỉnh của tứ diện có thể tích không vượt quá $\dfrac{V}{8}$. Hãy xác định số $k$ nhỏ nhất có thể ($k_{\min}$)?"* $\quad (*)$

Nếu trong $k$ điểm có $4$ điểm đồng phẳng thì tứ diện tạo bởi $4$ điểm này có thể tích bằng $0$, khi đó bài toán đặt ra sẽ không còn ý nghĩa. Bởi vậy ta quy ước trong $k$ điểm đã cho không có $4$ điểm nào đồng phẳng.

Để có thể xác định sự tồn tại của $k$ trong bài toán không gian $(*)$, ta vẫn có thể sử dụng nguyên lý Dirichlet về các chuồng chim, và ta có kết quả sau.

**Bài toán 1'.** *Cho $25$ điểm trong một tứ diện $ABCD$ (nghĩa là ở bên trong hoặc trên các mặt) có thể tích $V$, chứng minh rằng có bốn điểm trong số $25$ điểm đó tạo thành một tứ diện có thể tích lớn nhất là $\dfrac{V}{8}$.*

**Chứng minh.** Giả sử $ABCD$ là tứ diện có thể tích $V$, đường cao hạ từ đỉnh $A$ có độ dài $h$. Ta xây dựng các lồng chim như sau: Trên cạnh $AB$ ta đặt $7$ điểm $B_i$ ($i = 1, \dots, 7$) sao cho $\dfrac{AB_i}{AB} = \dfrac{\sqrt[3]{i}}{2}$ ($i = \overline{1, 7}$). Sau đó dựng $7$ mặt phẳng đi qua $B_i$ và song song với đáy $BCD$ của tứ diện $ABCD$. Các mặt phẳng song song đó cắt các cạnh $AC$ và $AD$ tương ứng tại các điểm $C_i$ và $D_i$ (xem hình 8).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h8.svg' | relative_url }}" alt="Hình 8 — Chia tứ diện ABCD bởi 7 mặt phẳng song song với đáy BCD">
  <figcaption>Hình 8</figcaption>
</figure>

Từ cách xây dựng trên ta suy ra ngay: $\triangle B_iC_iD_i \sim \triangle BCD$ ($i = 1, \dots, 7$) với hệ số tỷ lệ là $\dfrac{\sqrt[3]{i}}{2}$ tương ứng. Cũng vậy đường cao $h_i$ hạ từ đỉnh $A$ của tứ diện $AB_iC_iD_i$ cũng có tỷ lệ $\dfrac{h_i}{h} = \dfrac{\sqrt[3]{i}}{2}$. Từ đó suy ra thể tích $V_{AB_iC_iD_i}$ của tứ diện $AB_iC_iD_i$ và thể tích $V$ của tứ diện $ABCD$ có tỷ lệ:
$$\frac{V_{AB_iC_iD_i}}{V} = \left(\frac{\sqrt[3]{i}}{2}\right)^3 = \frac{i}{8}, \quad (i = 1, \dots, 7).$$

Vì thế $7$ mặt phẳng song song ở trên đã chia tứ diện $ABCD$ thành $8$ phần có thể tích bằng nhau và bằng $V/8$ (bao gồm $1$ tứ diện và $7$ khối chóp tam giác cụt). Đó là $8$ chuồng chim của ta. Với $25$ điểm nằm bên trong tứ diện, theo nguyên lý Dirichlet sẽ luôn có một phần chứa ít nhất $4$ điểm, do phần đó có thể tích bằng $V/8$. Nên Bài toán 1' đã được chứng minh.

Vậy là $k$ tồn tại. Vấn đề là liệu ta có thể giảm số $25$ điểm xuống nữa không? Câu trả lời là giảm được. Vẫn sử dụng nguyên lý Dirichlet ta có kết quả sau.

**Bài toán 2'.** *Cho $16$ điểm trong một tứ diện $ABCD$ (nghĩa là ở bên trong hoặc trên các mặt) có thể tích $V$, chứng minh rằng có bốn điểm trong số $16$ điểm đó tạo thành một tứ diện có thể tích lớn nhất là $\dfrac{V}{8}$.*

**Chứng minh.** Vẫn sử dụng hình 8, nhưng bây giờ ta chia tứ diện $ABCD$ thành $5$ phần bao gồm: tứ diện $AB_1C_1D_1$ có thể tích $V/8$, hình chóp tam giác cụt $B_7C_7D_7.BCD$ có thể tích $V/8$, và $3$ hình chóp tam giác cụt $B_iC_iD_i.B_{i+2}C_{i+2}D_{i+2}$ ($i = 1, 3, 5$) có thể tích $V/4$.

Không khó khăn lắm ta có thể chứng minh rằng: *"Tứ diện nội tiếp trong hình chóp tam giác cụt $B_iC_iD_i.B_{i+2}C_{i+2}D_{i+2}$ có thể tích lớn nhất khi đáy của nó là $\triangle B_{i+2}C_{i+2}D_{i+2}$ và một đỉnh thuộc $\triangle B_iC_iD_i$"*. Gọi thể tích lớn nhất của tứ diện nội tiếp đó là $V_i$.

Từ chứng minh của Bài toán 1' ta thấy rằng đường cao của hình chóp tam giác cụt $B_iC_iD_i.B_{i+2}C_{i+2}D_{i+2}$ (và cũng là đường cao của tứ diện nội tiếp trong nó có thể tích lớn nhất) là $\left(\dfrac{\sqrt[3]{i+2}}{2} - \dfrac{\sqrt[3]{i}}{2}\right)h$. Vì thế ta suy ra rằng:
$$V_i = \left(\frac{\sqrt[3]{i+2}}{2} - \frac{\sqrt[3]{i}}{2}\right)\left(\frac{\sqrt[3]{i+2}}{2}\right)^2 \times V \quad (i = 1, 3, 5).$$

Do đó:
$$\frac{V_i}{V} = \left(\frac{\sqrt[3]{i+2}}{2} - \frac{\sqrt[3]{i}}{2}\right)\left(\frac{\sqrt[3]{i+2}}{2}\right)^2 = \frac{i+2}{8} - \frac{\sqrt[3]{i(i+2)^2}}{8} \quad (i = 1, 3, 5).$$

- Với $i = 1$ ta có: $\dfrac{V_1}{V} = \dfrac{3}{8} - \dfrac{\sqrt[3]{9}}{8} < \dfrac{3}{8} - \dfrac{\sqrt[3]{2^3}}{8} = \dfrac{3}{8} - \dfrac{2}{8} = \dfrac{1}{8}$.
- Với $i = 3$ ta có: $\dfrac{V_3}{V} = \dfrac{5}{8} - \dfrac{\sqrt[3]{75}}{8} < \dfrac{5}{8} - \dfrac{\sqrt[3]{4^3}}{8} = \dfrac{5}{8} - \dfrac{4}{8} = \dfrac{1}{8}$.
- Với $i = 5$ ta có: $\dfrac{V_5}{V} = \dfrac{7}{8} - \dfrac{\sqrt[3]{245}}{8} < \dfrac{7}{8} - \dfrac{\sqrt[3]{6^3}}{8} = \dfrac{7}{8} - \dfrac{6}{8} = \dfrac{1}{8}$.

Cho nên $V_i < \dfrac{V}{8}$ ($\forall i = 1, 3, 5$) $(*)$.

Theo nguyên lý Dirichlet với $16$ điểm trong tứ diện $ABCD$ được chia thành $5$ phần như trên thì luôn có một phần chứa ít nhất $4$ điểm. Nếu phần đó là tứ diện $AB_1C_1D_1$ có thể tích $V/8$ hay hình chóp tam giác cụt $B_7C_7D_7.BCD$ có thể tích $V/8$ thì bài toán được chứng minh xong. Còn nếu phần đó là một trong các hình chóp cụt $B_iC_iD_i.B_{i+2}C_{i+2}D_{i+2}$ ($i = 1, 3, 5$) có thể tích $V/4$, thì theo chứng minh trên bốn điểm đó tạo thành tứ diện có thể tích lớn nhất là $V_i < \dfrac{V}{8}$ ($i = 1, 3, 5$). Bài toán 2' đã được chứng minh xong.

Số $16$ có thể giảm được nữa hay không? Hiện tại người ta vẫn chưa biết, bởi thế Bài toán không gian $(*)$ ở trên vẫn là một *bài toán mở*.

Để xác định chặn dưới của $k_{\min}$, trước tiên hãy chú ý tới Bổ đề sau.

**Bổ đề.** *Các đoạn nối các đỉnh của tứ diện với các giao điểm của các đường trung tuyến của các mặt đối diện cắt nhau tại một điểm – gọi là trọng tâm của tứ diện và được nó chia tại điểm này theo tỷ lệ $3:1$, tính từ đỉnh.*

**Chứng minh.** Cho tứ diện $ABCD$, $O$ là giao điểm của các đường trung tuyến của tam giác $ABC$, $P$ là giao điểm của các đường trung tuyến của tam giác $BCD$, $R$ là giao điểm của các đoạn thẳng $DO$ và $AP$ (h.9).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-h9.svg' | relative_url }}" alt="Hình 9 — Trọng tâm R của tứ diện ABCD và mặt cắt AQD">
  <figcaption>Hình 9</figcaption>
</figure>

Xét tam giác $AQD$. Các điểm $O$ và $P$ chia các cạnh tương ứng theo tỉ lệ $2:1$. Ta chứng minh rằng điểm $R$ chia $DO$ và $AP$ theo tỉ lệ $3:1$. Trong tam giác $APQ$, vẽ $OS$ song song với $AP$. Nó sẽ chia đoạn $PQ$ theo tỷ lệ $2:1$. Nếu đoạn $SQ$ được lấy là $1$, thì đoạn $PS$ sẽ bằng $2$ do vậy đoạn $DP$ sẽ bằng $6$. Các đoạn $DR$ và $RO$ giống như $DP$ và $PS$, tức là $DR : RO = 6 : 2 = 3 : 1$. Tương tự, ta cũng chứng minh được rằng điểm $R$ chia đoạn $AP$ theo tỉ lệ $3:1$. Đoạn nối các đỉnh $B$ và $C$ với trọng tâm của các mặt đối diện cũng sẽ chia đoạn $DO$ theo tỷ lệ $3:1$ và do đó chúng sẽ đi qua điểm $R$. Đây chính là điều cần phải chứng minh.

Từ Bổ đề trên ta có ngay $RO : DO = 1 : 4$, theo tỷ số này ta dễ dàng suy ra thể tích của tứ diện $RBCD$ bằng $\dfrac{1}{4}$ thể tích của tứ diện $ABCD$. Tương tự thể tích của ba tứ diện $RABC, RABD, RACD$ cũng bằng $\dfrac{1}{4}$ thể tích của tứ diện $ABCD$. Bởi vậy nếu với $5$ điểm đã cho ta chọn $4$ điểm trùng với $4$ đỉnh của tứ diện và $1$ điểm trùng với trọng tâm $R$ của tứ diện $ABCD$ thì không có $4$ điểm nào trong số $5$ điểm ấy tạo thành tứ diện có thể tích $\le \dfrac{V}{8}$ cả. Do đó ta có $k_{\min} > 5$.

Một số tính chất thú vị của tứ diện, bạn đọc có thể tìm thấy trong tài liệu tham khảo [3].

*Bạn đọc thân mến!* Vậy thì $k_{\min}$ của bài toán không gian sẽ bằng bao nhiêu? Chỉ biết rằng với những kết quả đạt được ở trên thì: $5 < k_{\min} \le 16$. Và Bài toán vẫn chờ các bạn trẻ yêu toán của TH&TT sẽ cùng tiếp sức để giải quyết.

### Tài liệu tham khảo

1. Matthew Kahle. *Points in a triangle forcing small triangles*. arXiv:0811.2449v1.
2. `http://www.lifl.fr/~decomite/triangle/triangles.html`
3. Понарин Я. П. *Треугольники и тетраэдры*.
4. Alexander Soifer. *How Does One Cut A Triangle*.
