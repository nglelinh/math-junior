---
layout: thtt_article
title: "Bài toán bó vật trong hai cuốn sách Hán Nôm dẫn đến bài toán tính tổng của cấp số cộng"
slug: "08-bai-toan-bo-vat-han-nom-cap-so-cong"
section: "Lịch sử toán học"
author: "Trần Đại An, Phạm Văn Hoằng, Đoàn Thị Lệ, Phạm Vũ Lộc, Tạ Duy Phượng, Cung Thị Kim Thành, Phan Thị Ánh Tuyết"
issue: 522
month: 12
year: 2020
magazine_pages: "33–36"
pages: "33–36"
lang: vi
permalink: /thtt/522/08-bai-toan-bo-vat-han-nom-cap-so-cong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-lsth.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

*Tác giả:* Trần Đại An (Nghiên cứu sinh, ĐHSP Hà Nội), Phạm Văn Hoằng (Trường THPT Kim Liên, Hà Nội), Đoàn Thị Lệ (Nghiên cứu sinh, National Tsing Hua University, Taiwan), Phạm Vũ Lộc (Trung tâm Vũ trụ Việt Nam, Viện HLKH và Công nghệ Việt Nam), Tạ Duy Phượng (CTV Viện Toán học, Viện HLKH và Công nghệ Việt Nam), Cung Thị Kim Thành, Phan Thị Ánh Tuyết (Thạc sĩ Hán Nôm).

**Tóm tắt.** *Bài báo giới thiệu bài toán bó vật dẫn đến tính tổng của cấp số cộng trong hai cuốn sách toán Hán Nôm.*

**Nhập đề.** Các bài toán dạng *tính tổng* đã được biết đến trong các sách toán Trung Hoa từ thế kỉ XI–XIII (xem, thí dụ, [3], [4]). Một trong các dạng toán tính tổng đơn giản nhất trong sách toán Trung Hoa và sách toán Hán Nôm (sách toán của Việt Nam viết bằng chữ Hán và chữ Nôm) là bài toán *bó vật*, tức là xếp các vật (hộp bánh, hộp sữa, ...) thành bó hình vuông, hình tròn hoặc tam giác đều. Các bài toán này dẫn đến bài toán tính tổng của cấp số cộng.

Bài viết này trình bày các bài toán tính tổng của cấp số cộng và bài toán bó vật trong hai cuốn sách toán Hán Nôm [1]–[2], được viết vào thế kỉ XIX. Để tiện trình bày và dễ dàng cho bạn đọc, chúng tôi kết hợp cách giải trong sách toán Trung Hoa và sách toán Hán Nôm với những giải thích theo ngôn ngữ hiện đại.

---

### DẠNG TOÁN 1. Bài toán tính tổng các số hạng đầu tiên của cấp số cộng

Cho cấp số cộng (là dãy số có số hạng sau bằng số hạng trước cộng với một số không đổi, được gọi là *công sai*):
$$a_1, \quad a_2 = a_1 + d, \dots, \quad a_n = a_{n-1} + d.$$

**Bài toán:** *Tính tổng $S_n := a_1 + a_2 + \dots + a_n$ của $n$ số hạng đầu tiên của cấp số cộng.*

Cấp số cộng có tính chất:
$$a_i + a_{n-i+1} = a_1 + a_n, \quad i = 1, 2, \dots, n. \quad (1)$$
Thật vậy, từ định nghĩa ta có
$$a_i = a_{i-1} + d = a_{i-2} + 2d = \dots = a_1 + (i - 1)d;$$
$$a_{n-i+1} = a_{n-i+2} - d = a_{n-i+3} - 2d = \dots = a_n - (i - 1)d.$$
Vậy $a_i + a_{n-i+1} = (a_1 + (i - 1)d) + (a_n - (i - 1)d) = a_1 + a_n$ hay (1) được chứng minh.

Ta có công thức:
$$S_n = \frac{(a_1 + a_n)n}{2}. \quad (2)$$
Công thức này có thể dễ dàng chứng minh bằng nhiều cách, thí dụ, từ (1) ta có
$$2S_n = (a_1 + a_2 + \dots + a_n) + (a_n + \dots + a_1) = (a_1 + a_n) + \dots + ((a_1 + (i - 1)d) + (a_n - (i - 1)d)) + \dots + (a_n + a_1) = (a_1 + a_n)n.$$
Suy ra (2) được chứng minh.

**Bài 1.1 ([2], tờ 88a).** *Có 9 người kiếm tiền, người thứ nhất kiếm được 1 đồng, người thứ hai kiếm được 2 đồng, người thứ ba kiếm được 3 đồng, người thứ tư kiếm được 4 đồng, người thứ năm kiếm được 5 đồng, người thứ sáu kiếm được 6 đồng, người thứ bảy kiếm được 7 đồng, người thứ tám kiếm được 8 đồng, người thứ chín kiếm được 9 đồng. Hỏi tổng cộng 9 người kiếm được bao nhiêu đồng?*

