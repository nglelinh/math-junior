---
layout: thtt_article
title: "Con đường từ... hàm số lôgarít đến... hàm số mũ"
slug: "01-con-duong-tu-ham-so-logarit-den-ham-so-mu"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Dương Thụy"
issue: 155
month: "5–6"
year: 1987
magazine_pages: "1–3"
lang: vi
permalink: /thtt/155/01-con-duong-tu-ham-so-logarit-den-ham-so-mu/
---

Cho đến nay, những hiểu biết ban đầu về lôgarít được trình bày từ một bảng so sánh giữa một cấp số cộng và một cấp số nhân. Việc so sánh này được nêu ra đã lâu, từ trước cả năm 1614 là năm xuất bản bảng lôgarít đầu tiên — một công trình lao động bền bỉ suốt 34 năm trời của J. Nêpe. Chẳng hạn, có thể tìm thấy trong tác phẩm *«Nguồn gốc số học»* (1472) của nhà toán học Irăng An Kasi, hoặc chi tiết hơn, trong cuốn *«Số học thuần túy»* của Mikhain Stíphen, ở đó có bảng:

| $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $1/8$ | $1/4$ | $1/2$ | $1$ | $2$ | $4$ | $8$ | $16$ |

dòng trên là một cấp số cộng, dòng dưới là một cấp số nhân.

Trong các công trình của nhiều nhà toán học ở thế kỷ XVII, như Xen Vinxen (1647), Phecma (1657), Meccatô (1668) đã nêu sự liên hệ giữa giá trị $\log x$ với diện tích của một hình được giới hạn phía dưới bởi một phần của trục hoành từ $1$ đến $x$, hai bên bởi những phần của đường thẳng song song với trục tung, còn phía trên bởi một phần của nhánh hypecbôn $y = 1/x$ (phần có kẻ gạch ở hình 1). Sự liên hệ này được biểu thị bởi công thức:

$$\ln x = \int_{1}^{x} \frac{dt}{t}.$$

Trong bài giảng nổi tiếng *«Toán sơ cấp với quan điểm cao cấp»* năm 1907–1908, Klây đã đề nghị dùng công thức này làm cơ sở để xây dựng lý thuyết lôgarít trong giáo trình toán phổ thông. Còn định nghĩa hàm số lôgarít như là hàm số ngược của hàm số mũ như ở trường phổ thông hiện nay được Ơle nêu ra năm 1748 trong cuốn *«Nhập môn giải tích vô hạn»*. Như vậy là phải trải qua 134 năm kể từ khi lôgarít được đề nghị đưa ra sử dụng (1614), chúng ta mới xác định định nghĩa lôgarít làm cơ sở cho giáo trình toán phổ thông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-01-hinh-1-hyperbol.svg' | relative_url }}" alt="Hình 1: Diện tích hình thang cong dưới nhánh hypecbol y = 1/x từ 1 đến x">
  <figcaption>Hình 1: Liên hệ giữa $\ln x$ và diện tích hình giới hạn bởi trục hoành và nhánh hypecbôn $y = 1/x$.</figcaption>
</figure>

Bài báo này trình bày *lý thuyết hình học của lôgarít* dựa theo quan điểm của Klây. Nó không đòi hỏi những hiểu biết về tích phân cũng như giới hạn, mà chủ yếu chỉ cần đến những kiến thức ở lớp đầu bậc PTTH. Khái niệm lôgarít được định nghĩa bằng hình học cho phép suy ra ngay được một số tính chất của nó đồng thời còn cho phép từ đó suy ra khái niệm và tính chất của lũy thừa.

Để đơn giản, chúng ta chỉ giới hạn ở hệ thống lôgarít với cơ số lớn hơn $1$. Nhờ công thức

$$\log_a x = \frac{\ln x}{\ln a}$$

mà định nghĩa lôgarít với cơ số $a > 1$ (xem mục 3) được áp dụng cho cả trường hợp $0 < a < 1$.

## 1. Hàm số biểu diễn diện tích một hình

Trước hết ta đi từ một hàm số đơn giản nhất (hàm hằng) cùng đồ thị của nó để đến một hàm số khác biểu diễn diện tích một hình.

Trên hình 2 biểu diễn đường thẳng $y = 2$ song song với trục $Ox$. Cứ với mỗi giá trị dương $x$ đều ứng với tung độ bằng $2$ và với diện tích hình chữ nhật $2x$. Như vậy, diện tích các hình chữ nhật trên hình 2 được biểu diễn bởi hàm số bậc nhất $y = 2x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-02-hinh-2-ham-hang.svg' | relative_url }}" alt="Hình 2: Đồ thị hàm hằng y = 2 và diện tích hình chữ nhật 2x">
  <figcaption>Hình 2: Diện tích hình chữ nhật ứng với đường thẳng $y = 2$.</figcaption>
