---
layout: thtt_article
title: "Sử dụng phần mềm GeoGebra để kiểm tra giả thuyết hình học"
slug: "04-su-dung-phan-mem-geogebra-kiem-tra-gia-thuyet-hinh-hoc"
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Thị Hồng Hạnh, Tạ Duy Phượng, Phan Thanh Tâm, Nguyễn Thị Bích Thủy, Trần Lê Thủy, Nguyễn Hoàng Vũ"
issue: 529
month: 7
year: 2021
magazine_pages: "10–14"
pages: "10–14"
lang: vi
permalink: /thtt/529/04-su-dung-phan-mem-geogebra-kiem-tra-gia-thuyet-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

*Tác giả:* Nguyễn Thị Hồng Hạnh *(Trường THPT Quang Trung, Đống Đa, Hà Nội)*, Tạ Duy Phượng *(Cộng tác viên Viện Toán học, Hà Nội)*, Phan Thanh Tâm *(Đại học Bách Khoa Hà Nội)*, Nguyễn Thị Bích Thủy *(Khoa Toán-Cơ-Tin, ĐHKHTN, ĐHQG Hà Nội)*, Trần Lê Thủy *(Trường ĐH Giáo dục, ĐHQG Hà Nội)*, Nguyễn Hoàng Vũ *(Viện Sinh học và Môi trường Đông Dương)*.

## 1. Nhập đề

Ta đã biết Định lý Torricelli sau:

**Bài toán 1 (Torricelli).** *Vẽ bên ngoài tam giác $ABC$ những tam giác đều $ABD, BCE, ACF$. Khi đó $AE, BF, CD$ đồng quy.*

Trong Tạp chí *Toán học và Tuổi trẻ* số 253 (tháng 7/1998), Nguyễn Văn Ban đặt giả thuyết mở rộng định lý Torricelli như sau:

**Giả thuyết 2 (Nguyễn Văn Ban, [1]).** *Vẽ bên ngoài tam giác $ABC$ những tam giác cân $ABD, BCE, ACF$ sao cho*
$$AD = BD = BE = CE = CF = AF.$$
*Khi ấy $AE, BF, CD$ đồng quy.*

Nguyễn Văn Ban [1] đã cho một phản ví dụ cụ thể bằng số chỉ ra giả thuyết trên là sai nhờ tính toán theo phương pháp tọa độ.

Bài báo đã có phản hồi từ nhiều bạn đọc và đã được tổng kết, bổ sung bởi Nguyễn Việt Hải trong [3]. Thí dụ, ta có các kết quả sau:

**Bài toán 3 (Lê Hữu Dũng, THPT Lê Quý Đôn, Đà Nẵng, [3]).** *Về phía ngoài tam giác $ABC$ dựng các tam giác $ABD, BCE, ACF$ cân tại đỉnh $D, E, F$ và ba tam giác này đồng dạng, thì các đường thẳng $AE, BF, CD$ đồng quy.*

**Bài toán 4 (Nguyễn Hữu Bình, THPT Tùng Thiện, Hà Tây, [3]).** *Về phía ngoài tam giác cân $ABC$ dựng các tam giác cân $ABD, BCE, ACF$ sao cho $AD = BD = BE = CE = CF = AF$. Khi ấy $AE, BF, CD$ đồng quy.*

Và một số bài toán khác (xem [3]). Trong [3] cũng chỉ ra điều kiện cần và đủ để ba đường thẳng $AE, BF, CD$ đồng quy (thêm một giả thiết khá hợp lí là các điểm $D, E, F$ theo thứ tự phải nằm bên trong các góc $\widehat{ACB}, \widehat{BAC}, \widehat{ABC}$).

Các bài toán trên có hai dữ liệu: Tam giác $ABC$ và các tam giác $ABD, BCE, ACF$ được vẽ ra phía ngoài tam giác $ABC$ tựa trên các cạnh của tam giác $ABC$. Câu hỏi đặt ra là: Khi nào thì các đường thẳng $AE, BF, CD$ đồng quy?

Nếu tam giác $ABC$ bất kì thì các tam giác $ABD, BCE, ACF$ phải thỏa mãn thêm tính chất nào đó (Bài toán 1 và Bài toán 3). Hoặc nếu thu hẹp lớp tam giác $ABC$ (Bài toán 4: $ABC$ cân) thì điều kiện đặt lên các tam giác $ABD, BCE, ACF$ nhẹ đi. Hoặc tìm điều kiện cần và đủ để ba đường thẳng $AE, BF, CD$ đồng quy. Các ý tưởng này đã phần nào được phân tích và thực hiện trong [3] và [9].

