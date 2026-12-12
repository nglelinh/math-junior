---
layout: thtt_article
title: "Giải hệ phương trình tuyến tính, phát hiện và sử dụng số âm trong cuốn sách Cửu chương toán thuật của Liu Hui"
slug: giai-he-pt-tuyen-tinh-va-so-am-trong-cuu-chuong-toan-thuat
section: "Lịch sử toán học"
author: "Tạ Duy Phượng (Cộng tác viên Viện Toán học)"
issue: 534
month: 12
year: 2021
magazine_pages: "13–20"
pages: "13–20"
lang: vi
permalink: /thtt/534/giai-he-pt-tuyen-tinh-va-so-am-trong-cuu-chuong-toan-thuat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-lich-su.webp' | relative_url }}" alt="Lịch sử Toán học">
</figure>

## 1. Sơ lược giới thiệu *Cửu chương toán thuật*

*Cửu chương toán thuật* (Toán học trong chín chương) là cuốn sách kinh điển của toán học Trung Hoa, do *Liu Hui* biên soạn năm 263 dựa trên các tác phẩm toán học Trung Hoa đã có từ trước và sau công nguyên (CN).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/illus-liu-hui.webp' | relative_url }}" alt="Hình 1: Liu Hui, tác giả Cửu chương toán thuật">
  <figcaption>Hình 1: Liu Hui, tác giả Cửu chương toán thuật</figcaption>
</figure>

*Cửu chương toán thuật* ở Trung Hoa được coi như cuốn *Cơ sở* của *Euclid* ở phương Tây. *Cửu chương toán thuật* có ảnh hưởng lớn không chỉ đến toán học Trung Quốc, mà còn có ảnh hưởng sâu rộng đến toán học Việt Nam, Nhật Bản và Hàn Quốc. Chương 8 (Phương trận) của *Cửu chương toán thuật* trình bày phương pháp giải hệ phương trình đại số tuyến tính (sau này được gọi là *phương pháp khử Gauss*). Cũng trong quá trình giải hệ phương trình tuyến tính, Liu Hui là người đầu tiên trên thế giới đưa vào và sử dụng khái niệm *số âm* trong toán học.

Bài viết này trình bày toàn bộ 18 bài toán trong Chương 8 của *Cửu chương toán thuật* giải hệ phương trình tuyến tính, dẫn đến phát hiện và làm việc với số âm.

Người Trung Hoa ngày xưa đã sử dụng thẻ tre để tính toán. Thẻ tre màu đỏ biểu thị số dương, màu đen biểu thị số âm. Cũng có khi thẻ cùng màu (đen, đỏ, nâu, ngà) biểu thị số dương, các số âm được thêm một thẻ đặt chéo lên trên. Các phép toán được thực hiện nhờ chuyển dịch các thẻ tre. Trong [1], các bài toán và lời giải được phát biểu bằng lời, số 0 được biểu thị là ô trống (Hình 2). Trong bài viết này chúng tôi sử dụng ngôn ngữ và kí hiệu toán học hiện đại, lời giải được trình bày dưới ngôn ngữ hệ phương trình, nhưng vẫn trung thành với *Cửu chương toán thuật*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/illus-bang-tinh.webp' | relative_url }}" alt="Hình 2: Bảng tính Trung Hoa">
  <figcaption>Hình 2: Bảng tính Trung Hoa</figcaption>
</figure>

## 2. Giải hệ phương trình tuyến tính trong *Cửu chương toán thuật*

