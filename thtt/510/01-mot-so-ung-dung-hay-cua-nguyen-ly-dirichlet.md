---
layout: thtt_article
title: "Một số ứng dụng hay của nguyên lý Dirichlet"
slug: 01-mot-so-ung-dung-hay-cua-nguyen-ly-dirichlet
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Hiệp (Hà Nội)"
issue: 510
month: "12"
year: 2019
magazine_pages: "1–5"
pages: [3, 4, 5, 6, 7]
lang: vi
permalink: /thtt/510/mot-so-ung-dung-hay-cua-nguyen-ly-dirichlet/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/510/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

*Dirichlet Peter Gustav* hay *Lejeune – Dirichlet P.G.* (Đi-rich-lê) (13-02-1805 – 05-05-1859) là nhà toán học người Đức. Ông thiết lập *Nguyên lí ô chuồng chim bồ câu* đã được sử dụng một cách rộng rãi trong toán học để chứng minh nhiều định lí. Chẳng hạn định lí *Gelfond – Schneider* được chứng minh năm 1934. Đó là lời giải của bài toán thứ bảy trong số 23 bài toán của *Hilbert* (*Hai mươi ba bài toán cho thế kỉ XX*). Nguyên lí ô chuồng chim bồ câu cũng là một trong những nguyên lí được dùng nhiều để chứng minh sự tồn tại của các cấu hình trong lí thuyết tổ hợp.

## 1. Nguyên lí Dirichlet

Giả sử có một đàn chim bồ câu bay vào chuồng. Nếu số chim nhiều hơn số ô chuồng thì ít nhất trong một ô chuồng có nhiều hơn một con chim. Nguyên lí này được *Dirichlet* thiết lập, sử dụng và đặt tên là *"Nguyên lí ô chuồng chim bồ câu"*. Nguyên lí này dĩ nhiên có thể áp dụng cho các đối tượng không phải là chim bồ câu và ô chuồng chim.

**Định lí 1 (Nguyên lí Dirichlet).** *Nếu có nhiều hơn $k$ đồ vật được đặt vào trong $k$ hộp, thì có ít nhất một hộp chứa nhiều hơn một đồ vật.*

**Chứng minh.** Giả sử không có hộp nào trong $k$ hộp chứa nhiều hơn một đồ vật. Khi đó tổng số đồ vật được chứa trong các hộp nhiều nhất là $k$. Điều này trái với giả thiết là có nhiều hơn $k$ đồ vật. Vậy có ít nhất một hộp chứa nhiều hơn một đồ vật.

*"Nguyên lí Dirichlet"* còn được gọi là *"Nguyên lí ngăn kéo"* hay *"Nguyên lí hộp"*.

**Thí dụ 1.** *Khối 6 của một trường có 400 học sinh thì có ít nhất 2 học sinh trùng ngày sinh vì một năm có nhiều nhất 366 ngày.*

**Thí dụ 2.** *Một lớp có 30 học sinh thì có ít nhất 2 học sinh có tên bắt đầu bằng cùng một chữ cái, vì chỉ có 29 chữ cái tiếng Việt.*

**Thí dụ 3.** *Bài thi trong một kì thi học sinh giỏi được chấm theo thang điểm là các số nguyên từ 0 đến 100. Hỏi phải có bao nhiêu học sinh dự thi để chắc chắn có 2 học sinh cùng điểm thi?*

*Lời giải.* Thang điểm có 101 bậc. Theo nguyên lí Dirichlet, kì thi phải có ít nhất 102 học sinh dự thi để chắc chắn có 2 học sinh cùng điểm thi.

**Định lí 2 (Nguyên lí Dirichlet tổng quát).** *Nếu có $N$ đồ vật được đặt vào trong $k$ hộp thì tồn tại một hộp chứa ít nhất $\left\lceil\dfrac{N}{k}\right\rceil$ vật và tồn tại một hộp chứa nhiều nhất $\left\lfloor\dfrac{N}{k}\right\rfloor$ vật.*

*Chú thích.* Kí hiệu $\lceil a \rceil$ được dùng để chỉ *phần nguyên trần* của số thực $a$, là số nguyên nhỏ nhất không bé hơn $a$ (ví dụ $\lceil 0{,}25 \rceil = 1$). Kí hiệu $\lfloor a \rfloor$ ($[a]$) được dùng để chỉ *phần nguyên sàn* (phần nguyên) của số thực $a$, là số nguyên lớn nhất không lớn hơn $a$ (ví dụ $\lfloor 0{,}25 \rfloor = [0{,}25] = 0$).