</figure>

Ta chuyển sang hình 3 biểu diễn đường thẳng $y = 2x$. Với mỗi giá trị dương $x$ tùy ý đều ứng với không những tung độ $2x$ mà cả diện tích tam giác vuông $\frac{1}{2} \cdot x \cdot 2x = x^2$. Do đó diện tích các tam giác trên hình 3 được biểu diễn bởi hàm số $y = x^2$.

Trong hai thí dụ trên, ta giả thiết $x > 0$. Nếu $x < 0$ thì ở trường hợp thứ nhất, diện tích hình chữ nhật tương ứng là âm ($2x < 0$), còn trong trường hợp thứ hai, diện tích tam giác là dương ($x^2 > 0$). Để xác định dấu cho mọi trường hợp, ta qui ước: đi từ gốc $O$ đến điểm có hoành độ $x$ và tiếp tục theo chu vi của hình, nếu ngược chiều kim đồng hồ thì diện tích được xem là dương còn nếu cùng chiều kim đồng hồ thì xem là âm. Như vậy, ở hai thí dụ trên, hàm số $2x$ và $x^2$ biểu diễn diện tích ứng với cả trường hợp $x < 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-03-hinh-3-ham-bac-nhat.svg' | relative_url }}" alt="Hình 3: Đường thẳng y = 2x và diện tích tam giác x^2">
  <figcaption>Hình 3: Diện tích tam giác ứng với đường thẳng $y = 2x$.</figcaption>
</figure>

## 2. Hàm số lôgarít

Bây giờ ta khảo sát đồ thị hàm số $y = k/x$ và chỉ giới hạn ở giá trị $k$ dương. Trên hình 4 là đồ thị hàm số $y = k/x$ với $x > 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-04-hinh-4-ham-logarit.svg' | relative_url }}" alt="Hình 4: Đồ thị hàm số y = k/x và hình thang cong ABCD">
  <figcaption>Hình 4: Diện tích hình $ABCD$ xác định hàm số lôgarít $\log x$.</figcaption>
</figure>

Chúng ta xem diện tích hình $ABCD$ là một hàm số của $x$. Ở đây, ta bắt đầu tính trên trục $Ox$ từ điểm $A$ có hoành độ $1$.

Diện tích hình này xác định một hàm số mới gọi là *hàm số lôgarít* của $x$, kí hiệu: $\log x$.

Từ định nghĩa này suy ra ngay được rằng $\log x$ dương khi $x > 1$ và âm khi $x < 1$. Đương nhiên khi $x = 1$ thì diện tích hình bằng $0$: $\log 1 = 0$. Chú ý rằng khi $x$ tăng thì diện tích hình cũng tăng: $\log x$ tăng theo $x$.

Ta có thể tính giá trị gần đúng của $\log x$ với độ chính xác cho trước. Chẳng hạn, ta phải tính $\log 2$. Muốn vậy, ta chia đoạn $[1; 2]$ trên $Ox$ (hình 5) thành một số phần bằng nhau, chẳng hạn làm 10 phần, tương ứng với 10 đường vạch song song với $Oy$. Để tính gần đúng, ta tính diện tích các hình chữ nhật được giới hạn bởi các đường vạch. Nếu chọn chiều cao là tung độ ứng đường vạch bên trái, ta có số đo diện tích gần đúng thừa, còn nếu chọn là đường vạch bên phải, ta được giá trị gần đúng thiếu. Kết quả ta có hai *hình bậc thang* mà giá trị $\log 2$ nằm giữa các số đo diện tích hai hình này. Biết chiều ngang mỗi hình chữ nhật là $0{,}1$, ta có giá trị gần đúng thiếu bằng:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-05-hinh-5-hinh-bac-thang.svg' | relative_url }}" alt="Hình 5: Hình bậc thang tính gần đúng log 2 trên đoạn [1; 2]">
  <figcaption>Hình 5: Chia đoạn $[1; 2]$ thành các phần bằng nhau để ước lượng $\log 2$.</figcaption>
</figure>

$$\begin{aligned}
&0{,}1\left(\frac{k}{1{,}1} + \frac{k}{1{,}2} + \frac{k}{1{,}3} + \frac{k}{1{,}4} + \frac{k}{1{,}5} + \frac{k}{1{,}6} + \frac{k}{1{,}7} + \frac{k}{1{,}8} + \frac{k}{1{,}9} + \frac{k}{2}\right) \\
&\approx 0{,}1k\,(0{,}91 + 0{,}83 + 0{,}77 + 0{,}71 + 0{,}67 + 0{,}62 + 0{,}59 + 0{,}56 + 0{,}53 + 0{,}50) = 0{,}671k.
\end{aligned}$$