Cuốn sách 筭數書 (Suan shu shu – Sách về tính toán) được khai quật trong một ngôi mộ ở tỉnh Hồ Bắc năm 1984 gồm 1200 thẻ tre. Ngôi mộ có từ khoảng năm 186 trước công nguyên, nhưng nội dung toán học trong cuốn sách đó đã có từ 300 năm trước (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/illus-suan-shu-shu.webp' | relative_url }}" alt="Hình 3: Một số thẻ tre của Suan shu shu">
  <figcaption>Hình 3: Một số thẻ tre của Suan shu shu</figcaption>
</figure>

Chương 7 của *Cửu chương toán thuật* trình bày phương pháp giải hệ phương trình bậc nhất hai ẩn đã có trong Suan shu shu. Một số bài toán trong Chương 8 của *Cửu chương toán thuật* cũng dẫn đến hệ phương trình bậc nhất hai ẩn.

**Bài 1 (Bài 7 [1]).** *5 con trâu và 2 con cừu giá 10 lạng vàng; 2 con trâu và 5 con cừu giá 8 lạng. Hỏi giá 1 con trâu, 1 con cừu.*

**Giải.** Gọi $x$ và $y$ tương ứng là giá tiền một con trâu và một con cừu. Theo bài ra ta có hệ phương trình bậc nhất hai ẩn

$$\begin{cases} 5x + 2y = 10 \\ 2x + 5y = 8 \end{cases}$$

Lập phương trận tương ứng với hệ: $\begin{pmatrix} 2 & 5 \\ 5 & 2 \\ 8 & 10 \end{pmatrix}.$

*Lưu ý 1.* Ngày nay ma trận được lập theo hàng ngang $\begin{pmatrix} 5 & 2 & 10 \\ 2 & 5 & 8 \end{pmatrix}$, người Trung Hoa lập phương trận (ma trận) theo hàng dọc. Điều này dễ hiểu vì người Trung Hoa viết chữ theo hàng dọc (từ trên xuống dưới) và từ phải sang trái. Xoay phương trận một góc $90^\circ$ ngược kim đồng hồ, ta được cách viết ma trận hiện đại.

Biến đổi phương trận bằng cách nhân cột đầu với $5$ rồi liên tiếp hai lần trừ cột thứ hai, ta được:

$$\begin{pmatrix} 2 & 5 \\ 5 & 2 \\ 8 & 10 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 5 \\ 21 & 2 \\ 20 & 10 \end{pmatrix}. \quad \text{Ứng với hệ } \begin{cases} 21y = 20 \\ 5x + 2y = 10. \end{cases}$$

Vậy giá một con cừu là $y = \dfrac{20}{21}$ lạng và một con trâu là $x = \dfrac{10 - 2y}{5} = \dfrac{34}{21} = 1\dfrac{13}{21}$ lạng vàng.

*Lưu ý 2.* Vì tính toán bằng thẻ tre nên thuật toán đòi hỏi **trừ liên tiếp** (hai lần), chứ không thực hiện phép nhân như hiện nay ($2 \times 5 - 5 - 5 = 2 \times 5 - 5 \times 2 = 0$). Trong [2] đã trình bày lời giải chi tiết tất cả 18 bài trong Chương 8 của [1] nhờ thẻ tre.

**Bài 2 (Bài 2 [1]).** *Từ [số đấu hạt] của 7 bó lúa sản lượng cao bớt đi 1 đấu, thêm vào đó [số đấu hạt] của hai bó lúa sản lượng thấp thì được 10 đấu. Thêm 1 đấu vào [số đấu hạt] của 8 bó lúa sản lượng thấp cùng với [số đấu hạt] của 2 bó lúa sản lượng cao thì cũng được 10 đấu. Hỏi số thóc nhận được từ 1 bó lúa sản lượng cao, thấp?*

**Giải.** Gọi $x$ và $y$ tương ứng là số đấu thóc nhận được từ mỗi bó lúa sản lượng cao và sản lượng thấp. Theo bài ra ta có hệ phương trình

$$\begin{cases} 7x - 1 + 2y = 10 \\ 8y + 1 + 2x = 10 \end{cases} \Leftrightarrow \begin{cases} 7x + 2y = 11 \\ 2x + 8y = 9 \end{cases}$$

Lập phương trận và đưa số hạng đầu về $0$:

$$\begin{pmatrix} 2 & 7 \\ 8 & 2 \\ 9 & 11 \end{pmatrix} \Rightarrow \begin{pmatrix} 2 \times 7 & 7 \\ 8 \times 7 & 2 \\ 9 \times 7 & 11 \end{pmatrix} \Rightarrow \begin{pmatrix} 2 \times 7 - 7 - 7 & 7 \\ 8 \times 7 - 2 - 2 & 2 \\ 9 \times 7 - 11 - 11 & 11 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 7 \\ 52 & 2 \\ 41 & 11 \end{pmatrix}$$

Suy ra $y = \dfrac{41}{52}$ (đấu) và $x = \dfrac{11 - 2y}{7} = \dfrac{35}{26} = 1\dfrac{9}{26}$ (đấu).

**Bài 3 (Bài 10 [1]).** *A và B có một số tiền. Nếu A nhận được thêm nửa số tiền của B thì A có 50 văn. Nếu B nhận $2/3$ số tiền của A thì B cũng có 50 văn. Hỏi số tiền mỗi người có.*

**Giải.** Gọi $x$ và $y$ tương ứng là số tiền của $A$ và $B$. Theo bài ra ta có hệ phương trình bậc nhất hai ẩn:

$$\begin{cases} x + \dfrac{1}{2}y = 50 \\ y + \dfrac{2}{3}x = 50 \end{cases} \Rightarrow \begin{pmatrix} \dfrac{2}{3} & 1 \\ 1 & \dfrac{1}{2} \\ 50 & 50 \end{pmatrix} \Rightarrow \begin{pmatrix} 2 & 2 \\ 3 & 1 \\ 150 & 100 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 2 \\ 2 & 1 \\ 50 & 100 \end{pmatrix} \Rightarrow \begin{cases} y = 25 \\ x = 37\dfrac{1}{2}. \end{cases}$$

**Bài 4 (Bài 11 [1]).** *Giá 2 con ngựa và 1 con trâu nhiều hơn một nửa giá 1 con ngựa là 10000 văn. Giá 1 con ngựa và 2 con trâu thêm nửa giá 1 con trâu nữa thì bằng 10000 văn. Hỏi giá 1 con ngựa, 1 con trâu là bao nhiêu?*

**Giải.** Gọi $x$ và $y$ tương ứng là giá tiền một con ngựa và một con trâu. Theo bài ra ta có hệ:

$$\begin{cases} 2x + y = 10000 + \dfrac{1}{2}x \\ x + 2y = 10000 - \dfrac{1}{2}y \end{cases} \Rightarrow \begin{pmatrix} 1 & \dfrac{3}{2} \\ \dfrac{5}{2} & 1 \\ 10000 & 10000 \end{pmatrix} \Rightarrow \begin{pmatrix} 2 & 3 \\ 5 & 2 \\ 20000 & 20000 \end{pmatrix} = \begin{pmatrix} 2 \times 3 - 3 - 3 & 3 \\ 5 \times 3 - 2 - 2 & 2 \\ 20000 \times 3 - 20000 - 20000 & 20000 \end{pmatrix} = \begin{pmatrix} 0 & 3 \\ 11 & 2 \\ 20000 & 20000 \end{pmatrix}.$$

Vậy giá $1$ con trâu là: $y = 20000 : 11 = 1818\dfrac{2}{11}$ văn; giá $1$ con ngựa: $x = \dfrac{20000 - 2y}{3} = 5454\dfrac{6}{11}$ văn.

*Trong [1] Liu Hui đã phát triển phương pháp giải hệ phương trình tuyến tính đến bậc năm dưới ngôn ngữ phương trận (ma trận).*

**Bài 5 (Bài 1 [1], xem thêm [3]).** *Từ 3 bó lúa sản lượng cao, 2 bó lúa sản lượng trung bình và 1 bó lúa sản lượng thấp thu được 39 đấu; Từ 2 bó lúa sản lượng cao, 3 bó lúa sản lượng trung bình và 1 bó lúa sản lượng thấp thu được 34 đấu; Từ 1 bó lúa sản lượng cao, 2 bó lúa sản lượng trung bình và 3 bó lúa sản lượng thấp thu được 26 đấu. Hỏi bao nhiêu đấu thóc nhận được từ 1 bó lúa sản lượng loại cao, trung bình, thấp?*

**Giải.** Gọi $x, y, z$ là số đấu thóc nhận được tương ứng từ một bó lúa sản lượng cao, trung bình và sản lượng thấp. Lập phương trình và biến đổi phương trận bằng cách đưa hai số hạng đầu ở hai cột trái và cột giữa về $0$ bằng cách nhân cột đầu với $3$ rồi trừ đi cột thứ ba, nhân cột thứ hai với $3$ rồi trừ liên tiếp hai lần cột thứ ba, ta được:

$$\begin{cases} 3x + 2y + z = 39 \\ 2x + 3y + z = 34 \\ x + 2y + 3z = 26 \end{cases} \Rightarrow \begin{pmatrix} 1 & 2 & 3 \\ 2 & 3 & 2 \\ 3 & 1 & 1 \\ 26 & 34 & 39 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 3 \\ 4 & 5 & 2 \\ 8 & 1 & 1 \\ 39 & 24 & 39 \end{pmatrix}.$$

Đưa hệ số thứ hai của cột đầu về $0$ bằng cách nhân cột đầu với $5$ rồi trừ liên tiếp $4$ lần cột thứ hai. Sau đó lần lượt tính $z, y, x$ ta được:

$$\begin{pmatrix} 0 & 0 & 3 \\ 4 \times 5 - 5 - 5 - 5 - 5 & 5 & 2 \\ 8 \times 5 - 1 - 1 - 1 - 1 & 1 & 1 \\ 39 \times 5 - 24 - 24 - 24 - 24 & 24 & 39 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 3 \\ 0 & 5 & 2 \\ 36 & 1 & 1 \\ 99 & 24 & 39 \end{pmatrix}$$

$$\Rightarrow z = \dfrac{99}{36} = \dfrac{11}{4} = 2\dfrac{3}{4}; \quad y = \dfrac{24 - z}{5} = \dfrac{17}{4} = 4\dfrac{1}{4}; \quad x = \dfrac{39 - z - 2y}{3} = 9\dfrac{1}{4}.$$

*Tiểu kết.* Thuật toán *Phương trận* giải hệ phương trình tuyến tính trong [1] là: Biến đổi phương trận về dạng tam giác với các hệ số phía trên đường chéo (tam giác trên) bằng $0$. Từ phương trình cuối cùng và bằng phương pháp thế lần lượt tìm ra các ẩn. Đây chính là phương pháp khử Gauss hiện đại.

## 3. Phát hiện và sử dụng số âm trong *Cửu chương toán thuật*

Khi thực hiện thuật toán giải hệ phương trình tuyến tính bậc nhất, xuất hiện số âm.

**Bài 6 (Bài 3 [1]).** *Cùng thêm hai bó lúa sản lượng cao, ba bó lúa sản lượng trung bình và bốn bó lúa sản lượng thấp tương ứng vào một bó lúa sản lượng trung bình, thấp và cao thì đều vừa đủ 1 đấu. Hỏi bao nhiêu thóc nhận được từ mỗi bó lúa sản lượng cao, trung bình, thấp?*

**Giải.** Gọi $x, y, z$ là số thóc nhận được tương ứng từ một bó lúa sản lượng cao, trung bình và sản lượng thấp. Lập hệ phương trình, lập phương trận và đưa hệ số đầu về $0$ bằng cách nhân cột đầu với $2$ và trừ cho cột $3$, ta được

$$\begin{cases} 2x + y = 1 \\ 3y + z = 1 \\ 4z + x = 1 \end{cases} \Rightarrow \begin{cases} 2x + y = 1 \\ 3y + z = 1 \\ x + 4z = 1 \end{cases} \Rightarrow \begin{pmatrix} 1 & 0 & 2 \\ 0 & 3 & 1 \\ 4 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 1 \times 2 - 2 & 0 & 2 \\ 0 \times 2 - 1 & 3 & 1 \\ 4 \times 2 - 0 & 1 & 0 \\ 1 \times 2 - 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ -1 & 3 & 1 \\ 8 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix}.$$

