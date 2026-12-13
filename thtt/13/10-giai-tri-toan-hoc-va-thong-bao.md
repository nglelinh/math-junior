---
layout: thtt_article
title: "Giải đáp bài vẽ mấy nét, Toán học trên bàn cờ, «Tiền thưởng» kỳ lạ & Thông báo cuộc thi giải toán 1965–1966"
slug: "10-giai-tri-toan-hoc-va-thong-bao"
section: "Giải trí toán học"
author: "Nhiều tác giả"
issue: 13
month: "10"
year: 1965
magazine_pages: "15–16"
lang: vi
permalink: /thtt/13/10-giai-tri-toan-hoc-va-thong-bao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/photos/banner-giai-tri-toan-hoc.webp' | relative_url }}" alt="Tiêu đề chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài vẽ mấy nét

*Lời giải của các bạn: Lại Văn Bảo (cấp II Đại Sơn, Duy Tiên, Nam Hà), Trần Văn Vuông (cấp III Thị xã Hưng Yên), Ngô Điền Kiệt (8C Đoàn Kết, Hà Nội) và Lê Đình Lập (Hà Nội).*

Vẽ hình phong bì (Hình 1) một nét (không nhấc bút lên, không vẽ lặp lại nét nào). Vẽ từ $a$ đến $b$ theo thứ tự từ số 1 đến 8.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-12-ve-may-net-hinh1.svg' | relative_url }}" alt="Hình 1: Vẽ hình phong bì một nét theo thứ tự 1 đến 8">
  <figcaption>Hình 1 — Vẽ 1 nét từ $a$ đến $b$.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-13-ve-may-net-hinh2.svg' | relative_url }}" alt="Hình 2: Hình tròn với đường kính ngang và ba dây thẳng đứng, vẽ ít nhất 4 nét">
  <figcaption>Hình 2 — Vẽ ít nhất 4 nét.</figcaption>
</figure>

Hình 3 ta cũng vẽ được một nét (không nhấc bút lên, không vẽ lặp lại nét nào). Xuất phát từ $a$ theo thứ tự đánh số từ 1 đến 19.

Hình 2 vẽ ít nhất 4 nét.

Hình 4 vẽ ít nhất 8 nét.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-14-ve-may-net-hinh3.svg' | relative_url }}" alt="Hình 3: Vẽ một nét gồm 19 đoạn xuất phát từ a">
  <figcaption>Hình 3 — Vẽ được 1 nét (19 đoạn).</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-15-ve-may-net-hinh4.svg' | relative_url }}" alt="Hình 4: Lưới vuông có đường chéo, vẽ ít nhất 8 nét">
  <figcaption>Hình 4 — Vẽ ít nhất 8 nét.</figcaption>
</figure>

Ta có nhận xét như sau: khi nhìn vào hình vẽ ta muốn biết hình đó vẽ được bao nhiêu nét ta đếm các *điểm lẻ*.[^1] Ta biết số các điểm lẻ trong một sơ đồ bao giờ cũng là chẵn ($2n$). Vậy nếu hình có $2n$ điểm lẻ ta phải vẽ ít nhất $n$ nét.

Muốn vẽ ít đường nhất, ta hãy *xuất phát từ một điểm lẻ này và kết thúc ở một điểm lẻ khác*.

[^1]: Trên một hình vẽ ta gọi một điểm là *điểm lẻ* nếu chỉ có một số lẻ đường đi vào điểm ấy, *điểm chẵn* nếu có một số chẵn đường đi vào điểm ấy.

## Giải đáp bài toán học trên bàn cờ

*Lời giải của Hồ Ngọc Đính (Làng Giàng, Lào Cai).*

Ta lập một hệ tọa độ vuông góc $xOy$ trên bàn cờ, trong đó $Oy, Ox$ là hai đường kẻ của bàn cờ (hình vẽ), ta chọn đơn vị trên hai trục bằng độ dài khoảng cách giữa hai đường kẻ liên tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-16-ban-co-con-ma.svg' | relative_url }}" alt="Hệ tọa độ xOy trên bàn cờ với đường đi của con mã M -> M1 -> M2">
  <figcaption>Biểu diễn tọa độ các nước đi của con mã trên bàn cờ.</figcaption>
</figure>

Giả sử lúc đầu con mã ở vị trí $M$ có tọa độ là $(a, b)$. Sau khi đi một nước thì con mã ở vị trí $M_1(a + x_1;\, b + y_1)$; sau hai nước thì mã ở điểm $M_2(a + x_1 + x_2;\, b + y_1 + y_2)$; ... sau $n$ nước đi thì mã ở điểm $M_n$ có hoành độ là $a + x_1 + x_2 + \dots + x_n$ và tung độ là $b + y_1 + y_2 + \dots + y_n$. Theo bài ra sau $n$ nước đi, con mã trở về vị trí cũ là điểm $M(a, b)$ nên:

$$a + x_1 + x_2 + \dots + x_n = a \quad \text{hay} \quad x_1 + x_2 + \dots + x_n = 0, \tag{1}$$

$$b + y_1 + y_2 + \dots + y_n = b \quad \text{hay} \quad y_1 + y_2 + \dots + y_n = 0. \tag{2}$$

Mà các bạn đã biết quy tắc đi của con mã trong bàn cờ tướng là «mã nhật» (mã nhật, tượng điền, xe liền, pháo cách) nên dễ dàng thấy rằng:

$$\lvert x_k\rvert \in \{1, 2\}, \qquad \lvert y_k\rvert \in \{2, 1\} \qquad (k = 1, 2, \ldots, n),$$

mà $\lvert x_k\rvert = 1$ khi và chỉ khi $\lvert y_k\rvert = 2$ và ngược lại $\lvert y_k\rvert = 1$ khi và chỉ khi $\lvert x_k\rvert = 2$.

Giả sử trong các số $x_1, x_2, \ldots, x_n$ có $k_1$ số là $1$, $k_2$ số là $-1$, $k_3$ số là $2$, $k_4$ số là $-2$; còn trong các số $y_1, y_2, \ldots, y_n$ có $h_1$ số là $1$, $h_2$ số là $-1$, $h_3$ số là $2$, $h_4$ số là $-2$ thì rõ ràng:

$$k_1 + k_2 + k_3 + k_4 = h_1 + h_2 + h_3 + h_4 = n.$$

Từ đẳng thức $(1)$ ta có:

$$(k_1 - k_2) + 2(k_3 - k_4) = 0. \tag{3}$$

Từ đẳng thức $(2)$ suy ra:

$$(h_1 - h_2) + 2(h_3 - h_4) = 0. \tag{4}$$

Do nhận xét là đi bao nhiêu nước có $\lvert x_k\rvert = 1$ thì phải có bấy nhiêu nước $\lvert y_k\rvert = 2$ và ngược lại, nên suy ra $k_1 + k_2 = h_3 + h_4$; $k_3 + k_4 = h_1 + h_2$.

Từ đẳng thức $(3)$ ta thấy $k_1 - k_2$ là số chẵn nên $k_1 + k_2$ cũng là số chẵn. Từ $(4)$ ta thấy $h_1 - h_2$ là số chẵn nên $h_1 + h_2$ và do đó $k_3 + k_4$ (vì $h_1 + h_2 = k_3 + k_4$) cũng là số chẵn.

Vậy $k_1 + k_2 + k_3 + k_4 = n$ là số chẵn.

## «Tiền thưởng» kỳ lạ

Đầu thế kỷ thứ 20, tại thành phố Bá Linh có hơn $1/2$ số người tham gia vào việc giải bài toán sau:

> «Ai có thể trả lại cho tôi 5đ, 3đ hay 2đ[^2] bằng 20 đồng tiền[^3] gồm 3 loại: 5 hào, 2 hào và 5 xu, thì tôi sẽ thưởng cho 100đ».

Các bạn tìm xem có ai được giải thưởng hay không? Nếu có thì họ đã trả bằng cách nào.

*Võ Phủ Soạn*

[^2]: 1 đồng, 1 hào, 1 xu đều lấy theo tiền Việt Nam.
[^3]: Có thể trả bằng 20 đồng tiền chỉ một loại cũng được.

## Thông báo về cuộc thi giải toán niên khóa 1965–1966 do báo *Toán học và Tuổi trẻ* tổ chức

Để nhằm thực hiện được mục đích của tờ báo là động viên phong trào học tập toán của các bạn trẻ, phát hiện những bạn có năng khiếu toán, mỗi năm học tòa soạn mở một cuộc thi dành riêng cho các bạn thanh thiếu niên, học sinh tham gia giải các bài toán trong báo. Tòa soạn sẽ dành nhiều giải thưởng cho các bạn:

1. Tham gia giải nhiều và đều các bài ra trong báo.
2. Có nhiều bài giải đúng, có phương pháp hay.

Cuộc thi sẽ tổng kết và công bố kết quả vào cuối năm học 1965–1966. Mong các bạn nhiệt liệt hưởng ứng cuộc thi.

**Xin chú ý:**
- Lời giải các bài toán gửi về tòa soạn cần viết cẩn thận, hình vẽ rõ ràng, *mỗi bài trên một tờ giấy* (có thể viết hai mặt) có ghi rõ tên, họ, lớp, trường, tỉnh (nếu là học sinh); cơ quan, xí nghiệp, nông trường, hợp tác xã, đơn vị, trình độ văn hóa (nếu không phải là học sinh).
- Thời gian nộp bài là *hai tháng kể từ khi ra đề*, quá thời hạn trên mặc dù báo chưa giải, xin đừng gửi bài về tòa soạn.
- Các bài dự thi không hợp lệ không được tính điểm.
