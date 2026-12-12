---
layout: thtt_article
title: "Công trình giải mã của nhà toán học François Viète"
slug: "13-cong-trinh-giai-ma-cua-nha-toan-hoc-francois-viete"
section: "Toán học và đời sống"
author: "Phan Thanh Quang (TP. Hồ Chí Minh)"
issue: 428
month: "02"
year: 2013
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/428/13-cong-trinh-giai-ma-cua-nha-toan-hoc-francois-viete/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/francois-viete.webp' | relative_url }}" alt="Chân dung nhà toán học François Viète (1540–1603)">
  <figcaption>François Viète (1540 – 1603)</figcaption>
</figure>

**François Viète** (1540–1603) là nhà toán học, luật sư và chính trị gia người Pháp — người đầu tiên đưa ra cách giải thống nhất các phương trình bậc hai, bậc ba, bậc bốn, sáng tạo kí hiệu chữ cái cho ẩn số và phát hiện mối quan hệ giữa nghiệm với hệ số đa thức (*Định lí Viète*). Ông từng làm ủy viên Hội đồng Cơ mật dưới thời Vua Henry III và Henry IV.

Tháng 10 năm 1589, tướng chỉ huy Moes gửi một mật thư dài 500 chữ tới Vua Tây Ban Nha Philip II. Đến tháng 3 năm 1590, Viète đã giải mã thành công bức thư này dâng lên Vua Pháp Henry IV, góp phần quan trọng giúp Pháp thắng lợi trong chiến tranh với Tây Ban Nha.

### Minh họa cách lập mã khóa và giải mã (phiên bản Việt hóa)

Lập bảng ô vuông $23 \times 23$ gồm 23 chữ cái `A, B, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, X, Y`, mỗi hàng dịch vòng sang trái một vị trí so với hàng ngay trên nó (bảng mã kiểu Vigenère):

- Hai bên thống nhất trước một *mã khóa* bí mật, chẳng hạn `HANOI` (lặp lại thành `HANOIHANOI...`).
- Để mã hóa thông điệp `VE SAI GON GAP`:
  - Chữ đầu `V` ứng với khóa `H`: tra cột `H`, thấy `V` nằm ở hàng `O` $\Rightarrow$ mã hóa thành `O` (viết gọn $V(H, O)$).
  - Chữ tiếp `E` ứng với khóa `A`: tra cột `A`, thấy `E` nằm ở hàng `E` $\Rightarrow$ mã hóa thành `E` ($E(A, E)$).
  - Thực hiện tương tự cho toàn bộ thông điệp, ta thu được bản mã `OE FLA YOA RQH`.
- Khi giải mã, người nhận ghép từng chữ cái của bản mã (tung độ) với chữ cái tương ứng của mã khóa (hoành độ) để tra ra chữ gốc: $V(H, O)$, $E(A, E)$, $S(N, F)$, $A(O, L)$, $I(I, A)$, $G(H, Y)$, $O(A, O)$, $N(N, A)$, $G(O, R)$, $A(I, Q)$, $P(H, H)$.

*Thử thách cho bạn đọc:* Hãy lập mật mã cho thông điệp **`CHUC MUNG NAM MOI QUY TY`** với mã khóa **`TOANHOCVATUOITRE`**!