Khi giải hệ phương trình trên nhờ biến đổi phương trận, xuất hiện hệ số âm $(-1)$. *Liu Hui* giải thích: Số dương được hiểu là số tiền, số thóc, số vật, là lãi,..., là "thêm vào", số âm là "bớt đi", là lỗ (trong buôn bán). *Liu Hui* đã phát biểu *Quy tắc cộng trừ các số dương âm*, dưới ngôn ngữ hiện đại được phát biểu như sau:

$$(\pm a) - (\pm b) = \pm(a - b); \quad (\pm a) - (\mp b) = \pm(a + b); \quad 0 - (+b) = -b; \quad 0 - (-b) = b.$$

$$(\pm a) + (\mp b) = \pm(a - b); \quad (\pm a) + (\pm b) = \pm(a + b); \quad 0 + (+b) = +b; \quad 0 - (+b) = -b.$$

Quy tắc trên cũng có thể viết dưới dạng:

$$a - b = \begin{cases} (|a| - |b|)\operatorname{sgn} a & \text{khi } \operatorname{sgn} a = \operatorname{sgn} b \\ (|a| + |b|)\operatorname{sgn} a & \text{khi } \operatorname{sgn} a = -\operatorname{sgn} b \end{cases}; \qquad 0 - b = -|b|\operatorname{sgn} b;$$

$$a + b = \begin{cases} (|a| - |b|)\operatorname{sgn} a & \text{khi } \operatorname{sgn} a = -\operatorname{sgn} b \\ (|a| + |b|)\operatorname{sgn} a & \text{khi } \operatorname{sgn} a = \operatorname{sgn} b \end{cases}; \qquad 0 + b = |b|\operatorname{sgn} b.$$

Ở đây hàm dấu $\operatorname{sgn} a = \begin{cases} 1 & \text{khi } a > 0 \\ -1 & \text{khi } a < 0 \end{cases}$ và trị tuyệt đối $|a| = \begin{cases} a & \text{khi } a > 0 \\ -a & \text{khi } a < 0 \end{cases}$.