**Đáp.** Tổng cộng kiếm được 45 đồng.  
**Giải ([2], tờ 88a).** Đầu đuôi tương ứng cộng lại chia đôi. Đặt 1 và 9 thành 10 chia đôi lấy nửa thành 5, lấy 5 nhân với 9 thành 45 đồng.  
**Giải thích.** Áp dụng công thức (2) với $a_1 = 1, d = 1, a_9 = 9$ và $n = 9$ ta được:
$$S_9 = \frac{(1 + 9)}{2} \times 9 = 45.$$
Các bài toán trong sách Trung Quốc và Hán Nôm thường có cấu trúc: Phát biểu bài toán; Đáp số; Lời giải hoặc Sơ lược cách giải bằng lời. Công thức thường không được chứng minh.

**Bài 1.2 ([2], tờ 88b).** *Có 24 con ngựa, con thứ nhất đi 1 dặm, con thứ hai đi 2 dặm, con thứ ba đi 3 dặm,..., đến con thứ hai mươi tư đi 24 dặm. Hỏi tổng đi được bao nhiêu dặm.*

**Đáp ([2], tờ 88b).** Tổng cộng đi được 300 dặm. Sách chỉ có đáp số, không có lời giải.  
**Giải thích.** Áp dụng công thức (2) với $a_1 = 1, d = 1, a_{24} = 24$ và $n = 24$ được:
$$S_{24} = \frac{(1 + 24)24}{2} = 300.$$

*Chú ý.* Dưới đây ta còn dùng cấp số cộng $a_{i+1} = a_i + d, \ i = 0, 1, 2, \dots$ với số hạng đầu tiên là $a_0$ cho trước. Tổng $S_{n+1} := a_0 + a_1 + a_2 + \dots + a_n$ của $n + 1$ số hạng đầu tiên của cấp số cộng được tính theo công thức
$$S_{n+1} = \frac{(a_0 + a_n)(n + 1)}{2}. \quad (3)$$

---

### DẠNG TOÁN 2. Toán bó vật

*Các vật được bó với nhau thành một bó tròn, bó vuông hay bó tam giác. Hãy tính tổng số vật bị bó.*

#### Dạng toán 2.1. Bó vuông

**Bài 1 ([1] tờ 16a; [3], trang 1082).** *Nay có các hộp tròn đựng tên bó thành hình vuông, chu vi ngoài 32 cái, hỏi tổng chứa bao nhiêu hộp tên?*  
**Đáp.** 81 cái.

**Giải 1 ([1] tờ 16a).** Đặt chu vi ngoài 32 cái ở bên trái, lại đặt 32 cái ở bên phải, thêm chu vi trong là 8 được 40. Nhân với nhau được 1280 cái. Lấy *suất bó vuông* là 16 chia đi, được 80. Thêm một cái ở trung tâm, được 81 cái.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-08-bo-vuong.svg' | relative_url }}" alt="Hình 1: Bó vuông">
  <figcaption>Hình 1: Bó vuông</figcaption>
</figure>

**Giải thích.** *Chu vi trong* tức là vòng trong cùng bao hình vuông ở nhân, gồm 8 ô (Hình 1). Để bao được một ô vuông ở nhân cần một hình vuông cạnh là 3 (ô). Tổng cộng là $3 \times 4$ ô, trừ bốn ô ở 4 góc được tính hai lần, còn lại chu vi trong là $3 \times 4 - 4 = 8$ ô. Vòng tiếp theo sẽ là hình vuông có cạnh gồm 5 ô, tổng số ô vuông của vòng tiếp theo là $5 \times 4 - 4 = 16$ ô. Vòng thứ ba là hình vuông có cạnh là 7 ô, tổng số ô vuông của vòng thứ ba là $7 \times 4 - 4 = 24$ ô. Vòng ngoài cùng (*chu vi ngoài*) là hình bao ngoài của hình vuông cạnh 9 đơn vị (theo bài ra) gồm $9 \times 4 - 4 = 32$ ô. Đây cũng chính là bài toán tính tổng của cấp số cộng với $a_i = (2i + 1) \times 4 - 4 = 8i, \ i = 0, 1, 2, 3, 4$. *Suất bó vuông* là 2 lần công sai của cấp số cộng trong bài toán bó vật thành hình vuông $d = 8, \ 2d = 16$. Vì $a_n = a_0 + nd$ nên $n = \dfrac{a_n - a_0}{d}$.

