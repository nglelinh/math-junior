---
layout: thtt_article
title: "Làm quen với một hình học lạ"
slug: "12-lam-quen-voi-mot-hinh-hoc-la"
section: "Giới thiệu về Toán học cao cấp"
author: "GS. Nguyễn Cảnh Toàn"
issue: 287
month: "05"
year: 2001
magazine_pages: "21–22"
pages: "21–22"
lang: vi
permalink: /thtt/287/12-lam-quen-voi-mot-hinh-hoc-la/
---

*Tạp chí THTT số 10 (268) năm 1999 giới thiệu sách "Ultra non Euclidian Geometry" của giáo sư Nguyễn Cảnh Toàn. Sau đó, thỉnh thoảng giáo sư lại nhận được thư của một bạn đọc ngỏ ý muốn biết sơ qua thế nào là "Hình học siêu phi Ơclit". Thỏa mãn được yêu cầu này thật là khó. Tuy nhiên giáo sư cũng cố gắng lấy ra ba ví dụ đơn giản nhất về một không gian siêu phi Ơclit hai chiều. Qua ba ví dụ này, độc giả có thể thấy cái "lạ" mà chưa thấy được cái "lí" vì muốn thấy được cái "lí" của hình học siêu phi Ơclit trước hết phải thấy được cái "lí" của hình học phi Ơclit đã. Trong một bài báo, khó có thể làm cho những người chỉ mới có học vấn phổ thông hiểu được cái "lí" của hình học phi Ơclit.*

Sau đây, ta sẽ dùng các khái niệm trong hình học thông thường (hình học Ơclit) để xây dựng nên những khái niệm của một thứ hình học lạ. Để phân biệt các khái niệm (như khoảng cách, đường thẳng, vòng tròn) trong hình học thông thường với hình học lạ ta sử dụng danh từ chỉ khái niệm đó có thêm chữ **L** và gạch nối đứng trước. Ví dụ **L – vòng tròn** là vòng tròn trong hình học lạ chứ không phải vòng tròn trong hình học thông thường.

## Định nghĩa L – khoảng cách

Trong một hệ tọa độ Đềcác vuông góc, khoảng cách $d_{AB}$ giữa hai điểm $A(a, a')$ và $B(b, b')$ được cho bởi công thức:
$$d_{AB} = \sqrt{(b - a)^2 + (b' - a')^2}.$$

Nay ta chọn một quy ước khác về khoảng cách giữa hai điểm $A, B$ (trong hình học lạ) gọi là **L – khoảng cách**, kí hiệu là $\sigma_{AB}$ và được xác định trong hình học lạ nhờ các khái niệm trong hình học Ơclit như sau:

Cho một vòng tròn $(K)$ tâm $O$ bán kính $1$ gọi là *vòng tròn cơ sở*. Ta lấy điểm $A'$ thẳng hàng với $O, A$ sao cho $\overline{OA} \cdot \overline{OA'} = 1$.

Ai đã biết phép nghịch đảo thì thấy rõ $A'$ là ảnh của $A$ trong phép nghịch đảo với vòng tròn nghịch đảo là $(K)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p21-h1-nghich-dao.svg' | relative_url }}" alt="Hình 1: Phép nghịch đảo qua vòng tròn cơ sở (K)">
  <figcaption>Hình 1</figcaption>
</figure>

$\sigma_{AB}$ là giá trị (tính bằng radian) nằm trong đoạn $[0, \pi]$ của góc định hướng giữa hai đường thẳng $A'A$ và $A'B$ lấy theo thứ tự đó (góc này xác định sai khác $k\pi$). Nói nôm na (nhưng không chính xác lắm), đó là góc mà đứng ở $A'$ ta nhìn đoạn $AB$.

Định nghĩa này chỉ có nghĩa khi mà nó không phụ thuộc vào thứ tự $A, B$ nghĩa là ta phải có $\sigma_{BA} = \sigma_{AB}$. Quả vậy, nếu ta lấy điểm $B'$ thẳng hàng với $O, B$ sao cho $\overline{OB} \cdot \overline{OB'} = 1$ thì tứ giác $AA'BB'$ là nội tiếp (do $\overline{OA} \cdot \overline{OA'} = \overline{OB} \cdot \overline{OB'}$) và ta có hai góc định hướng bằng nhau $(A'A, A'B) = (B'A, B'B)$ và giá trị thuộc đoạn $[0, \pi]$ của hai vế bằng nhau.

**Chú ý.** Ta xét $A, B$ khác điểm $O$. Nếu một trong hai điểm $A, B$ (ví dụ $A$) nằm trên vòng tròn cơ sở $(K)$ thì $A'$ trùng với $A$ và đường thẳng $AA'$ không xác định. Khi đó ta xác định $\sigma_{AB}$ bằng góc $(B'A, B'B)$. Nếu cả $A$ và $B$ đều nằm trên vòng tròn cơ sở $(K)$ thì $\sigma_{AB}$ không xác định.

Bây giờ ta xét tương quan giữa các khái niệm thông thường với các **L – khái niệm**.

## Ba định lí cơ bản

**Định lí 1.** *Mọi đường thẳng đi qua $O$ sẽ là một **L – đường thẳng đẳng hướng**, nghĩa là khoảng cách $\sigma_{AB}$ giữa bất cứ hai điểm $A, B$ nào của đường đó cũng bằng không.*

Điều này là hiển nhiên vì khi đó hai đường thẳng $A'A$ và $A'B$ luôn trùng nhau.