Từ đây suy ra quy tắc nhân số âm với số tự nhiên. Áp dụng quy tắc này để biến đổi ma trận, ta có:

$$\Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ -1 \times 3 + 3 & 3 & 1 \\ 8 \times 3 + 1 & 1 & 0 \\ 1 \times 3 + 1 & 1 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 & 2 \\ 0 & 3 & 1 \\ 25 & 1 & 0 \\ 4 & 1 & 1 \end{pmatrix} \Rightarrow \begin{cases} z = \dfrac{4}{25} \\ y = \dfrac{7}{25} \\ x = \dfrac{9}{25}. \end{cases}$$

**Bài 7 (Bài 4 [1]).** *5 bó lúa sản lượng cao bớt 7 bó lúa sản lượng thấp còn 1 đấu 1 thăng; 7 bó lúa sản lượng cao bớt 5 đấu sản lượng thấp còn 2 đấu 5 thăng. Hỏi bao nhiêu thóc nhận được từ 1 bó lúa sản lượng loại cao, thấp?*

**Giải.** Gọi $x$ và $y$ là số thóc (tính theo thăng) nhận được tương ứng từ một bó lúa sản lượng cao và sản lượng thấp. (*Lưu ý 3.* $1$ đấu $= 10$ thăng.) Theo bài ra ta có hệ

$$\begin{cases} 5x - 7y = 11 \\ 7x - 5y = 25 \end{cases} \Rightarrow \begin{pmatrix} 7 & 5 \\ -5 & -7 \\ 25 & 11 \end{pmatrix} \Rightarrow \begin{pmatrix} 7 \times 5 - 5 \times 7 & 5 \\ -5 \times 5 - (-7) \times 7 & -7 \\ 25 \times 5 - 11 \times 7 & 11 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 5 \\ 24 & -7 \\ 48 & 11 \end{pmatrix} \Rightarrow \begin{cases} y = \dfrac{48}{24} = 2 \\ x = 5. \end{cases}$$

**Bài 8 (Bài 5 [1]).** *Nếu từ 6 bó lúa sản lượng cao bớt đi 1 đấu 8 thăng thì bằng 10 bó lúa sản lượng thấp; Nếu từ 15 bó lúa sản lượng thấp bớt đi 5 thăng thì bằng 5 bó lúa sản lượng cao. Hỏi bao nhiêu thóc nhận được từ 1 bó lúa sản lượng cao và từ 1 bó sản lượng thấp?*

**Giải.** Gọi $x$ và $y$ là số thóc (tính theo thăng) nhận được tương ứng từ một bó lúa sản lượng cao và sản lượng thấp. Theo bài ra ta có hệ

$$\begin{cases} 6x - 18 = 10y \\ 15y - 5 = 5x \end{cases} \Rightarrow \begin{cases} 6x - 10y = 18 \\ -5x + 15y = 5 \end{cases} \Rightarrow \begin{pmatrix} -5 & 6 \\ 15 & -10 \\ 5 & 18 \end{pmatrix} \Rightarrow \begin{pmatrix} -1 & 3 \\ 3 & -5 \\ 1 & 9 \end{pmatrix} \Rightarrow \begin{pmatrix} -1 \times 3 + 3 & 3 \\ 3 \times 3 - 5 & -5 \\ 1 \times 3 + 9 & 9 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 3 \\ 4 & -5 \\ 12 & 9 \end{pmatrix} \Rightarrow \begin{cases} y = 3 \\ x = 8. \end{cases}$$

**Bài 9 (Bài 6 [1]).** *Thêm 6 đấu vào 3 bó lúa sản lượng cao thì được 10 bó lúa sản lượng thấp; Thêm 1 đấu vào 5 bó lúa sản lượng thấp thì bằng 2 bó sản lượng cao. Hỏi bao nhiêu đấu thóc nhận được từ 1 bó lúa loại sản lượng cao hoặc thấp?*

**Giải.** Gọi $x$ và $y$ là số thóc (tính theo đấu) nhận được tương ứng từ một bó lúa sản lượng thấp và sản lượng cao. Lập hệ và biến đổi:

$$\begin{cases} 3y + 6 = 10x \\ 5x + 1 = 2y \end{cases} \Rightarrow \begin{cases} -10x + 3y = -6 \\ 5x - 2y = -1 \end{cases} \Rightarrow \begin{pmatrix} 5 & 10 \\ -2 & -3 \\ -1 & 6 \end{pmatrix} \Rightarrow \begin{pmatrix} 5 \times 2 - 10 & 10 \\ -2 \times 2 - (-3) & -3 \\ -1 \times 2 - 6 & 6 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 10 \\ -1 & -3 \\ -8 & 6 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 10 \\ 1 & -3 \\ 8 & 6 \end{pmatrix} \Rightarrow \begin{cases} y = 8 \\ x = 3. \end{cases}$$

**Bài 10 (Bài 9 [1]).** *5 con chim sẻ và 6 con chim én nặng 1 cân. Nếu đổi 1 con chim sẻ cho 1 con én thì số cân bằng nhau. Hỏi mỗi chim sẻ và mỗi chim én nặng bao nhiêu?*

**Giải.** Gọi $x$ và $y$ tương ứng là trọng lượng của một con chim sẻ và một con chim én ($1$ cân $= 16$ lạng). Ta có hệ phương trận và đáp số:

$$\begin{cases} 5x + 6y = 16 \\ 4x + y = 5y + x \end{cases} \Rightarrow \begin{cases} 5x + 6y = 16 \\ 3x - 4y = 0 \end{cases} \Rightarrow \begin{pmatrix} 3 & 5 \\ -4 & 6 \\ 0 & 16 \end{pmatrix} \Rightarrow \begin{pmatrix} 3 \times 5 - 5 - 5 - 5 & 5 \\ -4 \times 5 - 6 - 6 - 6 & 6 \\ 0 \times 5 - 16 - 16 - 16 & 16 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 5 \\ -38 & 6 \\ -48 & 16 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 5 \\ 38 & 6 \\ 48 & 16 \end{pmatrix} \Rightarrow \begin{cases} y = \dfrac{24}{19} \\ x = \dfrac{32}{19}. \end{cases}$$