**Chứng minh.** Giả sử không có hộp nào trong $k$ hộp chứa ít nhất $\left\lceil\dfrac{N}{k}\right\rceil$ vật. Khi đó tổng số vật được chứa trong các hộp nhiều nhất là $k\left(\left\lceil\dfrac{N}{k}\right\rceil - 1\right) < k\left\{\left(\dfrac{N}{k} + 1\right) - 1\right\} = N$, mâu thuẫn. Tương tự, nếu không có hộp nào chứa nhiều nhất $\left\lfloor\dfrac{N}{k}\right\rfloor$ vật thì tổng số vật ít nhất là $k\left(\left\lfloor\dfrac{N}{k}\right\rfloor + 1\right) > k\left\{\left(\dfrac{N}{k} - 1\right) + 1\right\} = N$, mâu thuẫn.

**Thí dụ 4.** *Một lớp học có 40 học sinh thì có ít nhất $\left\lceil\dfrac{40}{12}\right\rceil = 4$ học sinh cùng tháng sinh và tồn tại một tháng có không quá $\left\lfloor\dfrac{40}{12}\right\rfloor = 3$ học sinh tổ chức sinh nhật.*

**Thí dụ 5.** *Trên đầu mỗi người có không quá $100\,000$ sợi tóc. Theo kết quả đánh giá sơ bộ tính đến 01-04-2019, Việt Nam có hơn $96{,}2$ triệu dân. Trong số đó có ít nhất $\left\lceil\dfrac{96\,200\,000}{100\,000}\right\rceil = 962$ người có số sợi tóc trên đầu bằng nhau.*

**Thí dụ 6.** *Có 4 loại giải thưởng. Hỏi phải có ít nhất bao nhiêu học sinh để chắc chắn có ít nhất 5 học sinh cùng nhận một loại giải thưởng?*

*Lời giải.* Số học sinh $N$ thỏa mãn $\left\lceil\dfrac{N}{4}\right\rceil \ge 5 \Rightarrow N \ge 4 \cdot 4 + 1 = 17$. Vậy phải có ít nhất 17 học sinh.

**Thí dụ 7.** *Số lượng đầu số (mã mạng) ít nhất là bao nhiêu để đảm bảo 95 triệu thuê bao di động có số điện thoại khác nhau, mỗi số gồm 10 chữ số có dạng `0xx-xxxxxxx`, trong đó ba chữ số đầu tiên là đầu số?*

*Lời giải.* Có 10 triệu số điện thoại khác nhau có dạng `xxxxxxx` mà có 95 triệu thuê bao nên theo nguyên lí Dirichlet ít nhất có $\left\lceil\dfrac{95\,000\,000}{10\,000\,000}\right\rceil = 10$ thuê bao có cùng một số. Để đảm bảo mỗi thuê bao có một số cần có ít nhất 10 đầu số.

## 2. Một số bài toán áp dụng nguyên lí Dirichlet

**Bài toán 1.** *Trong một tháng 30 ngày một đội bóng chuyền chơi mỗi ngày ít nhất 1 trận, nhưng chơi không quá 40 trận. Chứng minh rằng có những ngày liên tiếp đội bóng chơi tất cả 19 trận.*

*Lời giải.* Gọi $a_i$ là số trận mà đội chơi từ ngày đầu tháng đến hết ngày $i$. Khi đó $a_1, a_2, \dots, a_{30}$ là một dãy các số nguyên phân biệt và tăng dần với $1 \le a_i \le 40$. Ta cũng có $a_1 + 19, a_2 + 19, \dots, a_{30} + 19$ là một dãy các số nguyên phân biệt và tăng dần với $20 \le a_i + 19 \le 59$. Do đó 60 số $a_1, \dots, a_{30}, a_1 + 19, \dots, a_{30} + 19$ chỉ nhận 59 giá trị nguyên từ 1 đến 59. Theo nguyên lí Dirichlet, trong 60 số này có ít nhất 2 số bằng nhau, nên tồn tại các chỉ số $i, j$ sao cho $a_i = a_j + 19$. Vậy có các ngày liên tiếp từ ngày $j + 1$ đến hết ngày $i$ đội bóng chơi tất cả 19 trận.

**Bài toán 2.** *Ta viết tất cả các số tự nhiên từ 1 đến 2019 lên bảng rồi xóa 1008 số bất kì trong chúng. Chứng minh rằng trong các số còn lại trên bảng tồn tại ít nhất 2 số mà tổng của chúng là một số còn lại trên bảng.*

