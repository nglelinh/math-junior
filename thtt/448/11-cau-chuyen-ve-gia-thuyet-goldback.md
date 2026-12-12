---
layout: thtt_article
title: "Câu chuyện về Giả thuyết Goldback"
slug: "11-cau-chuyen-ve-gia-thuyet-goldback"
section: "Bạn có biết?"
author: "Đặng Hùng Thắng (GV ĐHKHTN, ĐHQG Hà Nội)"
issue: 448
month: "10"
year: 2014
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/448/11-cau-chuyen-ve-gia-thuyet-goldback/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/header-ban-co-biet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

Tiếp tục câu chuyện về các giả thuyết trong lí thuyết số mà chưa có lời giải (xem bài *"Giả thuyết số nguyên tố sinh đôi và Yitang Zhang"* TH&amp;TT số 443, tháng 5/2014) trong bài này chúng tôi muốn kể với các bạn câu chuyện về *Giả thuyết Goldback*, một giả thuyết cực kì nổi tiếng trong lí thuyết số.

## I. Giả thuyết Goldback

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/goldbach.webp' | relative_url }}" alt="Nhà Toán học Đức Christian Goldbach">
  <figcaption>Nhà Toán học Đức Christian Goldbach (1690–1764)</figcaption>
</figure>

Goldback (1690–1764) là một luật sư người Đức. Ông rất yêu thích toán học và thường làm toán trong những lúc rỗi rãi để giải trí. Ngày 7-6-1742, trong một bức thư gửi cho Euler, nhà toán học vĩ đại nhất lúc đó, Goldback đã nêu giả thuyết sau đây:

> *"Mỗi số chẵn lớn hơn $2$ đều biểu diễn được thành tổng của hai số nguyên tố."*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/goldbach-letter.webp' | relative_url }}" alt="Bức thư của Goldbach gửi Euler ngày 7-6-1742">
  <figcaption>Bức thư của Goldbach gửi Euler ngày 7-6-1742</figcaption>
</figure>

Trong thư trả lời ngày 30-6-1742, Euler viết: *"Tôi tin rằng giả thuyết này hoàn toàn đúng nhưng tôi vẫn chưa thể chứng minh được."*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/euler.webp' | relative_url }}" alt="Nhà Toán học Thụy Sĩ Leonhard Euler">
  <figcaption>Nhà Toán học Thụy Sĩ Leonhard Euler</figcaption>
</figure>

Ta có thể kiểm tra bằng tay *Giả thuyết Goldback* với những số nhỏ. Chẳng hạn: $4 = 2 + 2$; $6 = 3 + 3$; $8 = 3 + 5$; $10 = 3 + 7$; $12 = 5 + 7$; $14 = 7 + 7$; $16 = 5 + 11$; $18 = 7 + 11$; $20 = 7 + 13$; $48 = 19 + 29$; $100 = 3 + 97$.

Giống như *định lí lớn Fermat* hay *Giả thuyết số nguyên tố sinh đôi*, giả thuyết Goldback được phát biểu cực kì đơn giản, rất dễ hiểu nhưng lại vô cùng khó chứng minh. Năm 1900 tại Đại hội Toán học Quốc tế ở Paris, *giả thuyết Goldback* đã được nhà toán học vĩ đại Hilbert đưa vào danh sách 23 bài toán khó nhất chưa có lời giải mà thế kỉ 19 thách thức thế kỉ 21. Đã có khá nhiều nhà toán học lớn đã quan tâm và cố gắng tấn công giả thuyết này nhưng cho đến nay (năm 2014) vẫn chưa ai chứng minh hay bác bỏ được giả thuyết này mặc dù có đạt được những bước tiến nhất định. Sau đây là một số kết quả đáng chú ý nhất, củng cố niềm tin cho giả thuyết Goldback:

1) Với sự trợ giúp của các siêu máy tính, *T. Oliveira e Silva* đã viết một chương trình cho siêu máy tính kiểm tra. Máy tính đã xác nhận rằng *giả thuyết Goldback* đúng cho mọi số chẵn bé hơn $4 \cdot 10^{18}$ *(bản in gốc ghi nhầm $4 \cdot 10^8$)*.