Tương tự, giá trị gần đúng thừa bằng $0{,}721k$. Như vậy $0{,}671k < \log 2 < 0{,}721k$.

Giá trị trung bình cộng của hai kết quả cho ta:

$$\log 2 \approx 0{,}696k.$$

Nếu cạnh đáy của hình trên $Ox$ không phải được chia làm 10 mà chia 100 phần thì sẽ được kết quả chính xác hơn 10 lần. Giá trị gần đúng của $\log 2$ với 5 chữ số thập phân là:

$$\log 2 \approx 0{,}69315k.$$

Cũng như thế, ta có thể tính giá trị gần đúng lôgarít của các số khác. Chẳng hạn $\log 3 \approx 1{,}09861k$; $\log 5 \approx 1{,}60944k$; $\log 10 \approx 2{,}30259k$ v.v...

Ta còn có thể tính được lôgarít của những số nhỏ hơn $1$, biết rằng giá trị đó âm, như:

$$\log 0{,}1 \approx -2{,}30259k; \qquad \log 0{,}2 \approx -1{,}60944k; \qquad \log 0{,}5 \approx -0{,}69315k\ \text{v.v...}$$

Nếu ta chọn hệ số $k$ khác nhau, chẳng hạn là $1;\ 2;\ 5;\dots$ thì sẽ được những hàm số lôgarít khác nhau và đều dựng được đồ thị của những hàm số ấy.

Đồ thị một hàm số lôgarít là một đường cong liên tục như đã trình bày trong sách giáo khoa toán phổ thông trung học.

## 3. Cơ số

Với $k = 1$, ta được *lôgarít tự nhiên*, kí hiệu là $\ln$ ($l$ và $n$ là hai chữ đầu tiên của *lôgarithmus* và *natural*). Theo kết quả ở trên $\ln 2 \approx 0{,}69315$; $\ln 3 \approx 1{,}09861\dots$ Nghĩa là $\ln x < 1$ với $x = 2$ và $\ln x > 1$ với $x = 3$, mà hàm số này lại tăng khi $x$ tăng từ $2$ đến $3$. Cho nên, giữa $2$ và $3$ tất phải có một giá trị $x$ để $\ln x$ đúng bằng $1$. Có thể chứng minh rằng tồn tại giá trị đó. Nó bằng $2{,}71828\dots$, được kí hiệu bởi chữ $e$ và gọi là *số Nêpe*, tên nhà toán học xứ Êcốt thế kỷ XVII. Như vậy

$$e \approx 2{,}71828 \quad \text{và} \quad \ln e = 1.$$

Với hệ số $k$ dương bất kỳ, ta dễ dàng thấy rằng: $\log x = k\ln x$.

Bây giờ ta có thể chọn $k$ sao cho $\log x$ bằng $1$ với giá trị cho trước nào đấy của $x > 1$. Chẳng hạn, nếu muốn được hàm số lôgarít nhận giá trị $1$ ứng với $x = 10$ thì chỉ cần chọn $k$ sao cho

$$\log 10 = k\ln 10 = 1,$$

nghĩa là $k = 1 : \ln 10 \approx 1 : 2{,}30259 \approx 0{,}43429$. Khi đó, người ta gọi là *lôgarít thập phân*, ký hiệu $\lg$.

Như vậy $\lg x \approx 0{,}43429\ln x$. Chẳng hạn:

$$\lg 2 \approx 0{,}43429\ln 2 \approx 0{,}30103; \qquad \lg 3 \approx 0{,}43429\ln 3 \approx 0{,}47712\ \text{v.v...}$$

Nói chung, đối với số bất kỳ $a > 1$, có thể chọn được số $k$ sao cho giá trị tương ứng của lôgarít bằng $1$:

$$\log a = k\ln a = 1.$$

Khi $k = 1/\ln a$, ta có hàm số $\log x$ nhận giá trị $1$ khi $x = a$. Ta ký hiệu là $\log_a x$, số $a$ được gọi là *cơ số* của lôgarít. Như vậy

$$\log_a x = \frac{\ln x}{\ln a} \quad \text{và} \quad \log_a a = 1.$$

Rõ ràng là chính lôgarít tự nhiên có cơ số $e$, còn lôgarít thập phân có cơ số là $10$.

*(Còn nữa)*