Bài viết này có mục đích giới thiệu cách sử dụng phần mềm *GeoGebra* để kiểm tra tính đúng đắn của các bài toán và giả thuyết trên nói riêng và gợi ý bạn đọc sử dụng *GeoGebra* để kiểm tra các giả thuyết hình học và toán học nói chung.

## 2. Giới thiệu GeoGebra

*GeoGebra* là một phần mềm miễn phí, có thể cài đặt thậm chí trên điện thoại di động và sử dụng trong dạy và học tất cả các lĩnh vực toán: Số học, Đại số, Giải tích, Thống kê, Hình học, Hình học giải tích,... Hơn nữa, phần mềm *GeoGebra* có cài đặt tiếng Việt, vì vậy nó rất hữu hiệu trong dạy và học ở cả hai cấp Phổ thông và Đại học của Việt Nam. Mặt khác, *GeoGebra* vừa có thể vẽ *hình động* vừa *tự động tính toán* và thông báo lên màn hình (tọa độ điểm, độ dài đoạn thẳng, diện tích, độ lớn của góc,...), vì vậy rất thuận tiện trong kết hợp giữa hình học và tính toán đại số.

Có thể dễ dàng tải miễn phí và cài đặt phần mềm *GeoGebra* trên điện thoại di động hoặc máy tính cá nhân (xem [2]). Sau khi cài đặt, nháy đúp vào biểu tượng của *GeoGebra*, màn hình sẽ hiện giao diện cơ bản (tiếng Anh) như Hình I.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/art04-geogebra-1.webp' | relative_url }}" alt="Hình I: Giao diện cơ bản của GeoGebra">
  <figcaption>Hình I: Giao diện cơ bản của GeoGebra</figcaption>
</figure>

Để chuyển sang Tiếng Việt, hãy nháy vào biểu tượng trình đơn (góc trên cùng màn hình), vào *Settings* (thiết lập), kéo chuột để tìm *Vietnamese (tiếng Việt)*. Muốn xóa tọa độ, hoặc thay đổi vùng làm việc, ta tắt hiển thị hệ trục và lưới tọa độ (Hình II).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/art04-geogebra-2.webp' | relative_url }}" alt="Hình II: Giao diện tiếng Việt không có tọa độ">
  <figcaption>Hình II: Giao diện tiếng Việt không có tọa độ</figcaption>
</figure>

## 3. Kiểm tra các giả thuyết hình học ở mục 1

Ta có thể sử dụng *GeoGebra* để kiểm tra giả thuyết hình học nêu trong Nhập đề một cách dễ dàng như sau.

### Bài toán 1 (Torricelli)
*Tam giác $ABC$ bất kì và các tam giác $ABD, BCE, ACF$ đều.*