2) Để đánh giá mức độ "dày đặc" của tập hợp vô hạn các số nguyên dương người ta đưa ra khái niệm *mật độ* của một tập các số nguyên dương. Cho tập $A$ các số nguyên dương. Kí hiệu $A_n$ là tập các phần tử của $A$ không vượt quá $n$ và $|A_n|$ là số phần tử của $A_n$. Nếu tỉ số $\dfrac{|A_n|}{n}$ có giới hạn khi $n$ tiến ra vô cùng thì giới hạn đó được gọi là *mật độ* của $A$ và kí hiệu là $d(A)$:

$$d(A) = \lim \frac{|A_n|}{n}.$$

Nếu giới hạn đó không tồn tại ta nói tập $A$ không có mật độ. Khi chọn ngẫu nhiên một số trong tập $\{1, 2, \dots, n\}$ thì xác suất để số được chọn thuộc $A$ là $\dfrac{|A_n|}{n}$. Thành thử $d(A)$ có thể xem như xác suất chọn được một số thuộc $A$ khi ta chọn ngẫu nhiên một số nguyên dương.

*Một số tính chất và ví dụ về mật độ:*
- $0 \le d(A) \le 1$.
- Nếu $A$ có mật độ thì $A^C$, phần bù của $A$ trong tập số nguyên dương, cũng có mật độ và $d(A^C) = 1 - d(A)$.
- Tập các số chính phương có mật độ bằng $0$.
- Tập các số dạng $ak + b$ với $a, b$ là các số nguyên dương cho trước có mật độ là $\dfrac{1}{a}$. Nói riêng, tập các số chẵn (dạng $2k$) và tập các số lẻ (dạng $2k + 1$) có mật độ bằng nhau và bằng $\dfrac{1}{2}$.
- Tập các số không có ước chính phương có mật độ là $\dfrac{6}{\pi^2}$.
- Tập các số nguyên tố có mật độ bằng $0$.
- Không phải tập số nguyên nào cũng có mật độ. Chẳng hạn tập các số có một số lẻ các chữ số trong biểu diễn cơ số 2 là tập không có mật độ.

Năm 1975, hai nhà toán học *H. Montgomery* và *R.C. Vaughan* chứng minh được định lí sau: *"Tồn tại các hằng số dương $c, C$ và số nguyên dương $n_0$ sao cho với mọi $n > n_0$ số các số chẵn bé hơn $n$ mà không biểu diễn được thành tổng của hai số nguyên tố sẽ không vượt quá $Cn^{1-c}$. Từ đó suy ra tập các số chẵn mà không biểu diễn được thành tổng của hai số nguyên tố có mật độ bằng $0$."*

Từ kết quả trên ta suy ra kết quả do hai nhà toán học *Chudakov* và *Van der Corput* tìm được trước đó: Kí hiệu $p(n)$ là xác suất để khi chọn ngẫu nhiên một số chẵn không vượt quá $n$ ta được một số viết được thành tổng của hai số nguyên tố. Khi đó ta có $\lim p(n) = 1$. Điều đó có nghĩa là *"Nếu chọn ngẫu nhiên một số chẵn thì 'hầu chắc chắn' số chẵn đó sẽ biểu diễn được thành tổng của hai số nguyên tố."*

3) Năm 1930, nhà toán học *L. Schnirelmann* đã chứng minh rằng: *"Mọi số chẵn lớn hơn $2$ đều được biểu diễn thành tổng của không quá $800000$ số nguyên tố."* Nhiều nhà toán học đã cố gắng cải tiến hơn nữa kết quả trên. Kết quả tốt nhất theo hướng này cho đến nay thuộc về nhà toán học *Olivier Ramaré* công bố năm 1995 với định lí sau: *"Mỗi số chẵn lớn hơn $2$ đều được biểu diễn được thành tổng của không quá sáu số nguyên tố."*

## II. Giả thuyết Goldback yếu

Nếu mỗi số chẵn lớn hơn $2$ biểu diễn được thành tổng của hai số nguyên tố thì mỗi số lẻ lớn hơn $5$ sẽ biểu diễn được thành tổng của ba số nguyên tố. Thật vậy giả sử $n$ là số lẻ lớn hơn $5$. Khi đó $n - 3$ là số chẵn lớn hơn $2$. Do đó $n - 3 = p + q$ với $p, q$ là hai số nguyên tố. Vậy $n = 3 + p + q$.

