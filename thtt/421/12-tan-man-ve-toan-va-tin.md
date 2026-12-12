---
layout: thtt_article
title: "Tản mạn về Toán và Tin"
slug: "12-tan-man-ve-toan-va-tin"
section: "Tin học"
author: "Nguyễn Xuân Huy (Viện Công nghệ Thông tin)"
issue: 421
month: "07"
year: 2012
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/421/12-tan-man-ve-toan-va-tin/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/photos/header-tin-hoc.webp' | relative_url }}" alt="Tin học">
</figure>

Toán học và Tin học luôn song hành và bổ trợ chặt chẽ cho nhau: nhiều thành tựu Tin học xây dựng trên nền tảng Toán học, và ngược lại Tin học cũng gợi mở hàng loạt bài toán thú vị cho các nhà toán học. Bài viết giới thiệu vài mẩu chuyện và bài toán minh họa mối liên hệ gắn bó ấy.

Trước hết, khá nhiều đề thi học sinh giỏi Tin học bắt nguồn từ các đề Toán. Dưới đây là một thí dụ tiêu biểu.

## Lát nền

*Bài toán:* Cần lát kín một nền nhà hình vuông cạnh $n = 2^t$ ($t \in \mathbb{Z},\; t > 1$) bị khuyết một ô thoát nước tại vị trí $(x, y)$ bằng các viên gạch hình thước thợ (chữ L) gồm $3$ ô vuông đơn vị. Hai viên gạch chung cạnh (dù chỉ $1$ đơn vị dài) phải khác màu nhau. Các ô đánh số theo dòng $x = 1, 2, \dots, n$ (từ trên xuống) và cột $y = 1, 2, \dots, n$ (từ trái sang phải). Hãy chỉ ra một cách lát dùng ít màu nhất.

Nếu đặt dưới góc độ đề Toán, yêu cầu thường là: *Chứng minh với mọi $t > 1$ luôn có cách lát thỏa mãn điều kiện bài toán bằng tối thiểu $3$ màu.* Còn trong đề Tin học, thí sinh cần xây dựng một *thuật toán* cụ thể cho từng giá trị $t$. Thuật toán dưới đây do bạn Lê Hoàng Hải (lớp 10 chuyên Tin, ĐHKHTN – ĐHQG Hà Nội, năm 2002) đề xuất.

Khi $n = 2$, chỉ cần $1$ viên gạch màu $1$. Với mọi $n > 2$, ta xây dựng thuật toán dùng tối đa $3$ màu gồm hai pha.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/12-toan-tin-h1.svg' | relative_url }}" alt="Hình 1 — Lát nền nhà n = 8, t = 3, ô thoát nước (5, 6)">
  <figcaption>Hình 1. Lát nền nhà: $n = 8,\; t = 3$, ô thoát nước tại vị trí $x = 5,\; y = 6$.</figcaption>
</figure>

### Pha 1. Lát nền nhà chừa ô trống tại góc cuối cùng $(n, n)$

Khởi tạo hình vuông $2 \times 2$ ở góc trên–trái dưới dạng ma trận: ba ô điền màu $1$, ô góc dưới–phải $(2, 2)$ tạm điền màu $2$ (phần tô đậm ở Hình 2a). Gọi khối khởi tạo này là $A$.

Ở mỗi bước nhân đôi kích thước, ta thực hiện $3$ phép biến đổi (Hình 2b và Hình 3a):
- Tịnh tiến $A$ theo đường chéo xuống dưới–phải để được khối $B$.
- Lật $A$ sang phải (đối xứng qua trục tung) và đổi màu mỗi ô $m \mapsto 4 - m$ (*phép lật bù 4*) để được khối $C$.
- Lật $A$ xuống dưới (đối xứng qua trục hoành) kèm phép lật bù $4$ để được khối $D$.