- **Bước 1.1:** Chọn công cụ *Đa giác*, nháy trên vùng làm việc để được các điểm $A, B, C$. Ta được tam giác $ABC$.
- **Bước 1.2:** Chọn công cụ *Đa giác đều*, nháy vào các điểm $B, A$. Máy hỏi số đỉnh (mặc định $4$). Khai báo lại là $3$ (tam giác đều) và bấm OK. Máy tự động vẽ và kí hiệu tam giác đều $ABD$. Tương tự cho tam giác $BCE$ và $ACF$.
- **Bước 1.3:** Chọn công cụ *Đoạn thẳng*. Nối $A$ với $E$, $C$ với $D$, $B$ với $F$. *GeoGebra* tự động đặt tên các đường thẳng $AE, BF, CD$ tương ứng là $p, q, r$. Hình vẽ cho thấy ba đường thẳng $p, q, r$ đồng quy (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-04-1.svg' | relative_url }}" alt="Hình 1: Kiểm tra Định lí Torricelli (Bài toán 1)">
  <figcaption>Hình 1: Kiểm tra Định lí Torricelli (Bài toán 1)</figcaption>
</figure>

Vào ô *Nhập lệnh* và nhập: `ĐồngQuy(p,q,r)`. Máy trả lời: `true` (đúng). Để tin tưởng hơn nữa, nhập lệnh `GiaoĐiểm(p, q)`, `GiaoĐiểm(q, r)`, `GiaoĐiểm(p, r)` đều thu được cùng kết quả tọa độ `(-0.6910516605, 0.2025792896)` (cho hình đã vẽ). Hơn nữa, dùng chuột kéo thay đổi tam giác $ABC$, các điểm $D, E, F$ thay đổi theo nhưng $AE, BF, CD$ luôn luôn đồng quy.

### Giả thuyết 2
*Tam giác $ABC$ bất kì và các tam giác $ABD, BCE, ACF$ bên ngoài tam giác $ABC$ sao cho $AD = BD = CE = BE = AF = CF$.*

- **Bước 2.1:** Vẽ tam giác $ABC$ (xem Bước 1.1).
- **Bước 2.2:** Lấy đoạn $MN = R = 3\text{ cm}$.
- **Bước 2.3:** Vẽ đường tròn $d, e, f$ có tâm $A, B, C$ bán kính $R$ nhờ công cụ *Compa*. Các đường tròn này cắt nhau tại $D, E, F$. Khi ấy $AD = BD = CE = BE = AF = CF$.
- **Bước 2.4:** Nối $A$ với $E$, $C$ với $D$, $B$ với $F$. Hình vẽ cho thấy ba đường thẳng $AE, BF, CD$ (*GeoGebra* tự động kí hiệu là $h, i, j$) có vẻ đồng quy (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-04-2.svg' | relative_url }}" alt="Hình 2: Ba đường thẳng AE, BF, CD trong Giả thuyết 2 không đồng quy">
  <figcaption>Hình 2: Kiểm tra Giả thuyết 2 — khi phóng to thấy ba đường thẳng $AE, BF, CD$ không đồng quy</figcaption>
</figure>

Để kiểm tra, nhập lệnh `ĐồngQuy(h,i,j)`. Máy trả lời: `false` (sai). Đổi tên $h, i, j$ thành $p, q, r$ và nhập `GiaoĐiểm`, ta thấy tọa độ giao điểm không trùng nhau:
- $G = \text{GiaoĐiểm}(p, q) = (-0{,}66;\ -0{,}54)$
- $H = \text{GiaoĐiểm}(q, r) = (-0{,}91;\ -0{,}65)$
- $I = \text{GiaoĐiểm}(p, r) = (-0{,}56;\ -0{,}8)$

Dùng chuột phóng to hình, ta thấy rõ các đường thẳng $AE, BF, CD$ không đồng quy. Thay đổi tam giác $ABC$ hoặc đoạn $MN$, trong hầu hết các trường hợp ba đường thẳng $AE, BF, CD$ không đồng quy.

### Bài toán 3
*Tam giác $ABC$ bất kì, vẽ các tam giác cân $ABD, BCE, ACF$ bên ngoài tam giác $ABC$ và đồng dạng.*

- **Bước 3.1:** Vẽ tam giác $ABC$.
- **Bước 3.2:** Lấy đoạn $MN = R$, thí dụ $R = 3\text{ cm}$.
- **Bước 3.3:** Dựng các đường tròn tâm $B$ và tâm $C$ bán kính $MN$ (kí hiệu: $f$). Chúng cắt nhau tại $E$.
- **Bước 3.4:** Vẽ các đường tròn tâm $A$ và $B$, bán kính $\dfrac{MN \times AB}{BC}$ bằng lệnh:
  - `k : ĐườngTròn(B, ĐộDài(f) * ĐộDài(c) / ĐộDài(a))`
  - `q : ĐườngTròn(A, ĐộDài(f) * ĐộDài(c) / ĐộDài(a))`
  Tương tự cho các đường tròn tâm $A$ và $C$, bán kính $\dfrac{MN \times AC}{BC}$:
  - `h : ĐườngTròn(A, ĐộDài(f) * ĐộDài(b) / ĐộDài(a))`
  - `p : ĐườngTròn(C, ĐộDài(f) * ĐộDài(b) / ĐộDài(a))`
  Ta được các tam giác cân $ABD, BCE, ACF$ đồng dạng.
- **Bước 3.5:** Kẻ các đường thẳng $AE, BF, CD$. Nhập lệnh `ĐồngQuy(i, j, l)` được kết quả là `true`.

### Bài toán 4
Vẽ đoạn thẳng $BC$. Dùng công cụ *Đường trung trực* để vẽ đường trung trực của đoạn thẳng $BC$. Lấy điểm $A$ trên đường thẳng này. Ta được tam giác $ABC$ cân. Lặp lại các bước 2.2 – 2.4 ở Bài toán 2. Các đường thẳng $AE, BF, CD$ luôn đồng quy khi $A$ di chuyển trên trung trực của $BC$ (tam giác $ABC$ cân, Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-04-3.svg' | relative_url }}" alt="Hình 4: Giả thuyết 2 đúng khi tam giác ABC cân">
  <figcaption>Hình 4: Giả thuyết 2 đúng khi tam giác $ABC$ cân</figcaption>
</figure>

**Kết luận.** Nguyễn Văn Ban trong [1] viết: *"Chứng minh [Giả thuyết 2] theo nhiều cách đều không đi đến kết quả. Tôi vẽ hình nhiều lần, vẽ to và cố gắng thật chính xác, vẫn luôn thấy ba đường thẳng $AE, BF, CD$ đồng quy... [nhưng] mình đã bị cặp mắt đánh lừa: ba đường thẳng nói trên có đồng quy đâu."*

Bài viết cho thấy, *GeoGebra* là một công cụ hữu hiệu giúp kiểm tra các giả thuyết hình học tương đối dễ dàng. Bạn đọc có thể sử dụng *GeoGebra* để kiểm tra các Thí dụ và Bài toán còn lại trong [1], [3], [9], cũng như các Định lý và Giả thuyết hình học khác. Hơn nữa, *GeoGebra* còn có thể trợ giúp giải quyết nhiều bài toán khác, xem, thí dụ, [4]–[7].

**Vĩ thanh.** Điểm đồng quy của ba đường thẳng $AE, BF, CD$ thường được gọi là *điểm Fermat–Torricelli*. Định lý Torricelli (Bài toán 1) đã được mở rộng trước và sau [1] và [3] (xem [9] và các trích dẫn trong đó).

*Lời cám ơn.* Các tác giả cám ơn Tiến sĩ Nguyễn Việt Hải đã đọc và chỉ dẫn một số tài liệu.

## Tài liệu dẫn

- [1] Nguyễn Văn Ban, *Một bài toán khá thú vị, một phản ví dụ bất ngờ*, Toán học và Tuổi trẻ, số 253 (số 7-1998), trang 21–22. In lại trong [8], trang 205–207.
- [2] Bùi Việt Hà, *Bài giảng tập huấn phần mềm Geogebra*, `https://www.academia.edu/`
- [3] Nguyễn Việt Hải, *Bàn luận về cách xét ba đường thẳng đồng quy*, Toán học và Tuổi trẻ, số 262 (số 4-1999), trang 20–21. In lại trong [8], trang 207–209.
- [4] Nguyễn Thị Hồng Hạnh, Đỗ An Khánh, Bùi Thị Hằng Mơ, Tạ Duy Phượng, *Sử dụng GeoGebra để phân tích số dạng 100...001 ra thừa số nguyên tố*, Toán học và Tuổi trẻ, Số 517 (7-2020), trang 15–21.
- [5] Nguyễn Thị Hồng Hạnh, Đỗ An Khánh, Bùi Thị Hằng Mơ, Tạ Duy Phượng, *GeoGebra - một công cụ thí nghiệm trong phân tích đa thức thành nhân tử*, Kỷ yếu Seminar Toán Olympic, Nguyễn Văn Mậu chủ biên, THCS Cầu Giấy, 02/05/2019, trang 66–79.
- [6] Nguyen Thi Hong Hanh, Ta Duy Phuong, Nguyen Thi Bich Thuy, Tran Le Thuy, *Using GeoGebra software in teaching and learning the space Geometry*, in book *Education of Things: Digital Pedagogy*, 2021, pp. 1–20.
- [7] Nguyen Thi Hong Hanh, Ta Duy Phuong, Nguyen Thi Bich Thuy, Tran Le Thuy, Nguyen Hoang Vu, *Use GeoGebra in teaching definite integral*, Proceedings of 2nd ICICCT, 2020, Springer *Learning and Analytics in Intelligent Systems*, 2021, pp. 327–336.
- [8] *Tuyển chọn theo chuyên đề Toán học & Tuổi trẻ*, Quyển 5, NXB Giáo dục Việt Nam, 2010, trang 205–209.
- [9] Michael de Villiers, *A generalization of the Fermat-Torricelli point*, The Mathematical Gazette, 79 (485), 374–378, July 1995.