Như vậy nếu *giả thuyết Goldback* đúng thì giả thuyết *"Mọi số lẻ lớn hơn $5$ đều biểu diễn được thành tổng của ba số nguyên tố"* cũng đúng. Giả thuyết này được gọi là **giả thuyết Goldback yếu**. Thay vì tấn công trực diện giả thuyết Goldback, nhiều nhà toán học tìm cách công phá giả thuyết Goldback yếu.

Năm 1937, nhà toán học *Vinogradov* đã đạt được một kết quả đột phá khi giải quyết giả thuyết Goldback yếu. Ông chứng minh được rằng: *"Tồn tại số nguyên dương $C$ sao cho mỗi số lẻ lớn hơn $C$ đều viết được thành tổng của ba số nguyên tố."* Tuy nhiên Vinogradov chỉ chứng minh sự tồn tại của hằng số $C$ mà không chỉ ra độ lớn của nó. Gọi $K$ là tập hợp các số nguyên dương $C$ có tính chất *"mỗi số lẻ lớn hơn $C$ đều viết được thành tổng của $3$ số nguyên tố"*. Kết quả của Vinogradov đã xác nhận là $K \ne \varnothing$ và giả thuyết Goldback yếu nói rằng "$\min K = 5$".

- Năm 1956, một học trò của Vinogradov là *K. Borozdin* chỉ ra $3^{14348907} \in K$ (số này có $6846169$ chữ số thập phân).
- Năm 1989, hai nhà toán học *Chen* và *Wang* đã hạ thấp cận trên của $\min K$ bằng cách chỉ ra $10^{43000} \in K$.
- Năm 2002, hai nhà toán học *Liu Ming-Chit* và *Wang Tian-Ze* chỉ ra $2 \cdot 10^{1346} \in K$.
- Từ kết quả của *Olivier Ramaré*, suy ra mọi số lẻ lớn hơn $5$ đều biểu diễn được thành tổng của không quá bảy số nguyên tố.
- Năm 2012, *Terence Tao* (giải thưởng Fields năm 2006) đã chứng minh mọi số lẻ lớn hơn $5$ đều biểu diễn được thành tổng của không quá năm số nguyên tố.
- Cuối cùng vào năm 2013, một tin vui đến với các nhà toán học, giả thuyết Goldback yếu *"Mọi số lẻ lớn hơn $5$ đều biểu diễn được thành tổng của ba số nguyên tố"* đã được chứng minh là đúng. Tác giả của nó là nhà toán học người Peru **Harald Andrés Helfgott** (sinh năm 1977, nhận học vị Tiến sĩ Toán tại Đại học Princeton năm 2003 và hiện đang là giáo sư tại École Normale Supérieure, Paris, Pháp).

Một điều trùng hợp lí thú là cũng vào năm 2013 đáng ghi nhớ ấy, nhà toán học *Yitang Zhang* (sinh năm 1955, giáo sư Đại học New Hampshire, Mỹ) đã chứng minh rằng: *"Tồn tại số nguyên dương $k \le 70000000$ sao cho có vô số cặp số nguyên tố $(p, q)$ ở đó $p$ và $q$ là hai số nguyên tố đứng cạnh nhau và $q - p = k$."* Công trình của ông được đăng ở tập 179 tạp chí *Annals of Mathematics* (tháng 3 năm 2014). Với thành tựu này Zhang đã được mời báo cáo tại phiên họp toàn thể của Đại hội Toán học Thế giới năm 2014 ở Seoul (Hàn Quốc), được nhận giải thưởng Rolf Schock (trị giá 93.000 USD) và giải thưởng Ostrowski (trị giá 85.000 USD).

## III. Lời kết

Chúng ta chưa biết làm thế nào hoặc khi nào giả thuyết Goldback sẽ được giải quyết. Có thể 5 năm, 10 năm, 20 năm mà cũng có thể hàng trăm năm hoặc lâu hơn nữa. Giả thuyết Goldback hiện vẫn đang đứng sừng sững như đỉnh núi Everest thách thức trí tuệ con người. Chinh phục đỉnh Everest là một việc cực kì khó khăn, cái giá phải trả là cực kì đắt, thậm chí có thể bằng chính mạng sống của mình. Tuy nhiên, các nhà leo núi vẫn cứ tiến lên, tiếp tục cắm thêm những cột mốc mới với niềm tin và hy vọng rằng một khi đã lên tới đỉnh, quang cảnh mở ra sẽ thật tuyệt vời và tên tuổi của người chinh phục sẽ được lưu danh mãi mãi.
