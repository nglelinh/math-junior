---
layout: thtt_article
title: "Dãy số Phi-bô-na-xi và vấn đề sinh trưởng"
slug: "10-day-so-phi-bo-na-xi-va-van-de-sinh-truong"
section: "Toán học và đời sống"
author: "Phan Thanh Quang"
issue: 330
month: "12"
year: 2004
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/330/10-day-so-phi-bo-na-xi-va-van-de-sinh-truong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và đời sống">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/photos/fibonacci.webp' | relative_url }}" alt="Leonardo Pisano (Fibonacci)">
  <figcaption>Phi-bô-na-xi (Fibonacci, khoảng 1170 – khoảng 1250)</figcaption>
</figure>

Phi-bô-na-xi (Fibonacci) biệt danh là Lê-ô-na-đô Pi-da-nô (Léonardo Pisano) tức là Léonardo ở thành Pi-sa, nhà toán học thế kỉ XIII (khoảng 1170 – khoảng 1250). Ông là tác giả của dãy số Phi-bô-na-xi nổi tiếng được minh họa bằng bài toán *Thỏ đẻ con*.

Dãy số Phi-bô-na-xi có nhiều ứng dụng đến nỗi năm 1963 một Hiệp hội Phi-bô-na-xi được thành lập và xuất bản Tạp chí *The Fibonacci Quarterly* ra 3 tháng một kì.

Từ dãy Phi-bô-na-xi, với những tính chất toán học phong phú của nó, người ta cố gắng tìm những mô hình trong thiên nhiên, sinh học, y học, di truyền học... phản ánh mối liên hệ giữa toán học và thực tế cuộc sống muôn hình muôn vẻ. Bài báo này giới thiệu một số mối liên hệ đó.

Chúng ta ai cũng có cha mẹ, 4 ông bà nội ngoại, 8 cụ nội cụ ngoại... (trừ trường hợp đặc biệt). Do vậy cứ đi ngược một bậc, thì số tổ tiên tăng gấp đôi. Đời thứ $n$ về trước có $2^n$ vị tổ tiên.

### Dòng họ của loài ong

*Ong cái có cả bố, mẹ. Ong đực chỉ có mẹ. Vậy một con ong đực có bao nhiêu tổ tiên ở đời thứ $n$?*

Một con ong đực có $1$ ong mẹ, $2$ ong ông bà ($1$ đực, $1$ cái), $3$ ong cụ ($1$ đực, $2$ cái), rồi $5, 8, 13$ v.v...

Nếu gọi $n$ là thế hệ thứ $n$ về trước và $f(n)$ là số tổ tiên thì có hệ thức $f(1) = 1, f(2) = 2$ và nếu coi $f(0) = 1$ thì với $n = 0, 1, 2, 3, \dots$, $f(n)$ lấy các giá trị $1, 1, 2, 3, 5, 8, 13, 21\dots$ là dãy Phi-bô-na-xi được xác định như sau:

$$f(0) = 1,\quad f(1) = 1 \quad \text{và} \quad f(n) = f(n - 1) + f(n - 2) \text{ với } n = 2, 3, \dots$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/fibonacci-cay-loai-ong.svg' | relative_url }}" alt="Sơ đồ cây các thế hệ tổ tiên của loài ong đến đời thứ sáu">
  <figcaption>Sơ đồ cây các thế hệ của loài ong (tính đến đời thứ sáu)</figcaption>
</figure>

### Hậu duệ của thỏ

Bài toán *thỏ đẻ con* dẫn đến dãy số Phi-bô-na-xi: *Có bao nhiêu cặp thỏ vào cuối năm, nếu từ đầu năm có một cặp thỏ (đực và cái) và cứ sau một tháng thì mỗi cặp thỏ đó (kể cả cặp thỏ ban đầu) lại sinh ra một cặp thỏ con (đực và cái)?*

| Số tháng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số cặp thỏ | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 | 89 | 144 | 233 |

### $64 = 65$!

Cắt một hình vuông có cạnh là $8$ đơn vị thành $4$ phần như hình vẽ bên rồi ghép lại thành một hình chữ nhật có kích thước $5 \times 13$. So sánh diện tích hai hình thì $64 = 65$!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/fibonacci-nguy-bien-64-65.svg' | relative_url }}" alt="Ngụy biện cắt ghép 64 = 65">
  <figcaption>Ngụy biện cắt ghép hình vuông 8×8 thành hình chữ nhật 5×13</figcaption>
</figure>

Thực ra giữa $4$ phần của hình chữ nhật có chỗ trống tạo thành hình bình hành có $1$ đơn vị diện tích.

Trò chơi ngụy biện trên do Lewis Caroll đưa ra có thể tổng quát hóa dựa vào một tính chất của dãy số Phi-bô-na-xi là $f(n) \times f(n + 2) = (f(n + 1))^2 \pm 1$ với số nguyên dương $n$ bất kì. Từ công thức trên suy ra công thức gần đúng:

$$\frac{f(n + 2)}{f(n + 1)} \approx \frac{f(n + 1)}{f(n)}.$$

Tỉ số của hai số nguyên dương này biểu thị gần đúng (khi $n$ càng lớn thì sai số càng giảm) tỉ số vàng:

$$\frac{f(n + 1)}{f(n)} \approx \varphi = \frac{1 + \sqrt{5}}{2} \approx 1{,}61803398.$$

Nói nôm na, các thế hệ của loài ong tăng lên theo kiểu mỗi con ong có $\varphi \approx 1{,}618$ bố mẹ, chứ không phải là $1{,}5 = 3/2$ bố mẹ như nhiều người tưởng!

### Sự hấp dẫn của tỉ số vàng

Có thể tìm thấy tỉ số vàng $\varphi = \frac{1 + \sqrt{5}}{2}$ trong nhiều hiện tượng tự nhiên và kiến trúc hội họa. Chẳng hạn như số lá cây mọc theo hình xoáy trôn ốc quanh thân cây có khoảng cách giữa hai lá so với thân cây gần bằng: $2/5$ đối với cây sồi, $3/8$ đối với cây dương cây lê, $5/13$ đối với cây liễu. Sự kiện $f(n + 1) : f(n)$ tiến đến tỉ số vàng có thể giải thích: sự phân bố tốt nhất của lá là sự phân bố sao cho chúng có thể được hưởng được nhiều tia nắng nhất. Người ta có thể chứng minh rằng phân bố tối ưu khi các lá tạo với nhau góc $2\pi \varphi$ radian.

### Mô hình tế bào

Một minh họa độc đáo của dãy $f(n)$ do Amar Klar làm ở Trung tâm nghiên cứu ung thư ở Maryland Hoa Kỳ đưa ra. Vấn đề có liên quan đến sự phân chia tế bào. Thường một tế bào tự phân ra thành $2$ tế bào cái giống nhau. Nhưng cũng có trường hợp, như loài giun tròn, thì hai tế bào cái đó không giống nhau. Một tế bào cái phải mất một khoảng thời gian lâu hơn mới có khả năng tự phân chia ra so với tế bào cái kia, thậm chí sự "lệch pha" có thể đến một thế hệ. Như vậy số tế bào ở những thế hệ khác nhau là $f(n)$.

Minh họa của dãy Phi-bô-na-xi trong sinh học còn ít. Gần đây người ta thấy rằng chính chất ô-xin (auxine) tác động đến việc phân bố lá. Quan hệ giữa chất auxine và quy tắc của dãy Phi-bô-na-xi như thế nào đến nay vẫn còn là điều bí ẩn.

*PHAN THANH QUANG (Theo Benoit Rittaud trong Recherche số 3/2004)*