**Định lí 2.** *Mọi đường thẳng không đi qua $O$ sẽ là một **L – vòng tròn** có vô số **L – tâm** ứng với vô số **L – bán kính**. Quỹ tích tất cả các **L – tâm** là một vòng tròn (thông thường) đi qua $O$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p21-h2-duong-thang-d.svg' | relative_url }}" alt="Hình 2: Đường thẳng d không đi qua O là một L-vòng tròn">
  <figcaption>Hình 2</figcaption>
</figure>

Quả vậy, giả sử $d$ là một đường thẳng không đi qua $O$. Trên $d$ ta lấy một điểm $A'$ cố định bất kì và một điểm $M$ di động. Gọi $A$ là điểm thẳng hàng với $O, A'$ sao cho $\overline{OA} \cdot \overline{OA'} = 1$. Từ $O$ ta hạ đường vuông góc $OH'$ và lấy $H$ thẳng hàng với $O, H'$ sao cho $\overline{OH} \cdot \overline{OH'} = 1$.

$\sigma_{AM}$ được xác định nhờ góc $(A'A, A'M)$ mà góc này không đổi khi $M$ chạy trên $d$. Vậy $\sigma_{AM}$ không đổi khi $M$ chạy trên $d$ nên $d$ là một **L – vòng tròn** tâm $A$, bán kính bằng giá trị thuộc đoạn $[0, \pi]$ của góc $(A'A, A'M)$. Vì $\overline{OA} \cdot \overline{OA'} = \overline{OH} \cdot \overline{OH'} = 1$ nên tứ giác $AA'H'H$ nội tiếp, do đó $\angle HAA' = \angle HH'A' = \dfrac{\pi}{2}$. Vậy điểm $A$ nằm trên vòng tròn đường kính $OH$. Bất cứ điểm nào trên vòng tròn này cũng đều có thể lấy làm **L – tâm** cho **L – vòng tròn** $d$. Ứng với mỗi **L – tâm**, **L – vòng tròn** $d$ lại có một **L – bán kính** tương ứng. Ví dụ, nếu lấy $H$ làm **L – tâm** thì **L – bán kính** tương ứng là $\dfrac{\pi}{2}$.

**Định lí 3.** *Mọi vòng tròn $(K')$ trực giao với vòng tròn cơ sở $(K)$ là một **L – đường thẳng**.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p22-h3-vong-tron-truc-giao.svg' | relative_url }}" alt="Hình 3: Vòng tròn (K') trực giao với vòng tròn cơ sở (K)">
  <figcaption>Hình 3</figcaption>
</figure>

Giả sử $(K')$ là một vòng tròn tâm $O'$ trực giao với $(K)$ (h.3). Thế thì các tiếp tuyến của $(K)$ xuất phát từ $O'$ sẽ tiếp xúc với $(K)$ ở các giao điểm $P, Q$ của $(K)$ và $(K')$.

Cho ba điểm $A, B, C$ trên $(K')$. Ta lấy các điểm $A', B', C'$ theo thứ tự thẳng hàng với các cặp $(O, A)$, $(O, B)$, $(O, C)$ sao cho $\overline{OA} \cdot \overline{OA'} = \overline{OB} \cdot \overline{OB'} = \overline{OC} \cdot \overline{OC'} = 1$ thì $A', B', C'$ đều nằm trên $(K')$ vì $\overline{OA} \cdot \overline{OA'} = \overline{OB} \cdot \overline{OB'} = \overline{OC} \cdot \overline{OC'} = \overline{OP}^2 = \overline{OQ}^2 = 1$.

$\sigma_{AB}, \sigma_{AC}, \sigma_{BC}$ theo thứ tự được xác định nhờ các góc $(A'A, A'B)$, $(A'A, A'C)$, $(B'B, B'C)$ mà các góc nội tiếp đó (trong $K'$) theo thứ tự bằng nửa các góc ở tâm $(\overrightarrow{O'A}, \overrightarrow{O'B})$, $(\overrightarrow{O'A}, \overrightarrow{O'C})$, $(\overrightarrow{O'B}, \overrightarrow{O'C})$ (sai khác $k\pi$); giữa ba góc này, ta có hệ thức Chasles:
$$(\overrightarrow{O'A}, \overrightarrow{O'B}) + (\overrightarrow{O'B}, \overrightarrow{O'C}) = (\overrightarrow{O'A}, \overrightarrow{O'C}) \pmod{2k\pi}.$$

Vậy, một trong ba **L – khoảng cách** $\sigma_{AB}, \sigma_{AC}, \sigma_{BC}$ là tổng của hai khoảng cách kia. Tính chất này đặc trưng cho đường thẳng. Vậy $(K')$ là một **L – đường thẳng**.

**Chú ý.** Nếu bạn đã học số phức thì trong ví dụ trên đây, bạn có thể chọn vòng tròn cơ sở là vòng tròn có bán kính $i = \sqrt{-1}$. Hoặc giả bạn có thể lấy bán kính vòng tròn cơ sở là một số thực hay một số thuần ảo bất kì. Đặc biệt có thể lấy bán kính đó là vô tận. Khi đó phép nghịch đảo đối với vòng tròn cơ sở sẽ biến thành một phép đối xứng trục và các định lí 1, 2, 3 vẫn đúng. Tuy nhiên trong trường hợp này, ở định lí 2, quỹ tích các **L – tâm** là đường thẳng đối xứng với $d$ (trong phép đối xứng trục), còn **L – bán kính** thì không thay đổi theo **L – tâm**.