Thu được ma trận $4 \times 4$ (Hình 2b). Lặp lại quy trình trên với ma trận $4 \times 4$ ta thu được ma trận $8 \times 8$ (Hình 2c), và tiếp tục nhân đôi cạnh đến khi $k = n$. Cuối cùng, sửa ô $(n, n)$ từ giá trị $2$ thành $0$ (ô thoát nước). Nền nhà khi đó được lát hợp lệ bằng tối đa $3$ màu $1, 2, 3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/12-toan-tin-h2.svg' | relative_url }}" alt="Hình 2 — Pha 1: khởi tạo 2x2, mở rộng 4x4 và 8x8">
  <figcaption>Hình 2. Quá trình xây dựng bảng lát ở Pha 1.</figcaption>
</figure>

### Pha 2. Dịch chuyển ô trống $(n, n)$ tới vị trí $(x, y)$

Thao tác cơ sở là dịch chuyển ô $(d, c)$ từ một góc của hình vuông cạnh $k$ về một trong $4$ ô ở tâm của hình vuông đó, với độ dịch chuyển $(dx, dy)$ theo dòng và cột tùy hướng:
- Hướng $B \to A$: $dx = dy = -1$;
- Hướng $A \to B$: $dx = dy = 1$;
- Hướng $D \to C$: $dx = -1,\; dy = 1$;
- Hướng $C \to D$: $dx = 1,\; dy = -1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/12-toan-tin-h3.svg' | relative_url }}" alt="Hình 3 — Pha 2: dịch chuyển ô trống (8,8) tới tâm (4,4)">
  <figcaption>Hình 3. Ô trống $(8, 8)$ được dịch chuyển đến tâm $(4, 4)$ với $dx = -1,\; dy = -1$.</figcaption>
</figure>

Để đưa ô trống $(d, c)$ đến $(x, y)$, ta chia hình vuông cạnh $k$ thành $4$ phần tư $A, B, C, D$ và đưa cả hai ô $(d, c)$ và $(x, y)$ về cùng một phần tư. Lặp lại cho tới khi $k = 2$: trong khối $2 \times 2$ chứa ô trống $(d, c)$ và ô $(x, y)$ (ba ô còn lại cùng màu), chỉ cần hoán đổi hai ô $(d, c)$ và $(x, y)$ là xong. $\blacksquare$

## Thế nào là tồn tại?

Trong lịch sử toán học tồn tại hai cách nhìn về tính tồn tại: một trường phái chấp nhận chứng minh *phản chứng* (giả sử phủ định của mệnh đề $A$ dẫn đến mâu thuẫn), còn trường phái kiến thiết đòi hỏi phải chỉ ra *thuật toán* cụ thể để tìm ra $A$. Do đó, đề Toán thường nhấn mạnh việc chứng minh hoặc lập công thức, trong khi đề Tin yêu cầu chương trình máy tính chạy đúng trên nhiều bộ dữ liệu kiểm thử (ví dụ với bài Lát nền: $t = 10 \Rightarrow n = 1024$, $(x, y) = (123, 17)$, số màu là $3$, thời gian chạy dưới $2$ giây).

## Muốn giỏi Tin phải giỏi Toán

Thiếu nền tảng toán học, người lập trình rất dễ lúng túng trước các bài toán Tin học. Xét bài toán **Cắt** sau đây:

*Cho hình chữ nhật kích thước $m \times n$ ($m, n \in \mathbb{N}$) chia thành các ô vuông đơn vị.*

a) *Tính số ô đơn vị bị đường chéo cắt (một ô bị cắt nếu đường chéo có ít nhất $2$ điểm chung với ô đó).*

b) *Liệt kê các ô bị cắt theo thứ tự dòng $x = 1, 2, \dots, m$ (từ dưới lên) và cột $y = 1, 2, \dots, n$ (từ trái sang phải).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/12-toan-tin-h4.svg' | relative_url }}" alt="Hình 4 — Hình chữ nhật 9x15 với đường chéo cắt 21 ô">
  <figcaption>Hình 4. Thí dụ $m = 9,\; n = 15$: số ô bị cắt là $21$, gồm $(1,1), (1,2), (2,2), (2,3), (2,4), (3,4), (3,5), (4,6), (4,7), (5,7), (5,8), (5,9), (6,9), (6,10), (7,11), (7,12), (8,12), (8,13), (8,14), (9,14), (9,15)$.</figcaption>