**Bài 11 (Bài 8 [1]).** *Bán 2 con trâu, 5 con cừu mua 13 con lợn thì dư 1000 quan; Bán 3 con trâu, 3 con lợn mua 9 con cừu thì vừa đủ tiền. Bán 6 con cừu, 8 con lợn mua 5 con trâu thì thiếu 600 quan. Hỏi giá một con trâu, cừu và lợn.*

**Giải.** Gọi $x, y, z$ tương ứng là giá tiền một con trâu, cừu và lợn. Theo bài ra ta có hệ

$$\begin{cases} 2x + 5y = 13z + 1000 \\ 3x + 3z = 9y \\ 6y + 8z = 5x - 600 \end{cases} \Rightarrow \begin{cases} 2x + 5y - 13z = 1000 \\ x - 3y + z = 0 \\ -5x + 6y + 8z = -600 \end{cases}$$

$$\Rightarrow \begin{pmatrix} -5 & 1 & 2 \\ 6 & -3 & 5 \\ 8 & 1 & -13 \\ -600 & 0 & 1000 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ -9 & -11 & 5 \\ 13 & 15 & -13 \\ -600 & -1000 & 1000 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ 9 & 11 & 5 \\ -13 & -15 & -13 \\ 600 & 1000 & 1000 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ 9 \times 11 - 11 \times 9 & 11 & 5 \\ -13 \times 11 - (-15) \times 9 & -15 & -13 \\ 600 \times 11 - 1000 \times 9 & 1000 & 1000 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ 0 & 11 & 5 \\ -8 & -15 & -13 \\ -2400 & 1000 & 1000 \end{pmatrix} \Rightarrow \begin{cases} z = 300 \\ y = \dfrac{1000 + 15z}{11} = 500 \\ x = 1200. \end{cases}$$

**Bài 12 (Bài 15 [1]).** *2 bó lúa A hơn 1 bó lúa B là 1 cân, 3 bó lúa B hơn 1 bó C là 1 cân, 4 bó lúa C hơn 1 bó A là 1 cân. Hỏi mỗi bó lúa các loại nặng bao nhiêu?*

**Giải.** Gọi $x, y, z$ tương ứng là số cân lúa mỗi bó loại $A, B, C$. Lập hệ và biến đổi ma trận:

$$\begin{cases} 2x = 1 + y \\ 3y = 1 + z \\ 4z = 1 + x \end{cases} \Rightarrow \begin{pmatrix} -1 & 0 & 2 \\ 0 & 3 & -1 \\ 4 & -1 & 0 \\ 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} -1 \times 2 + 2 & 0 & 2 \\ 0 \times 2 + (-1) & 3 & -1 \\ 4 \times 2 + 0 & -1 & 0 \\ 1 \times 2 + 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ -1 & 3 & -1 \\ 8 & -1 & 0 \\ 3 & 1 & 1 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ -1 \times 3 + 3 & 3 & -1 \\ 8 \times 3 + (-1) & -1 & 0 \\ 3 \times 3 + 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 2 \\ 0 & 3 & -1 \\ 23 & -1 & 0 \\ 10 & 1 & 1 \end{pmatrix}.$$

Vậy $1$ bó lúa loại $C$ nặng $z = \dfrac{10}{23}$ cân; $1$ bó lúa loại $B$ nặng $y = \dfrac{11}{23}$; $1$ bó loại $A$ nặng $x = \dfrac{17}{23}$ cân.

**Nhận xét.** Số âm xuất hiện ngay trong phát biểu các bài số 7–12. Trong các bài 13–18 dưới đây, số âm xuất hiện trong quá trình biến đổi phương trận. Đáp số cuối cùng vẫn là các số dương. Trong một số bài, để lời giải ngắn gọn, chúng tôi đã dùng phép nhân thay cho phép trừ liên tiếp.

**Bài 13 (Bài 12 [1]).** *1 con ngựa khỏe, 2 con ngựa thường và 3 con ngựa yếu có thể thồ được 40 đảm hàng (1 đảm = 30 cân) khi đi trên đường bằng, nhưng không thể leo dốc. Khi thêm 1 con ngựa thường vào 1 con ngựa khỏe, thêm 1 con ngựa yếu vào các con ngựa thường, thêm 1 con ngựa khỏe vào số ngựa yếu thì tất cả chúng đều leo được dốc. Hỏi mỗi con ngựa mỗi loại mang được bao nhiêu đảm hàng?*

**Giải.** Gọi $x, y, z$ tương ứng là số đảm mỗi con ngựa khỏe, ngựa thường và ngựa yếu mang được. Lập hệ và biến đổi ta được:

$$\begin{cases} x + y = 40 \\ 2y + z = 40 \\ 3z + x = 40 \end{cases} \Rightarrow \begin{pmatrix} 1 & 0 & 1 \\ 0 & 2 & 1 \\ 3 & 1 & 0 \\ 40 & 40 & 40 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 1 \\ -1 & 2 & 1 \\ 3 & 1 & 0 \\ 0 & 40 & 40 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 1 \\ -1 \times 2 + 2 & 2 & 1 \\ 3 \times 2 + 1 & 1 & 0 \\ 0 \times 2 + 40 & 40 & 40 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 1 \\ 0 & 2 & 1 \\ 7 & 1 & 0 \\ 40 & 40 & 40 \end{pmatrix}.$$

Vậy $1$ ngựa yếu mang được $z = \dfrac{40}{7} = 5\dfrac{5}{7}$ đảm; $1$ con ngựa thường mang $y = \dfrac{40 - z}{2} = 17\dfrac{1}{7}$ đảm; một con ngựa khỏe mang được $22\dfrac{6}{7}$ đảm.