Suy ra $n + 1 = \dfrac{32 - 0}{8} + 1 = \dfrac{40}{8}$ và
$$S_{n+1} = \frac{(a_0 + a_n)(n + 1)}{2} = \frac{32 \times 40}{2 \times 8} = \frac{1280}{16} = 80.$$
Cộng với một cái ở trung tâm. Tổng cộng là 81 hộp tên.

**Giải 2 ([3], trang 1082).** Chu vi trong 8 chiếc, cộng với chu vi ngoài 32, tổng 40 chiếc. Chia đôi, lấy 4 lớp, nhân vào, hợp với câu hỏi.

**Giải thích.** Lấy 8 chia khỏi chu vi ngoài được 4 lớp, nghĩa là lấy chu vi ngoài là 32 chia cho 8 được 4 lớp, hay $n = \dfrac{a_n - a_0}{d} = \dfrac{32 - 0}{8} = 4$ lớp. Khi ấy $S_n = \dfrac{(a_1 + a_n)}{2} \times n = \dfrac{32 + 8}{2} \times 4 = 80$. Cộng với một cái ở trung tâm, được 81 hộp tên.

*Lời bình.* Cách giải của [1] (sách toán Việt Nam) và [3] (sách toán Trung Quốc) khác nhau.

#### Dạng toán 2.2. Bó tròn

**Bài 2 ([1], tờ 16b; [3], trang 1083).** *Nay có một số ống tên xếp thành bó tròn, chu vi ngoài 30 cái, hỏi tổng chứa bao nhiêu?*  
**Đáp.** 91 cái.

**Giải 1 ([1], tờ 16b).** Đặt chu vi ngoài 30 làm thực, lại cộng 30 với chu vi trong là 6 được 36 làm pháp. Nhân với nhau được 1080. Lấy *suất bó tròn* là 12 chia đi, được 90. Thêm một cái ở trung tâm được 91 cái.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-08-bo-tron.svg' | relative_url }}" alt="Hình 2: Bó tròn">
  <figcaption>Hình 2: Bó tròn</figcaption>
</figure>

**Giải thích.** Pháp và thực là tên gọi hai thừa số trong phép nhân. Một hình tròn được bao bởi 6 hình tròn nên chu vi trong bằng 6 (Hình 2). *Suất bó tròn* là 2 lần công sai của cấp số cộng trong bài toán bó vật tròn $d = 6, \ 2d = 12$.

Bài toán trở thành tính tổng của cấp số cộng với $a_0 = 0; \ a_1 = 6$ (chu vi trong); $a_2 = 12; \ a_3 = 18; \ a_4 = 24$ và $a_5 = 30$ (chu vi ngoài theo bài ra). Vì $n = \dfrac{a_n - a_0}{d}$ nên $n + 1 = \dfrac{30 - 0}{6} + 1 = \dfrac{36}{6}$ và
$$S_{n+1} = \frac{(a_0 + a_n)(n + 1)}{2} = \frac{30 \times 36}{2 \times 6} = \frac{1080}{12} = 90.$$
Cộng với 1 hình tròn trong cùng được 91 cái.

**Giải 2 ([3], trang 1083).** Chu vi trong 6 chiếc cộng với chu vi ngoài 30 chiếc, tổng là 36 chiếc. Chia đôi, nhân với 5 tầng, hợp với câu hỏi (Lấy 6 chia khỏi chu vi ngoài là 30 thì được 5 tầng).

**Giải thích.** [3] đã sử dụng công thức (2) để tính
$$S_5 = \frac{a_1 + a_5}{2} \times 5 = \frac{6 + 30}{2} \times 5 = 18 \times 5 = 90.$$
Cộng với 1 hình tròn trong cùng được 91 cái.

#### Dạng toán 2.3. Bó tam giác

**Bài 3 ([1], tờ 16b).** *Nay có vật xếp thành tam giác, chu vi ngoài 27 cái, tổng chứa bao nhiêu?*  
**Đáp:** 55 cái.

**Giải ([1], tờ 16b).** Đặt chu vi ngoài là 27, lại lấy 27 cộng chu vi trong là 9 được 36. Nhân với nhau được 972 cái làm thực. Lấy *suất lăng trụ tam giác* là 18 chia đi, được 54 cái. Thêm một cái ở trung tâm, được 55 cái.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-08-bo-tam-giac.svg' | relative_url }}" alt="Hình 3: Bó tam giác">
  <figcaption>Hình 3: Bó tam giác</figcaption>
</figure>

**Giải thích.** Đây là cấp số cộng với $a_0 = 0, \ a_1 = 9, \ a_2 = 18, \ a_3 = 27$. Tổng chứa $(9 + 18 + 27) + 1 = 54 + 1 = 55$ vật. *Suất lăng trụ tam giác* là hai lần công sai của cấp số cộng trong bài toán bó vật tam giác $d = 9, \ 2d = 18$. Suy ra:
$$n = \frac{a_n - a_0}{d} = \frac{27}{9}; \quad n + 1 = \frac{27 + 9}{9} = \frac{36}{9}.$$
Áp dụng công thức (3) ta được:
$$S_{n+1} = \frac{(a_0 + a_n)(n + 1)}{2} = \frac{27 \times 36}{18} = 54.$$
Cộng một cái trong cùng được đáp số 55 vật.