</figure>

Kí hiệu $s(m, n)$ là số ô đơn vị bị đường chéo cắt trong hình chữ nhật $m \times n$. Ta có ngay các tính chất:
- **(TC1)** Tính đối xứng: $s(m, n) = s(n, m)$.
- **(TC2)** $s(0, n) = s(m, 0) = 0$.
- **(TC3)** $s(1, n) = n;\; s(m, 1) = m$.
- **(TC4)** $s(m, m) = m$.
- **(TC5)** Tính tỉ lệ: $s(km, kn) = k\,s(m, n)$ (nhân đồng thời hai cạnh lên $k$ lần thì số ô bị cắt tăng $k$ lần).
- **(TC6)** Với $m, n$ nguyên dương và $d = \text{ƯCLN}(m, n)$, đặt $m = m'd,\; n = n'd$ thì $s(m, n) = d\,s(m', n')$. Ví dụ $s(20, 16) = 4s(5, 4)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/12-toan-tin-h5.svg' | relative_url }}" alt="Hình 5 — Chứng minh Bổ đề 1 trên hình chữ nhật m x n">
  <figcaption>Hình 5</figcaption>
</figure>

**Bổ đề 1.** *Trong hình chữ nhật kích thước $m \times n$ với $(m, n) = 1$, đường chéo không đi qua đỉnh của ô đơn vị nào ngoài hai đầu mút.*

*Chứng minh.* Giả sử đường chéo $AC$ đi qua đỉnh lưới $M$ của một ô đơn vị. Xét tam giác vuông $ADC$ với $MH \perp DC$. Vì $M$ có tọa độ nguyên nên $H$ cũng có tọa độ nguyên, suy ra $MH, HC \in \mathbb{N}$. Theo hệ thức tỉ lệ ta có $MH \cdot n = HC \cdot m$, kéo theo $HC \cdot m \vdots n$. Vì $(m, n) = 1$ nên $HC \vdots n$. Mặt khác $0 \le HC \le n$, suy ra $HC = 0$ hoặc $HC = n$, tức $M$ trùng $C$ hoặc $A$. $\blacksquare$

**Mệnh đề 1.** *Nếu $(m, n) = 1$ thì $s(m, n) = m + n - 1$.*

*Chứng minh.* Theo Bổ đề 1, ngoài hai đầu mút $A, C$, đường chéo $AC$ không đi qua đỉnh lưới nào nên nó cắt $n - 1$ đường lưới dọc và $m - 1$ đường lưới ngang tại $n + m - 2$ giao điểm phân biệt bên trong. Tính cả hai đầu mút $A, C$, trên $AC$ có $m + n$ điểm chia thành $m + n - 1$ đoạn, mỗi đoạn nằm trọn trong đúng một ô đơn vị. Vậy số ô bị cắt là $m + n - 1$. $\blacksquare$

**Mệnh đề 2.** *Với mọi $m, n \in \mathbb{N}^*$, ta có $s(m, n) = m + n - d$, trong đó $d = \text{ƯCLN}(m, n)$.*

*Chứng minh.* Đặt $m = m'd,\; n = n'd$ với $(m', n') = 1$. Theo (TC6) và Mệnh đề 1:

$$s(m, n) = d\,s(m', n') = d(m' + n' - 1) = dm' + dn' - d = m + n - d. \quad \blacksquare$$

Đối với các bạn làm Tin học, *Thuật toán Bresenham* (trình bày ở kì sau) cho phép giải đồng thời cả hai câu a và b. *(Kì sau đăng tiếp)*