**Bài 14 (Bài 16 [1]).** *1 sếp, 5 quan và 10 người lính góp 10 con gà. Giả sử 10 quan, 1 sếp và 5 người lính góp 8 con gà; 5 sếp, 10 quan và 1 người lính góp 6 con gà. Hỏi mỗi người góp bao nhiêu gà?*

**Giải.** Gọi $x, y, z$ tương ứng là số gà mà sếp, quan và lính góp. Theo bài ra ta có hệ:

$$\begin{cases} x + 5y + 10z = 10 \\ 10x + y + 5z = 8 \\ 5x + 10y + z = 6 \end{cases} \Rightarrow \begin{pmatrix} 5 & 10 & 1 \\ 10 & 1 & 5 \\ 1 & 5 & 10 \\ 6 & 8 & 10 \end{pmatrix} \Rightarrow \begin{pmatrix} 5 - 1 \times 5 & 10 - 1 \times 10 & 1 \\ 10 - 5 \times 5 & 1 - 5 \times 10 & 5 \\ 1 - 10 \times 5 & 5 - 10 \times 10 & 10 \\ 6 - 10 \times 5 & 8 - 10 \times 10 & 10 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 1 \\ -15 & -49 & 5 \\ -49 & -95 & 10 \\ -44 & -92 & 10 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 1 \\ 15 \times 49 - 49 \times 15 & 49 & 5 \\ 49 \times 49 - 95 \times 15 & 95 & 10 \\ 44 \times 49 - 92 \times 15 & 92 & 10 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 5 \\ 0 & 49 & 10 \\ 976 & 95 & 1 \\ 776 & 92 & 6 \end{pmatrix}.$$

Vậy mỗi lính góp $z = \dfrac{776}{976} = \dfrac{97}{122}$ con gà; mỗi quan góp $y = \dfrac{92 - 95z}{49} = \dfrac{41}{122}$ con gà; mỗi sếp góp $x = \dfrac{6 - z - 10y}{5} = \dfrac{45}{122}$ con gà.

**Bài 15 (Bài 14 [2]).** *Thu hoạch 2 vuông (luống) hạt kê trắng, 3 vuông hạt kê xanh, 4 vuông hạt kê vàng và 5 vuông hạt kê đen, nếu để riêng thì không đủ 1 đấu. Nếu thêm sản lượng mỗi thứ một vuông kê xanh và kê vàng vào kê trắng; kê vàng và kê đen vào kê xanh, kê đen kê trắng vào kê vàng, kê trắng kê xanh vào kê đen, thì đều được đủ 1 đấu. Hỏi mỗi loại là bao nhiêu?*

**Giải.** Gọi $x, y, z, u$ tương ứng là sản lượng mỗi loại kê trắng, xanh, vàng, đen. Ta có hệ

$$\begin{cases} 2x + y + z = 1 \\ 3y + z + u = 1 \\ 4z + u + x = 1 \\ 5u + x + y = 1 \end{cases} \Rightarrow \begin{cases} 2x + y + z = 1 \\ 3y + z + u = 1 \\ x + 4z + u = 1 \\ x + y + 5u = 1 \end{cases}$$

$$\begin{pmatrix} 1 & 1 & 0 & 2 \\ 1 & 0 & 3 & 1 \\ 0 & 4 & 1 & 1 \\ 5 & 1 & 1 & 0 \\ 1 & 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 1 - 1 & 1 \times 2 - 2 & 0 & 2 \\ 1 - 0 & 0 \times 2 - 1 & 3 & 1 \\ 0 - 4 & 4 \times 2 - 1 & 1 & 1 \\ 5 - 1 & 1 \times 2 - 0 & 1 & 0 \\ 1 - 1 & 1 \times 2 - 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 2 \\ 1 & -1 & 3 & 1 \\ -4 & 7 & 1 & 1 \\ 4 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 2 \\ 1 - 1 & -1 \times 3 + 3 & 3 & 1 \\ -4 + 7 & 7 \times 3 + 1 & 1 & 1 \\ 4 + 2 & 2 \times 3 + 1 & 1 & 0 \\ 0 + 1 & 1 \times 3 + 1 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 2 \\ 0 & 0 & 3 & 1 \\ 3 & 22 & 1 & 1 \\ 6 & 7 & 1 & 0 \\ 1 & 4 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 2 \\ 0 & 0 & 3 & 1 \\ 3 \times 22 - 22 \times 3 & 22 & 1 & 1 \\ 6 \times 22 - 7 \times 3 & 7 & 1 & 0 \\ 1 \times 22 - 4 \times 3 & 4 & 1 & 1 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 2 \\ 0 & 0 & 3 & 1 \\ 0 & 22 & 1 & 1 \\ 111 & 7 & 1 & 0 \\ 10 & 4 & 1 & 1 \end{pmatrix}.$$

Vậy $1$ vuông kê đen cho $u = \dfrac{10}{111}$ đấu; $1$ vuông kê vàng cho $z = \dfrac{4 - 7u}{22} = \dfrac{17}{111}$ đấu; $1$ vuông kê xanh cho $y = \dfrac{28}{111}$; $1$ vuông kê trắng cho $x = \dfrac{11}{37}$ đấu.

**Bài 16 (Bài 17 [1]).** *5 con cừu, 4 con chó, 3 con gà và 2 con thỏ giá 1496 văn. 4 con cừu, 2 con chó, 6 con gà và 3 con thỏ giá 1175 văn. 3 con cừu, 1 con chó, 7 con gà và 5 con thỏ giá 958 văn. 2 con cừu, 3 con chó, 5 con gà và 1 con thỏ giá 861 văn. Hỏi giá tiền mỗi con mỗi loại.*

**Giải.** Gọi $x, y, z, u$ tương ứng là giá tiền một con cừu, chó, gà và thỏ. Theo bài ra ta có hệ