---

### Phụ lục

Các sách Hán Nôm thường có ca quyết (bài thơ) nêu qui tắc giải dạng toán cho dễ nhớ, dễ thuộc. Dưới đây là bài ca quyết về dạng toán bó trong [1], trang 16a.

**DẠNG TOÁN BÓ TÊN ([1], trang 16a)**

*Tứ phương chi thúc thiêm bát thặng*  
*Thập lục quy trừ số mạc tăng*  
*Viên thúc ngoại chu gia lục tấu*  
*Thặng thanh thập nhị pháp trừ hưng*  
*Tam giác gia cửu thừa chu số*  
*Thập bát quy chi toán dĩ tằng*  
*Các yếu lâm thời thiêm nhất số*  
*Tường suy thúc tích cổ lai xưng.*

**Giải nghĩa thơ:**

Nếu là bó vuông thì cộng (chu vi ngoài) thêm 8 rồi nhân (với chu vi ngoài).  
Sau đó chia cho 16 là số không đổi.  
Bó tròn vòng ngoài thêm 6 rồi nhân với vòng ngoài. Lấy tích chia cho 12.  
Nếu là bó tam giác thì (vòng ngoài) thêm 9 rồi nhân với chu vi và chia cho 18.  
Mỗi kết quả đều cộng thêm với 1.  
Được tổng số tên trong bó.

**Kết luận.** Những dạng toán trong bài viết không chỉ có ý nghĩa lịch sử, mà vẫn mang ý nghĩa thời sự. Các dạng toán trong bài viết hoàn toàn có thể sử dụng trong giảng dạy hiện nay. Tất nhiên, khi sử dụng, cần và nên thay các từ cổ (bó tên, vật,...) bằng các ngôn từ hiện đại hơn (hộp sữa, hộp bánh, hộp trà tròn nằm trong hộp vỏ giấy đáy vuông rồi xếp chúng vào hộp lớn cho tiện chuyên chở,...). Bài toán xếp vật dựa tường cũng dẫn tới bài toán tính tổng của cấp số cộng (xem [6]). Nhiều dạng toán tính số vật xếp thành đống dẫn đến bài toán tính tổng phức tạp hơn (thí dụ, tổng bình phương của các số tự nhiên đầu tiên) trong các sách toán Hán Nôm đã được trình bày trong [5].

---

### Tài liệu dẫn

1. 范嘉紀 Phạm Gia Kỷ, 大成算學指明 *Đại thành toán học chỉ minh*, khoảng 1840, Thư viện Viện nghiên cứu Hán Nôm, A.1555.
2. 謝有常 Tạ Hữu Thường, 統宗算法 *Thống tông toán pháp*, khoảng cuối thế kỉ XIX, Thư viện Quốc gia, Mã hiệu số hóa nlvnpf-0493, Mã kho R.1194.
3. 楊輝 Dương Huy, 楊輝算法 *Dương Huy toán pháp*, Quách Thư Xuân (chủ biên), Trung quốc khoa học kỹ thuật điển tịch thông vựng (Toán học – Quyển 1), trang 1044–1117, Nhà xuất bản giáo dục Hà Nam, Trung Quốc, 1993.
4. Jean-Claude Martzloff, *History of Chinese Mathematics*, Springer-Verlag, Berlin, 1997, 2006.
5. Trần Đại An, Phạm Văn Hoằng, Đoàn Thị Lệ, Phạm Vũ Lộc, Tạ Duy Phượng, Cung Thị Kim Thành, Phan Thị Ánh Tuyết, *Toán gò đống trong các sách toán Hán Nôm dẫn đến bài toán tính tổng*, Bài gửi đăng Kỷ yếu Hội thảo Một số chuyên đề Toán Olympic chọn lọc kỷ niệm 30 năm Semina các chuyên đề Olympic Toán học (Nguyễn Văn Mậu chủ biên), Vĩnh Phúc, 5–6 tháng 12-2020.
6. Tạ Duy Phượng, Phạm Vũ Lộc, Đoàn Thị Lệ, Cung Thị Kim Thành, Phan Thị Ánh Tuyết, *Bài toán xếp vật dựa tường trong ba cuốn sách toán Hán Nôm dẫn đến bài toán tính tổng của dãy số tự nhiên*, Tạp chí Toán Tuổi thơ 2, Số 212+213 (tháng 11-2020), trang 54–57.
