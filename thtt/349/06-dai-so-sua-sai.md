---
layout: thtt_article
title: "Đại số sửa sai"
slug: "06-dai-so-sua-sai"
section: "Tin học"
author: "Phan Thanh Quang (Theo Lancelot Pecquet, Recherche, số 1/2006)"
issue: 349
month: "07"
year: 2006
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/349/06-dai-so-sua-sai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-tin-hoc.webp' | relative_url }}" alt="Chuyên mục Tin học">
</figure>

*Máy vi tính không phải lúc nào cũng hoạt động tuyệt đối không sai sót. Để "dạy" máy tính tự phát hiện và sửa lỗi, các nhà tin học sử dụng những công cụ đại số mạnh mẽ như mã Reed–Solomon — sự kết hợp giữa Đại số tuyến tính và Đại số các đa thức.*

Năm 1947, trước hiện tượng máy tính trục trặc rồi tự dừng, nhà toán học Richard Hamming tại Bell Labs đặt vấn đề: nếu máy biết mình nhầm để dừng lại, thì nó cũng có thể phát hiện và sửa lỗi. Từ đó ra đời lí thuyết **mã sửa sai**, nền tảng của tin học và viễn thông hiện đại.

### Khoảng cách giữa hai từ

Xét một cửa hàng hoa quả bán ba mặt hàng: `ananas`, `mangue`, `orange` (đều gồm 6 chữ cái). Nếu khách đặt `mangue` nhưng đường truyền làm biến thành `langue`, cửa hàng vẫn nhận ra ngay vì hai từ chỉ khác nhau đúng 1 chữ cái (`m` thành `l`). Trái lại, nếu nhận được `oranas` (sai 2 chữ), không thể quyết định khách muốn `orange` hay `ananas`.

Tổng quát, **khoảng cách (Hamming)** giữa hai từ cùng độ dài là số vị trí mà hai từ có kí tự khác nhau (ví dụ giữa `orange` và `langue` khoảng cách bằng $5$).

### Tham chiếu mã và sự khác biệt lớn

Tập hợp các từ hợp lệ gọi là **mã**. Trong ví dụ trên, ta có mã độ dài $6$ gồm $3$ từ với khoảng cách tối thiểu giữa hai từ khác nhau là $d = 4$ (giữa `ananas` và `orange`).

- Nếu xuất hiện tối đa $d - 1$ lỗi (ở đây là $3$ lỗi), từ nhận được chắc chắn không trùng với một từ hợp lệ khác trong mã, nên luôn **phát hiện** được sai sót.
- Tuy nhiên **phát hiện lỗi** khác với **sửa lỗi**: khi khoảng cách đến hai từ mã cùng bằng $\left[\dfrac{d}{2}\right]$, ta không thể giải mã duy nhất. Mã chỉ đảm bảo **sửa đúng không do dự** khi số lỗi không vượt quá $\left[\dfrac{d - 1}{2}\right]$. Trong ví dụ trên ($d = 4$), ta sửa được $1$ lỗi chứ không sửa được $2$ lỗi.

Do đó, một mã tốt cần có khoảng cách tối thiểu $d$ lớn dù chứa rất nhiều từ mã.

### Đại số tuyến tính và giới hạn của mã tuyến tính

Hamming và David Slepian đề xuất dùng **đại số tuyến tính** trên một **trường hữu hạn** (thể hữu hạn) $\mathbb{F}_q$ gồm $q$ phần tử (phổ biến nhất là $\mathbb{F}_2 = \{0, 1\}$ với quy ước $1 + 1 = 0$). Nhờ cấu trúc tuyến tính, chỉ cần vài phương trình đã có thể biểu diễn những mã khổng lồ chứa $2^{256}$ từ mã.

Dù vậy, năm 1978 các nhà toán học đã chứng minh rằng không thể giải mã hiệu quả đối với đa số mã tuyến tính tổng quát; ngay cả việc tính khoảng cách tối thiểu $d$ cũng rất khó.

### Thuật toán sửa sai và tổng quát hóa

Trong số các họ mã đặc biệt có cấu trúc đẹp, nổi bật là **mã Reed–Solomon** xây dựng từ các đa thức: vừa đạt khoảng cách tối thiểu $d$ thích hợp, vừa sửa được tối đa $\left[\dfrac{d - 1}{2}\right]$ lỗi nhờ **thuật toán giải mã Berlekamp** (1965). Chính vì vậy mã Reed–Solomon hiện diện rộng rãi trong ổ đĩa cứng, đầu đọc CD và các tàu thăm dò không gian.

Khi số lỗi vượt quá $\left[\dfrac{d - 1}{2}\right]$, Peter Elias (cuối thập niên 1950) đề xuất ý tưởng **giải mã theo danh sách** (trả về danh sách nhỏ các từ mã gần nhất). Bước đột phá lớn đến vào năm 1996 khi Madhu Sudan xây dựng thuật toán giải mã theo danh sách hiệu quả cho một số lớp mã Reed–Solomon, mở ra mối liên hệ sâu sắc giữa Tin học lí thuyết, Lí thuyết mã, Hình học đại số và Lí thuyết số.