$$\begin{cases} 5x + 4y + 3z + 2u = 1496 \\ 4x + 2y + 6z + 3u = 1175 \\ 3x + y + 7z + 5u = 958 \\ 2x + 3y + 5z + u = 861 \end{cases} \Rightarrow \begin{pmatrix} 2 & 3 & 4 & 5 \\ 3 & 1 & 2 & 4 \\ 5 & 7 & 6 & 3 \\ 1 & 5 & 3 & 2 \\ 861 & 958 & 1175 & 1496 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 2 \times 5 - 5 \times 2 & 3 \times 5 - 5 \times 3 & 4 \times 5 - 5 \times 4 & 5 \\ 3 \times 5 - 4 \times 2 & 1 \times 5 - 4 \times 3 & 2 \times 5 - 4 \times 4 & 4 \\ 5 \times 5 - 3 \times 2 & 7 \times 5 - 3 \times 3 & 6 \times 5 - 3 \times 4 & 3 \\ 1 \times 5 - 2 \times 2 & 5 \times 5 - 2 \times 3 & 3 \times 5 - 2 \times 4 & 2 \\ 861 \times 5 - 1496 \times 2 & 958 \times 5 - 1496 \times 3 & 1175 \times 5 - 1496 \times 4 & 1496 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 5 \\ 7 & -7 & 6 & 4 \\ 19 & 26 & -18 & 3 \\ 1 & 19 & -7 & 2 \\ 1313 & 302 & 109 & 1496 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 5 \\ 0 & -7 \times 6 + 6 \times 7 & 6 & 4 \\ 45 & 26 \times 6 - 18 \times 7 & -18 & 3 \\ 20 & 19 \times 6 - 7 \times 7 & -7 & 2 \\ 1615 & 302 \times 6 + 109 \times 7 & 109 & 1496 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 5 \\ 0 & 0 & 6 & 4 \\ 45 & 30 & -18 & 3 \\ 20 & 65 & -7 & 2 \\ 1615 & 2575 & 109 & 1496 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 5 \\ 0 & 0 & 6 & 4 \\ 9 & 6 & -18 & 3 \\ 4 & 13 & -7 & 2 \\ 323 & 515 & 109 & 1496 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 5 \\ 0 & 0 & 6 & 4 \\ 9 \times 6 - 6 \times 9 & 6 & -18 & 3 \\ 4 \times 6 - 13 \times 9 & 13 & -7 & 2 \\ 323 \times 6 - 515 \times 9 & 515 & 109 & 1496 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 5 \\ 0 & 0 & 6 & 4 \\ 0 & 6 & -18 & 3 \\ 93 & 13 & -7 & 2 \\ 2697 & 515 & 109 & 1496 \end{pmatrix}.$$

Vậy một con thỏ giá $u = \dfrac{2697}{93} = 29$ văn; một con gà giá $z = \dfrac{515 - 13u}{6} = 23$ văn; một con chó giá $y = 121$ văn; một con cừu giá $x = 177$ văn.

**Bài 17 (Bài 18).** *9 đấu vừng, 7 đấu mì, 3 đấu đỗ, 2 đấu đậu và 5 đấu kê giá 140 văn; 7 đấu vừng, 6 đấu mì, 4 đấu đỗ, 5 đấu đậu và 3 đấu kê giá 128 văn; 3 đấu vừng, 5 đấu mì, 7 đấu đỗ, 6 đấu đậu và 4 đấu kê giá 116 văn; 2 đấu vừng, 5 đấu mì, 3 đấu đỗ, 9 đấu đậu và 4 đấu kê giá 112 văn; 1 đấu vừng, 3 đấu mì, 2 đấu đỗ, 8 đấu đậu và 5 đấu kê giá 95 văn. Hỏi giá mỗi đấu mỗi loại?*

**Giải.** Gọi $x, y, z, u, v$ tương ứng là giá tiền mỗi đấu vừng, mì, đỗ, đậu và kê. Theo bài ra ta có hệ

$$\begin{cases} 9x + 7y + 3z + 2u + 5v = 140 \\ 7x + 6y + 4z + 5u + 3v = 128 \\ 3x + 5y + 7z + 6u + 4v = 116 \\ 2x + 5y + 3z + 9u + 4v = 112 \\ x + 3y + 2z + 8u + 5v = 95 \end{cases} \Rightarrow \begin{pmatrix} 1 & 2 & 3 & 7 & 9 \\ 3 & 5 & 5 & 6 & 7 \\ 2 & 3 & 7 & 4 & 3 \\ 8 & 9 & 6 & 5 & 2 \\ 5 & 4 & 4 & 3 & 5 \\ 95 & 112 & 116 & 128 & 140 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 20 & 31 & 8 & 5 & 7 \\ 15 & 21 & 18 & 15 & 3 \\ 70 & 77 & 16 & 31 & 2 \\ 40 & 26 & 7 & -8 & 5 \\ 715 & 728 & 208 & 172 & 140 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 4 & 31 & 8 & 5 & 7 \\ 3 & 21 & 18 & 15 & 3 \\ 14 & 77 & 16 & 31 & 2 \\ 8 & 26 & 7 & -8 & 5 \\ 143 & 728 & 208 & 172 & 140 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 0 & 0 & 0 & 5 & 7 \\ -12 & 360 & 30 & 15 & 3 \\ 12 & 576 & 168 & 31 & 2 \\ 9 & -378 & -99 & -8 & 5 \\ 78 & 1692 & 336 & 172 & 140 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 0 & 0 & 0 & 5 & 7 \\ -4 & 20 & 10 & 15 & 3 \\ 4 & 32 & 56 & 31 & 2 \\ 3 & -21 & -33 & -8 & 5 \\ 26 & 94 & 112 & 172 & 140 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 0 & 0 & 0 & 5 & 7 \\ 0 & 0 & 10 & 15 & 3 \\ 52 & 80 & 56 & 31 & 2 \\ -6 & -45 & -33 & -8 & 5 \\ 224 & 130 & 112 & 172 & 140 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 0 & 0 & 0 & 5 & 7 \\ 0 & 0 & 10 & 15 & 3 \\ 26 & 16 & 56 & 31 & 2 \\ -3 & -9 & -33 & -8 & 5 \\ 112 & 26 & 112 & 172 & 140 \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 0 & 0 & 0 & 5 & 7 \\ 0 & 0 & 10 & 15 & 3 \\ 0 & 16 & 56 & 31 & 2 \\ 186 & -9 & -33 & -8 & 5 \\ 1116 & 26 & 112 & 172 & 140 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 9 \\ 0 & 0 & 0 & 5 & 7 \\ 0 & 0 & 10 & 15 & 3 \\ 0 & 16 & 56 & 31 & 2 \\ 93 & -9 & -33 & -8 & 5 \\ 558 & 26 & 112 & 172 & 140 \end{pmatrix}.$$