*Lời giải.* Ta kí hiệu 1011 số còn lại trên bảng là $a_i$ với $1 \le a_1 < a_2 < \dots < a_{1011} \le 2019$. Ta có $1 \le a_2 - a_1 < a_3 - a_1 < \dots < a_{1011} - a_1 \le 2018$. Hai dãy $a_i\; (i = 2, \dots, 1011)$ và $a_i - a_1$ có 2020 số hạng mà chỉ có 2019 giá trị tự nhiên từ 1 đến 2019 nên theo nguyên lí Dirichlet tồn tại 2 số hạng bằng nhau, tức tồn tại $i, j$ khác 1 để $a_i = a_j - a_1$. Vì $a_1 \ne 0$ nên tồn tại 3 số $a_1, a_i, a_j$ sao cho $a_1 + a_i = a_j$.

**Bài toán 3** *(Đề thi tuyển sinh vào THPT chuyên KHTN Hà Nội, 1989)*. *Chứng minh rằng trong 52 số nguyên dương bất kì luôn luôn có thể tìm được 2 số sao cho tổng hoặc hiệu của 2 số đó chia hết cho 100.*

*Lời giải.* *Cách 1.* Ta chia các số dư trong các phép chia 52 số cho 100 thành 51 nhóm: $\{0\},\; \{1, 99\},\; \{2, 98\}, \dots, \{49, 51\},\; \{50\}$. Theo nguyên lí Dirichlet tồn tại 2 số có số dư thuộc cùng nhóm; khi đó hiệu hoặc tổng của chúng chia hết cho 100.

*Cách 2.* Viết $a_i = 100b_i + c_i\; (0 \le c_i \le 99)$. Nếu có $c_i = c_j$ thì $a_i - a_j \vdots 100$. Nếu các $c_i$ đôi một khác nhau thì có 51 số khác 50, giả sử là $c_1, \dots, c_{51}$. Đặt $d_i = 100 - c_i$. Khi đó 102 số $c_1, \dots, c_{51}, d_1, \dots, d_{51}$ nhận giá trị trong 101 số nguyên từ 0 đến 100 nên có $c_i = d_j = 100 - c_j \Rightarrow a_i + a_j \vdots 100$.

**Bài toán 4.** *Chứng minh rằng trong $n + 1$ số nguyên dương không vượt quá $2n$ tồn tại một số chia hết cho một số khác.*

*Lời giải.* Viết $a_i = 2^{k_i} \cdot q_i\; (i = 1, \dots, n + 1)$ với $q_i$ là số nguyên dương lẻ nhỏ hơn $2n$. Vì chỉ có $n$ số lẻ nhỏ hơn $2n$ nên theo nguyên lí Dirichlet tồn tại $q_i = q_j = q$. Khi đó $a_i = 2^{k_i} q,\; a_j = 2^{k_j} q$, nên một trong hai số chia hết cho số kia.

**Bài toán 5** *(Đề thi tuyển sinh vào THPT chuyên KHTN, ĐHQG Hà Nội, 1989)*. *Có 6 thành phố, trong đó cứ 3 thành phố bất kì thì có ít nhất 2 thành phố liên lạc được với nhau. Chứng minh rằng trong 6 thành phố nói trên tồn tại 3 thành phố liên lạc được với nhau.*

*Lời giải.* Gọi $A$ là một trong 6 thành phố. Theo nguyên lí Dirichlet, trong 5 thành phố còn lại có ít nhất $\left\lceil\dfrac{5}{2}\right\rceil = 3$ thành phố liên lạc được với $A$ hoặc không liên lạc được với $A$.
- Nếu $B, C, D$ liên lạc được với $A$: trong $B, C, D$ có 2 thành phố liên lạc được với nhau, cùng với $A$ tạo thành 3 thành phố đôi một liên lạc được với nhau.
- Nếu $B, C, D$ không liên lạc được với $A$: xét các bộ ba $(A, B, C),\; (A, B, D),\; (A, C, D)$ suy ra $B, C, D$ đôi một liên lạc được với nhau.

**Bài toán 6** *(Đề thi tuyển sinh vào THPT chuyên KHTN Hà Nội, 2000)*. *Trên mặt phẳng cho 6 điểm sao cho không có ba điểm nào thẳng hàng và khoảng cách giữa các cặp điểm là các số khác nhau. Ta nối mỗi cặp điểm bởi một đoạn thẳng. Chứng minh rằng trong các đoạn thẳng thu được có một đoạn thẳng là cạnh nhỏ nhất của một tam giác có 3 đỉnh là 3 trong 6 điểm đã cho, đồng thời là cạnh lớn nhất của một tam giác khác cũng có 3 đỉnh là 3 trong 6 điểm đã cho.*