**Đáp số:** Giá kê là $v = \dfrac{558}{93} = 6$ văn, giá đậu là $u = 5$ văn, giá đỗ là $z = 3$ văn, giá mì là $y = 4$ văn, giá vừng là $x = 7$ văn.

**Bài 18 (Bài 13 [1]).** *5 gia đình có một cái giếng chung cần góp dây làm gầu. Để gầu múc được nước, cần 2 đoạn dây của gia đình A thêm 1 đoạn dây của gia đình B, hoặc 1 đoạn dây của gia đình B thêm 3 đoạn dây của C, hoặc 4 đoạn dây của gia đình C cần thêm 1 đoạn dây của gia đình D, hoặc 5 đoạn dây của gia đình D thêm 1 dây của gia đình E, hoặc 6 đoạn dây của gia đình E thêm 1 đoạn dây của gia đình A. Hỏi giếng sâu bao nhiêu và độ dài mỗi đoạn dây của mỗi gia đình.*

**Giải.** Gọi $x, y, z, u, v$ tương ứng là độ dài sợi dây (thốn) của các gia đình $A, B, C, D, E$ và $a$ (thốn) là độ sâu của giếng. Theo bài ra ta có

$$\begin{cases} 2x + y = a \\ 3y + z = a \\ 4z + u = a \\ 5u + v = a \\ 6v + x = a \end{cases} \Leftrightarrow \begin{cases} 2x + y = a \\ 3y + z = a \\ 4z + u = a \\ 5u + v = a \\ x + 6v = a \end{cases} \Rightarrow \begin{pmatrix} 1 & 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 3 & 1 \\ 0 & 0 & 4 & 1 & 0 \\ 0 & 5 & 1 & 0 & 0 \\ 6 & 1 & 0 & 0 & 0 \\ a & a & a & a & a \end{pmatrix}$$

$$\Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 2 \\ -1 & 0 & 0 & 3 & 1 \\ 0 & 0 & 4 & 1 & 0 \\ 0 & 5 & 1 & 0 & 0 \\ 12 & 1 & 0 & 0 & 0 \\ a & a & a & a & a \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 3 & 1 \\ 1 & 0 & 4 & 1 & 0 \\ 0 & 5 & 1 & 0 & 0 \\ 36 & 1 & 0 & 0 & 0 \\ 4a & a & a & a & a \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 3 & 1 \\ 0 & 0 & 4 & 1 & 0 \\ -1 & 5 & 1 & 0 & 0 \\ 144 & 1 & 0 & 0 & 0 \\ 15a & a & a & a & a \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 3 & 1 \\ 0 & 0 & 4 & 1 & 0 \\ 0 & 5 & 1 & 0 & 0 \\ 721 & 1 & 0 & 0 & 0 \\ 76a & a & a & a & a \end{pmatrix}.$$

Vậy $v = \dfrac{76a}{721}$. Chọn $a = 721$ thốn ($1$ thốn $= 2{,}3\text{ cm}$).

Một sợi dây nhà $E$ dài $76$ thốn; một sợi nhà $D$ dài $u = 129$ thốn; một sợi dây nhà $C$ dài $z = 148$ thốn; một sợi dây nhà $B$ dài $y = 191$ thốn; một sợi dây nhà $A$ dài $x = 265$ thốn.

**Lời bình.** Bài 18 (Bài 13 [1]) thường được cho là bài dạng hệ phương trình vô định (5 phương trình 6 ẩn). Thực chất đây là bài giải phương trình xác định (5 phương trình 5 ẩn nếu coi $a$ là tham số và đưa về hệ 5 phương trình 5 ẩn bằng cách đặt ẩn phụ $x' = \dfrac{x}{a}, \; y' = \dfrac{y}{a}, \; z' = \dfrac{z}{a}, \; u' = \dfrac{u}{a}, \; v' = \dfrac{v}{a}$). *Liu Hui* coi đây là phương trình xác định và giải theo phương pháp phương trận (xem [1]).

## Tài liệu dẫn

1. 劉徽 Liu Hui, 九章算術, *Cửu chương toán thuật*, năm 263. Tiếng Nga: Berezina, trong *Các nghiên cứu lịch sử toán học*, Tập X, Nhà xuất bản Khoa học Kĩ thuật Moscow, 1957, trang 425–584; Tiếng Anh: Shen Kangshen, John N. Crossley, and Anthony W.-C. Lun, *The Nine Chapters on the Mathematical Art*, Oxford 1999.
2. Roger Hart, *The Chinese Roots of Linear Algebra*, The Johns Hopkins University Press, Baltimore, USA, 2011.
3. Lam Lay-Yong and Shen Kangshen, *Methods of Solving Linear Equations in Traditional China*, Historia Mathematics 16 (1989), 107–122.
4. Martzloff, J.-C., *A history of Chinese mathematics*, Berlin, Springer, 1997.
5. Ya-xiang Yuan, *Jiu Zhang Suan Shu and the Gauss Algorithm for Linear Equations*, Documenta Mathematica, Extra Volume ISMP (2012) 9–14. Bản dịch tiếng Việt: Dương Thị Hoàng Linh, tạp chí Pi, tập 4 (2020), số 4, trang 42–45.