*Lời giải.* Trong mỗi tam giác tạo bởi 3 trong 6 điểm, tô cạnh lớn nhất màu đỏ, các đoạn thẳng còn lại tô màu xanh. Tương tự Bài toán 5, tồn tại một tam giác có 3 cạnh cùng màu. Do cạnh lớn nhất của mọi tam giác đều màu đỏ nên tam giác đó phải có 3 cạnh màu đỏ. Vậy cạnh nhỏ nhất của tam giác này đồng thời là cạnh lớn nhất của một tam giác khác.

**Bài toán 7** *(Đề thi tuyển sinh vào THPT chuyên KHTN, ĐHQG Hà Nội, 1999)*. *Cho hình tròn $(C)$ bán kính bằng 1. Giả sử $A_1, A_2, \dots, A_8$ là 8 điểm bất kì nằm trong hình tròn (kể cả trên biên). Chứng minh rằng trong các điểm đã cho luôn tồn tại 2 điểm mà khoảng cách giữa chúng nhỏ hơn 1.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/510/figures/hinh-01-dirichlet-bai7.svg' | relative_url }}" alt="Chia hình tròn bán kính 1 thành 7 hình quạt bằng nhau để áp dụng nguyên lý Dirichlet">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

*Lời giải.*
- Trường hợp 1: Có điểm $A_i$ trùng với tâm $O$. Nếu có điểm $A_j$ nằm bên trong đường tròn thì $A_i A_j < R = 1$. Nếu cả 7 điểm còn lại nằm trên đường tròn thì chúng chia đường tròn thành 7 cung, có ít nhất một cung nhỏ hơn $\dfrac{360^\circ}{6} = 60^\circ$, nên dây cung tương ứng nhỏ hơn $R = 1$.
- Trường hợp 2: Cả 8 điểm đều khác $O$. Chia hình tròn thành 7 hình quạt bằng nhau góc ở tâm $\dfrac{360^\circ}{7} < 60^\circ$. Theo nguyên lí Dirichlet có 2 điểm $A_i, A_j$ thuộc cùng một hình quạt. Khi đó $\widehat{A_i O A_j} < 60^\circ$ nên một trong hai góc $\widehat{O A_i A_j}, \widehat{O A_j A_i}$ lớn hơn $60^\circ$, giả sử $\widehat{O A_i A_j} > 60^\circ > \widehat{A_i O A_j} \Rightarrow A_i A_j < O A_j \le 1$.

**Bài toán 8** *(TH&TT, số 480)*. *Trên bảng ta viết các số từ 1 đến 2017. Hỏi xóa nhiều nhất bao nhiêu số để trên bảng chắc chắn tồn tại 7 số trong đó có một số là tổng của các số còn lại?*

*Phân tích.* Gọi số các số xóa là $x$ và các số còn lại là $a_1 < a_2 < \dots < a_{2017-x}$. Với $S = a_1 + \dots + a_5$, ta chọn các đồ vật là hai dãy $a_6 < \dots < a_{2017-x}$ và $a_{4x+16} - S < \dots < a_{2017-x} - S$, các hộp là các số nguyên từ 1 đến 2017. *(Lời giải: Xem Toán học và Tuổi trẻ, Số 483).*

## BÀI TẬP

1. *(Đề thi tuyển sinh vào THPT chuyên Sư phạm Hà Nội, 1992)* Cho 100 số tự nhiên lẻ đầu tiên: $1, 3, 5, \dots, 199$. Tìm số tự nhiên $k$ bé nhất sao cho với $k$ số tùy ý trong 100 số đã cho, bao giờ cũng chọn được hai số mà một trong hai số đó là bội của số kia.
2. Cho 6 số vô tỉ. Chứng minh rằng có thể chọn ra được 3 số trong 6 số đã cho để tổng từng đôi một đều là số vô tỉ.
3. Chứng minh rằng trong 502 số tự nhiên bất kì luôn tìm được 2 số có tổng hoặc hiệu chia hết cho 1000.
4. Chứng minh rằng trong 501 số tự nhiên bất kì khác nhau, mỗi số gồm ba chữ số, luôn tìm được 2 số có tổng bằng 1000.
5. Có 20 học sinh của hai lớp xếp thành hai hàng dọc, mỗi hàng đứng cách đều. Chứng minh rằng có ít nhất một học sinh đứng cách 2 bạn cùng lớp với mình một khoảng cách như nhau.
6. Cho 5 điểm ở bên trong một tam giác đều cạnh 2. Chứng minh rằng trong 5 điểm đó tồn tại 2 điểm có khoảng cách giữa chúng nhỏ hơn 1.
7. Ta viết tất cả các số tự nhiên từ 1 đến 2019 lên bảng. Hỏi xóa ngẫu nhiên nhiều nhất bao nhiêu số để trên bảng chắc chắn tồn tại 12 số và tổng của chúng.
